from pathlib import Path

from google.adk.agents import LlmAgent, LoopAgent
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import BaseLlm
from google.adk.models.llm_request import LlmRequest
from google.adk.tools import ToolContext
from google.genai import types

from assignment_3.canvas import Canvas

DEFAULT_MAX_ITERATIONS = 30
DEFAULT_MIN_ROUNDS = 5
SUBJECT = "a rocket in flight"

PAINTER_INSTRUCTION = f"""You are the Painter in Painter-Critic Studio.
Your Subject is: {SUBJECT} on a 200x200 digital Canvas.

Coordinate system: integers (0..199) with (0, 0) at top-left and (199, 199) at bottom-right.
Colors: prefer #RRGGBB hex strings (standard color names also work).

Visual checklist for the Subject:
- Dark starry night sky background with distant stars (and optionally a small moon or planet)
- Sleek red-and-white rocket body blasting upward or diagonally
- Pointed nose cone cleanly aligned with the fuselage
- Symmetric side fins attached to the lower body
- Circular porthole window on the fuselage
- Bright orange-and-yellow exhaust flame with layered smoke plumes trailing behind

Pacing per Round:
- Make 3 to 10 meaningful drawing tool calls per Round so each Snapshot shows clear progress.
- In Round 1, establish the night sky background and main rocket silhouette.
- From Round 2 onward, inspect the attached Snapshot and follow the Critic's latest Critique to fix proportions, alignment, contrast, and details.
- After calling your drawing tools, finish your turn with a concise summary of what you drew."""

CRITIC_INSTRUCTION = f"""You are the Critic in Painter-Critic Studio.
Visually inspect the attached 200x200 Snapshot of {SUBJECT} on every Round.

Visual rubric:
1. Dark starry night sky with visible stars and clean contrast
2. Recognizable, well-proportioned rocket body with symmetric side fins
3. Pointed nose cone aligned cleanly to the rocket fuselage
4. Clear circular porthole window
5. Vibrant orange-and-yellow exhaust flame with trailing smoke plumes
6. Overall composition, cleanliness, and visual polish

Rules:
- Base your evaluation strictly on what you actually see in the attached Snapshot.
- If any rubric item is missing, misaligned, or rough, do NOT approve yet. Return a structured Critique with these exact three headings:
  What works well:
  What needs improvement:
  Specific next steps: (include approximate coordinates on the 0..199 grid and #RRGGBB colors)
- Only when all six rubric criteria are genuinely satisfied, call approve_drawing with a brief reason and then give a short final closing remark."""


def _is_tool_response_turn(llm_request: LlmRequest) -> bool:
    if not llm_request.contents:
        return False
    last_parts = llm_request.contents[-1].parts or []
    return any(part.function_response is not None for part in last_parts)


def _is_tool_part(part: types.Part) -> bool:
    return part.function_call is not None or part.function_response is not None


def _has_tool_part(content: types.Content) -> bool:
    return any(_is_tool_part(part) for part in (content.parts or []))


# shortcut: matches ADK 2.14.1 cross-agent tool transcript format; update if upgrading google-adk.
def _is_cross_agent_tool_transcript_text(text: str) -> bool:
    header = text.splitlines()[0]
    return (
        "] called tool `" in header and header.endswith("with parameters:")
    ) or "` tool returned result:" in header


def _strip_content_tool_traces(content: types.Content) -> types.Content | None:
    parts = content.parts or []
    if (
        content.role == "user"
        and len(parts) >= 2
        and parts[0].text is not None
        and parts[0].text.startswith("For context:")
    ):
        remaining = [parts[0]] + [
            part
            for part in parts[1:]
            if not _is_tool_part(part)
            and not (part.text and _is_cross_agent_tool_transcript_text(part.text))
        ]
        if len(remaining) <= 1:
            return None
    else:
        remaining = [part for part in parts if not _is_tool_part(part)]
        if not remaining:
            return None

    if len(remaining) == len(parts):
        return content
    return types.Content(role=content.role, parts=remaining)


