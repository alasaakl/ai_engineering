import asyncio
from collections.abc import AsyncGenerator
from pathlib import Path
from typing import Any

from assignment_3.agents import build_studio
from assignment_3.canvas import Canvas
from google.adk.agents import LlmAgent
from google.adk.models import BaseLlm
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from PIL import Image
from pydantic import PrivateAttr


class ScriptedLlm(BaseLlm):
    """Minimal scripted ADK BaseLlm for deterministic offline tests."""

    model: str = "scripted-test-model"
    _responses: list[types.Content] = PrivateAttr(default_factory=list)
    _on_call: Any = PrivateAttr(default=None)
    _call_index: int = PrivateAttr(default=0)

    def __init__(self, responses: list[types.Content], on_call: Any = None) -> None:
        super().__init__(model="scripted-test-model")
        self._responses = list(responses)
        self._on_call = on_call

    async def generate_content_async(
        self, llm_request: LlmRequest, stream: bool = False
    ) -> AsyncGenerator[LlmResponse, None]:
        if self._on_call is not None:
            self._on_call(self._call_index, llm_request)
        content = self._responses[self._call_index]
        self._call_index += 1
        yield LlmResponse(content=content)


def _fn_call(name: str, args: dict[str, Any]) -> types.Content:
    return types.Content(
        role="model",
        parts=[types.Part(function_call=types.FunctionCall(name=name, args=args))],
    )


def _text(message: str) -> types.Content:
    return types.Content(role="model", parts=[types.Part(text=message)])


def _extract_png_parts(llm_request: LlmRequest) -> list[bytes]:
    pngs: list[bytes] = []
    for content in llm_request.contents:
        for part in content.parts or []:
            if (
                part.inline_data is not None
                and part.inline_data.mime_type == "image/png"
                and part.inline_data.data is not None
            ):
                pngs.append(part.inline_data.data)
    return pngs


def _extract_all_text(llm_request: LlmRequest) -> str:
    chunks: list[str] = []
    for content in llm_request.contents:
        for part in content.parts or []:
            if part.text:
                chunks.append(part.text)
    return "\n".join(chunks)


def _run_studio(studio: Any) -> None:
    async def run() -> None:
        runner = Runner(
            app_name="painter_critic_test",
            agent=studio,
            session_service=InMemorySessionService(),
            auto_create_session=True,
        )
        async for _event in runner.run_async(
            user_id="test_user",
            session_id="test_session",
            new_message=types.Content(
                role="user", parts=[types.Part(text="Start drawing.")]
            ),
        ):
            pass

    asyncio.run(run())


def test_single_round_draws_saves_snapshot_and_stops_on_approval(
    tmp_path: Path,
) -> None:
    snapshot_existed_before_critic = False

    def observe(call_index: int, _request: LlmRequest) -> None:
        nonlocal snapshot_existed_before_critic
        # Call 2 is the Critic's first model call (after Painter tool call + Painter summary)
        if call_index == 2:
            snapshot_existed_before_critic = (tmp_path / "round_001.png").exists()

    model = ScriptedLlm(
        responses=[
            _fn_call(
                "draw_rectangle",
                {"x0": 10, "y0": 10, "x1": 50, "y1": 50, "fill": "#FF0000"},
            ),
            _text("Drew a red rectangle on the canvas."),
            _fn_call("approve_drawing", {"reason": "Clean red rectangle, approved."}),
            _text("Drawing approved."),
        ],
        on_call=observe,
    )

    canvas = Canvas()
    studio = build_studio(model=model, canvas=canvas, output_dir=tmp_path)

    assert studio.max_iterations == 30

    _run_studio(studio)

    snapshot_path = tmp_path / "round_001.png"
    assert snapshot_existed_before_critic is True
    assert snapshot_path.exists()
    assert not (tmp_path / "round_002.png").exists()

    with Image.open(snapshot_path) as img:
        assert img.mode == "RGB"
        assert img.size == (200, 200)
        assert img.getpixel((25, 25)) == (255, 0, 0)
        assert img.getpixel((0, 0)) == (255, 255, 255)


