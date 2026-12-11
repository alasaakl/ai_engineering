import asyncio
from collections.abc import AsyncGenerator
from datetime import datetime
from pathlib import Path

import httpx
import pytest
from google.adk.models import BaseLlm
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse

from assignment_3 import (
    check_connection,
    load_model_from_env,
    main,
    resolve_output_dir,
    run_studio,
)
from tests.test_studio_loop import ScriptedLlm, _fn_call, _text


def test_resolve_output_dir_uses_timestamp_by_default_and_respects_override(
    tmp_path: Path,
) -> None:
    fixed_time = datetime(2026, 12, 10, 22, 45, 30)
    default_dir = resolve_output_dir(base_dir=tmp_path / "output", now=fixed_time)
    assert default_dir == tmp_path / "output" / "20261210_224530"
    assert default_dir.is_dir()

    custom_dir = resolve_output_dir(output_dir=tmp_path / "custom_run")
    assert custom_dir == tmp_path / "custom_run"
    assert custom_dir.is_dir()


def test_load_model_from_env_fails_fast_when_vars_missing() -> None:
    with pytest.raises(ValueError, match="API_KEY"):
        load_model_from_env(
            env={"API_BASE_URL": "https://example.test/v1", "MODEL_ID": "abc"}
        )

    with pytest.raises(ValueError, match="API_BASE_URL"):
        load_model_from_env(env={})


def test_load_model_from_env_prefixes_openai_for_bare_model_id() -> None:
    model = load_model_from_env(
        env={
            "API_BASE_URL": "https://api.example.com/v1",
            "API_KEY": "secret-key",
            "MODEL_ID": "gemma-4-31b",
        }
    )
    assert model.model == "openai/gemma-4-31b"

    already_prefixed = load_model_from_env(
        env={
            "API_BASE_URL": "https://api.example.com/v1",
            "API_KEY": "secret-key",
            "MODEL_ID": "openai/gemma-4-31b",
        }
    )
    assert already_prefixed.model == "openai/gemma-4-31b"

    slashed = load_model_from_env(
        env={
            "API_BASE_URL": "https://api.example.com/v1",
            "API_KEY": "secret-key",
            "MODEL_ID": "google/gemma-4-31b-it",
        }
    )
    assert slashed.model == "openai/google/gemma-4-31b-it"


def test_run_studio_writes_complete_conversation_log_and_snapshots(
    tmp_path: Path,
) -> None:
    model = ScriptedLlm(
        responses=[
            # Round 1
            _fn_call(
                "draw_rectangle",
                {"x0": 0, "y0": 0, "x1": 199, "y1": 199, "fill": "#0B1026"},
            ),
            _text("Painted the night sky background."),
            _text(
                "What works well: Clean dark sky.\n"
                "What needs improvement: No rocket yet.\n"
                "Specific next steps: Draw a red rocket body."
            ),
            # Round 2
            _fn_call(
                "draw_polygon",
                {
                    "points": [[100, 40], [80, 120], [120, 120]],
                    "fill": "#E63946",
                },
            ),
            _text("Added the red rocket silhouette."),
            _fn_call("approve_drawing", {"reason": "Rocket looks crisp and complete."}),
            _text("Final drawing approved."),
        ]
    )

    log_path = run_studio(model=model, output_dir=tmp_path)

    assert (tmp_path / "round_001.png").exists()
    assert (tmp_path / "round_002.png").exists()
    assert log_path == tmp_path / "conversation_log.md"
    assert log_path.exists()

    log_text = log_path.read_text(encoding="utf-8")
    assert "## Round 1" in log_text
    assert "## Round 2" in log_text
    assert "draw_rectangle" in log_text
    assert "Drew rectangle" in log_text
    assert "Painted the night sky background." in log_text
    assert "What needs improvement: No rocket yet." in log_text
    assert "draw_polygon" in log_text
    assert "approve_drawing" in log_text
    assert "Final drawing approved." in log_text


def test_main_exits_nonzero_with_message_when_env_missing(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("assignment_3.load_dotenv", lambda: None)
    for var in ("API_BASE_URL", "API_KEY", "MODEL_ID"):
        monkeypatch.delenv(var, raising=False)

    with pytest.raises(SystemExit) as exc_info:
        main([])

    assert exc_info.value.code == 1
    assert "API_KEY" in capsys.readouterr().err


def test_check_connection_prints_status_for_success_and_timeout(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        httpx,
        "get",
        lambda url, headers, timeout: httpx.Response(
            200, request=httpx.Request("GET", url)
        ),
    )
    assert check_connection("https://api.example.com/v1", "key", timeout=5.0) is True
    assert "connected" in capsys.readouterr().out.lower()

    def raise_timeout(
        url: str, headers: dict[str, str], timeout: float
    ) -> httpx.Response:
        raise httpx.ConnectTimeout("timed out")

    monkeypatch.setattr(httpx, "get", raise_timeout)
    assert check_connection("https://api.example.com/v1", "key", timeout=30.0) is False
    out = capsys.readouterr().out.lower()
    assert "timed out" in out and "30s" in out


def test_check_connection_handles_malformed_url(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert check_connection("http://bad host:abc/v1", "key") is False
    assert "unreachable" in capsys.readouterr().out.lower()


def test_run_studio_clears_stale_snapshots_when_reusing_output_dir(
    tmp_path: Path,
) -> None:
    stale_snapshot = tmp_path / "round_009.png"
    stale_snapshot.write_bytes(b"stale")

    model = ScriptedLlm(
        responses=[
            _fn_call(
                "draw_rectangle",
                {"x0": 0, "y0": 0, "x1": 199, "y1": 199, "fill": "#0B1026"},
            ),
            _text("Painted sky."),
            _fn_call("approve_drawing", {"reason": "Done."}),
            _text("Approved."),
        ]
    )

    run_studio(model=model, output_dir=tmp_path)

    assert (tmp_path / "round_001.png").exists()
    assert not stale_snapshot.exists()


def test_run_studio_stops_after_idle_timeout_and_prints_info(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    class StallingLlm(BaseLlm):
        model: str = "stalling-test-model"

        async def generate_content_async(
            self, llm_request: LlmRequest, stream: bool = False
        ) -> AsyncGenerator[LlmResponse, None]:
            await asyncio.sleep(5)
            yield LlmResponse()

    log_path = run_studio(model=StallingLlm(), output_dir=tmp_path, idle_timeout=0.05)

    out = capsys.readouterr().out.lower()
    assert "no traffic" in out
    assert "stopping" in out
    assert log_path.exists()