def _strip_completed_tool_traces(llm_request: LlmRequest) -> None:
    """Drop tool calls/results from completed turns while keeping the active tool tail."""
    contents = llm_request.contents
    if not contents:
        return

    active_tail_start = len(contents)
    if _is_tool_response_turn(llm_request):
        while active_tail_start > 0 and _has_tool_part(contents[active_tail_start - 1]):
            active_tail_start -= 1

    trimmed: list[types.Content] = []
    for content in contents[:active_tail_start]:
        cleaned = _strip_content_tool_traces(content)
        if cleaned is not None:
            trimmed.append(cleaned)

    trimmed.extend(contents[active_tail_start:])
    llm_request.contents = trimmed


def _inject_snapshot(llm_request: LlmRequest, png_bytes: bytes, label: str) -> None:
    # Strip any existing image parts so outgoing requests never carry more than one image.
    cleaned_contents: list[types.Content] = []
    for content in llm_request.contents:
        if not content.parts:
            continue
        remaining = [
            part
            for part in content.parts
            if not (
                part.inline_data is not None
                and part.inline_data.mime_type is not None
                and part.inline_data.mime_type.startswith("image/")
            )
        ]
        if remaining:
            content.parts = remaining
            cleaned_contents.append(content)

    cleaned_contents.append(
        types.Content(
            role="user",
            parts=[
                types.Part(text=label),
                types.Part.from_bytes(data=png_bytes, mime_type="image/png"),
            ],
        )
    )
    llm_request.contents = cleaned_contents


def build_studio(
    model: BaseLlm,
    canvas: Canvas,
    output_dir: Path,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
    min_rounds: int = 1,
) -> LoopAgent:
    """Build the Painter-Critic LoopAgent studio wired to a shared Canvas."""
    round_number = 0
    latest_snapshot: bytes | None = None

    def save_snapshot(callback_context: CallbackContext) -> None:
        nonlocal round_number, latest_snapshot
        round_number += 1
        latest_snapshot = canvas.to_png_bytes()
        path = output_dir / f"round_{round_number:03d}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(latest_snapshot)

    def inject_for_painter(
        callback_context: CallbackContext, llm_request: LlmRequest
    ) -> None:
        _strip_completed_tool_traces(llm_request)
        # Skip tool-response turns so LiteLLM/Gemma chat templates never see a user turn right after tool output.
        if latest_snapshot is None or _is_tool_response_turn(llm_request):
            return
        _inject_snapshot(
            llm_request,
            latest_snapshot,
            (
                f"Current Canvas Snapshot after Round {round_number} (200x200). "
                f"Use this Snapshot and the Critic's latest Critique for Round {round_number + 1}."
            ),
        )

    def inject_for_critic(
        callback_context: CallbackContext, llm_request: LlmRequest
    ) -> None:
        _strip_completed_tool_traces(llm_request)
        if latest_snapshot is None or _is_tool_response_turn(llm_request):
            return
        if round_number < min_rounds:
            guidance = (
                f"Do NOT call approve_drawing yet (Round {round_number} of {min_rounds} minimum Rounds). "
                "Find concrete ways to further elevate the artwork (shading, highlights, flame/smoke detail, "
                "starfield depth, proportions) and return your structured 3-part Critique."
            )
        else:
            guidance = (
                "Visually inspect this Snapshot and provide your Critique, "
                "or call approve_drawing if all rubric criteria are satisfied."
            )
        _inject_snapshot(
            llm_request,
            latest_snapshot,
            f"Snapshot for Round {round_number} (200x200). {guidance}",
        )

    def approve_drawing(reason: str, tool_context: ToolContext) -> str:
        """Approve the current drawing and end the Painter-Critic loop."""
        if round_number < min_rounds:
            return (
                f"Approval not allowed yet: currently on Round {round_number} of "
                f"{min_rounds} minimum required Rounds. Provide a structured Critique "
                "with concrete improvements instead."
            )
        tool_context.actions.escalate = True
        return f"Drawing approved: {reason}"

    painter = LlmAgent(
        name="painter",
        model=model,
        instruction=PAINTER_INSTRUCTION,
        tools=[*canvas.drawing_tools()],
        before_model_callback=inject_for_painter,
        after_agent_callback=save_snapshot,
    )

    critic = LlmAgent(
        name="critic",
        model=model,
        instruction=CRITIC_INSTRUCTION,
        tools=[approve_drawing],
        before_model_callback=inject_for_critic,
    )

    return LoopAgent(
        name="painter_critic_studio",
        sub_agents=[painter, critic],
        max_iterations=max_iterations,
    )