def test_multi_round_injects_exact_unmodified_snapshot_and_caps_images_to_one(
    tmp_path: Path,
) -> None:
    observed_pngs: dict[int, list[bytes]] = {}
    observed_texts: dict[int, str] = {}

    def observe(call_index: int, request: LlmRequest) -> None:
        observed_pngs[call_index] = _extract_png_parts(request)
        observed_texts[call_index] = _extract_all_text(request)

    critique_round_1 = (
        "What works well: Dark sky background.\n"
        "What needs improvement: Missing rocket body.\n"
        "Specific next steps: Draw a red rocket ellipse in the center."
    )

    model = ScriptedLlm(
        responses=[
            # Round 1: Painter draws sky -> summarizes -> Critic critiques
            _fn_call(
                "draw_rectangle",
                {"x0": 0, "y0": 0, "x1": 199, "y1": 199, "fill": "#0B1026"},
            ),
            _text("Painted the dark night sky."),
            _text(critique_round_1),
            # Round 2: Painter draws rocket -> summarizes -> Critic approves
            _fn_call(
                "draw_ellipse",
                {"x0": 80, "y0": 50, "x1": 120, "y1": 150, "fill": "#E63946"},
            ),
            _text("Added the rocket body."),
            _fn_call("approve_drawing", {"reason": "All elements look great."}),
            _text("Approved!"),
        ],
        on_call=observe,
    )

    studio = build_studio(model=model, canvas=Canvas(), output_dir=tmp_path)
    _run_studio(studio)

    round_1_bytes = (tmp_path / "round_001.png").read_bytes()
    round_2_bytes = (tmp_path / "round_002.png").read_bytes()
    assert round_1_bytes != round_2_bytes
    assert not (tmp_path / "round_003.png").exists()

    # Never more than 1 image in any outgoing LLM request
    for call_idx, pngs in observed_pngs.items():
        assert len(pngs) <= 1, f"Call {call_idx} had {len(pngs)} images"

    # Call 0: Round 1 Painter -> no image yet (blank start)
    assert observed_pngs[0] == []
    # Call 2: Round 1 Critic -> exact round_001.png bytes
    assert observed_pngs[2] == [round_1_bytes]
    # Call 3: Round 2 Painter -> exact round_001.png bytes + Round 1 Critique in text history
    assert observed_pngs[3] == [round_1_bytes]
    assert "Missing rocket body" in observed_texts[3]
    # Call 5: Round 2 Critic -> exact round_002.png bytes
    assert observed_pngs[5] == [round_2_bytes]


def test_noop_painter_round_still_saves_snapshot_for_critic(tmp_path: Path) -> None:
    critic_pngs: list[bytes] = []

    def observe(call_index: int, request: LlmRequest) -> None:
        if call_index == 1:
            critic_pngs.extend(_extract_png_parts(request))

    model = ScriptedLlm(
        responses=[
            _text("I did not draw anything this round."),
            _fn_call("approve_drawing", {"reason": "Stopping test."}),
            _text("Done."),
        ],
        on_call=observe,
    )

    studio = build_studio(model=model, canvas=Canvas(), output_dir=tmp_path)
    _run_studio(studio)

    snapshot_path = tmp_path / "round_001.png"
    assert snapshot_path.exists()
    assert critic_pngs == [snapshot_path.read_bytes()]


def test_loop_terminates_cleanly_at_max_iterations_without_approval(
    tmp_path: Path,
) -> None:
    model = ScriptedLlm(
        responses=[
            _text("Painter round 1."),
            _text("Critic round 1: keep going."),
            _text("Painter round 2."),
            _text("Critic round 2: still needs work."),
        ]
    )

    studio = build_studio(
        model=model, canvas=Canvas(), output_dir=tmp_path, max_iterations=2
    )
    _run_studio(studio)

    assert (tmp_path / "round_001.png").exists()
    assert (tmp_path / "round_002.png").exists()
    assert not (tmp_path / "round_003.png").exists()


def test_agent_instructions_encode_subject_checklist_and_critique_rubric(
    tmp_path: Path,
) -> None:
    studio = build_studio(
        model=ScriptedLlm(responses=[]), canvas=Canvas(), output_dir=tmp_path
    )
    painter, critic = studio.sub_agents
    assert isinstance(painter, LlmAgent)
    assert isinstance(critic, LlmAgent)
    painter_inst = str(painter.instruction).lower()
    critic_inst = str(critic.instruction).lower()

    for term in ("rocket in flight", "nose cone", "fin", "porthole", "flame", "star"):
        assert term in painter_inst
    assert "3" in painter_inst and "10" in painter_inst

    for section in (
        "what works well",
        "what needs improvement",
        "specific next steps",
        "approve_drawing",
    ):
        assert section in critic_inst


def test_critic_cannot_approve_before_min_rounds(tmp_path: Path) -> None:
    model = ScriptedLlm(
        responses=[
            # Round 1: Critic tries to approve early -> rejected, gives critique
            _text("Painter round 1."),
            _fn_call("approve_drawing", {"reason": "Trying early approval."}),
            _text("What works well: Nice start. What needs improvement: Add stars."),
            # Round 2: Critic approves at min_rounds=2 -> accepted
            _text("Painter round 2."),
            _fn_call("approve_drawing", {"reason": "Polished and complete."}),
            _text("Approved on round 2."),
        ]
    )

    studio = build_studio(
        model=model,
        canvas=Canvas(),
        output_dir=tmp_path,
        max_iterations=5,
        min_rounds=2,
    )
    _run_studio(studio)

    assert (tmp_path / "round_001.png").exists()
    assert (tmp_path / "round_002.png").exists()
    assert not (tmp_path / "round_003.png").exists()


def _extract_tool_names(
    llm_request: LlmRequest,
) -> tuple[list[str], list[str]]:
    calls: list[str] = []
    responses: list[str] = []
    for content in llm_request.contents:
        for part in content.parts or []:
            if part.function_call is not None and part.function_call.name:
                calls.append(part.function_call.name)
            if part.function_response is not None and part.function_response.name:
                responses.append(part.function_response.name)
    return calls, responses


def test_completed_tool_traces_are_stripped_while_preserving_text_and_active_tools(
    tmp_path: Path,
) -> None:
    observed_tools: dict[int, tuple[list[str], list[str]]] = {}
    observed_texts: dict[int, str] = {}

    def observe(call_index: int, request: LlmRequest) -> None:
        observed_tools[call_index] = _extract_tool_names(request)
        observed_texts[call_index] = _extract_all_text(request)

    model = ScriptedLlm(
        responses=[
            # Round 1: Painter emits text + tool call -> summary -> Critic tries early approval -> critique
            types.Content(
                role="model",
                parts=[
                    types.Part(text="Painter R1 note"),
                    types.Part(
                        function_call=types.FunctionCall(
                            name="draw_rectangle",
                            args={
                                "x0": 0,
                                "y0": 0,
                                "x1": 10,
                                "y1": 10,
                                "fill": "#000000",
                            },
                        )
                    ),
                ],
            ),
            _text("Painter R1 summary"),
            _fn_call("approve_drawing", {"reason": "early"}),
            _text("Critic R1 critique"),
            # Round 2: Painter makes 2 sequential tool calls -> summary -> Critic approves -> final text
            _fn_call(
                "draw_ellipse",
                {"x0": 1, "y0": 1, "x1": 5, "y1": 5, "fill": "#FFFFFF"},
            ),
            _fn_call(
                "draw_line",
                {"x0": 0, "y0": 0, "x1": 10, "y1": 10, "color": "#FF0000"},
            ),
            _text("Painter R2 summary"),
            _fn_call("approve_drawing", {"reason": "done"}),
            _text("Critic R2 approved"),
        ],
        on_call=observe,
    )

    studio = build_studio(
        model=model,
        canvas=Canvas(),
        output_dir=tmp_path,
        max_iterations=5,
        min_rounds=2,
    )
    _run_studio(studio)

    # No call should ever receive cross-agent tool transcripts from completed steps
    for idx, text in observed_texts.items():
        assert "called tool " not in text, f"Call {idx} leaked tool call transcript"
        assert "tool returned result:" not in text, (
            f"Call {idx} leaked tool result transcript"
        )

    # Call 1 (Painter R1 tool-response): active draw_rectangle call + response present
    assert observed_tools[1] == (["draw_rectangle"], ["draw_rectangle"])

    # Call 2 (Critic R1 start): Painter R1 tool trace stripped, mixed-part note & summary kept
    assert observed_tools[2] == ([], [])
    assert "Painter R1 note" in observed_texts[2]
    assert "Painter R1 summary" in observed_texts[2]

    # Call 3 (Critic R1 tool-response): active approve_drawing present
    assert observed_tools[3] == (["approve_drawing"], ["approve_drawing"])
    assert "Painter R1 summary" in observed_texts[3]

    # Call 4 (Painter R2 start): R1 draw_rectangle stripped; R1 texts kept
    assert observed_tools[4] == ([], [])
    assert "Painter R1 note" in observed_texts[4]
    assert "Painter R1 summary" in observed_texts[4]
    assert "Critic R1 critique" in observed_texts[4]

    # Call 5 (Painter R2 first tool-response): only active draw_ellipse present
    assert observed_tools[5] == (["draw_ellipse"], ["draw_ellipse"])

    # Call 6 (Painter R2 second tool-response): full multi-tool active tail preserved (not R1)
    assert observed_tools[6] == (
        ["draw_ellipse", "draw_line"],
        ["draw_ellipse", "draw_line"],
    )
    assert "Painter R1 summary" in observed_texts[6]
    assert "Critic R1 critique" in observed_texts[6]

    # Call 7 (Critic R2 start): R1 approve_drawing & R2 Painter tools stripped; all summaries kept
    assert observed_tools[7] == ([], [])
    assert "Painter R1 note" in observed_texts[7]
    assert "Painter R1 summary" in observed_texts[7]
    assert "Critic R1 critique" in observed_texts[7]
    assert "Painter R2 summary" in observed_texts[7]

    # Call 8 (Critic R2 tool-response): only 1 active approve_drawing pair; all prior text kept
    assert observed_tools[8] == (["approve_drawing"], ["approve_drawing"])
    assert "Painter R1 summary" in observed_texts[8]
    assert "Critic R1 critique" in observed_texts[8]
    assert "Painter R2 summary" in observed_texts[8]
