import argparse
import asyncio
import json
import os
import sys
from collections.abc import Mapping
from datetime import datetime
from pathlib import Path

import httpx
from dotenv import load_dotenv
from google.adk.models import BaseLlm
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from assignment_3.agents import (
    DEFAULT_MAX_ITERATIONS,
    DEFAULT_MIN_ROUNDS,
    SUBJECT,
    build_studio,
)
from assignment_3.canvas import Canvas

REQUIRED_ENV_VARS = ("API_BASE_URL", "API_KEY", "MODEL_ID")
IDLE_TIMEOUT_SECONDS = 120.0


def load_model_from_env(env: Mapping[str, str] | None = None) -> BaseLlm:
    """Load OpenAI-compatible LiteLLM configuration from environment variables."""
    if env is None:
        os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")
        load_dotenv()
        source: Mapping[str, str] = os.environ
    else:
        source = env

    missing = [key for key in REQUIRED_ENV_VARS if not source.get(key, "").strip()]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(
            f"Missing required environment variable(s): {joined}. "
            "Set them in .env or the shell environment."
        )

    base_url = source["API_BASE_URL"].strip()
    api_key = source["API_KEY"].strip()
    model_id = source["MODEL_ID"].strip()
    model_name = model_id if model_id.startswith("openai/") else f"openai/{model_id}"

    from google.adk.models.lite_llm import LiteLlm

    return LiteLlm(model=model_name, api_base=base_url, api_key=api_key)


def resolve_output_dir(
    output_dir: Path | None = None,
    base_dir: Path = Path("output"),
    now: datetime | None = None,
) -> Path:
    """Return the run output directory, defaulting to a timestamped folder under output/."""
    target = (
        output_dir
        if output_dir is not None
        else base_dir / (now or datetime.now()).strftime("%Y%m%d_%H%M%S")
    )
    target.mkdir(parents=True, exist_ok=True)
    return target


def check_connection(
    base_url: str,
    api_key: str,
    timeout: float = 30.0,
) -> bool:
    """Check endpoint reachability and print connection status to the terminal."""
    url = f"{base_url.rstrip('/')}/models"
    print(f"Connection status: checking {base_url}...", flush=True)
    try:
        response = httpx.get(
            url,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=timeout,
        )
    except httpx.TimeoutException:
        print(
            f"Connection status: timed out after {timeout:.0f}s with no response from {base_url}. Stopping.",
            flush=True,
        )
        return False
    except (httpx.HTTPError, httpx.InvalidURL) as exc:
        print(f"Connection status: unreachable ({exc}). Stopping.", flush=True)
        return False

    if response.status_code in (401, 403):
        print(
            f"Connection status: authentication failed (HTTP {response.status_code}). Stopping.",
            flush=True,
        )
        return False
    if response.status_code >= 500:
        print(
            f"Connection status: server error (HTTP {response.status_code}). Stopping.",
            flush=True,
        )
        return False

    print(
        f"Connection status: connected to {base_url} (HTTP {response.status_code}).",
        flush=True,
    )
    return True


def run_studio(
    model: BaseLlm,
    output_dir: Path,
    max_rounds: int = DEFAULT_MAX_ITERATIONS,
    min_rounds: int = 1,
    idle_timeout: float = IDLE_TIMEOUT_SECONDS,
) -> Path:
    """Execute a full Painter-Critic Studio session and write conversation_log.md."""
    output_dir.mkdir(parents=True, exist_ok=True)
    for stale in output_dir.glob("round_*.png"):
        stale.unlink()
    canvas = Canvas()
    studio = build_studio(
        model=model,
        canvas=canvas,
        output_dir=output_dir,
        max_iterations=max_rounds,
        min_rounds=min_rounds,
    )

    lines: list[str] = [
        "# Painter–Critic Studio Conversation Log",
        "",
        f"- **Subject**: {SUBJECT}",
        f"- **Max Rounds**: {max_rounds}",
        "",
    ]

    async def _execute() -> None:
        runner = Runner(
            app_name="painter_critic_studio",
            agent=studio,
            session_service=InMemorySessionService(),
            auto_create_session=True,
        )
        round_num = 0
        current_author: str | None = None

        events = runner.run_async(
            user_id="studio_user",
            session_id="studio_session",
            new_message=types.Content(
                role="user",
                parts=[
                    types.Part(
                        text=(f"Begin Round 1: draw {SUBJECT} on the 200x200 Canvas.")
                    )
                ],
            ),
        )
        try:
            while True:
                try:
                    event = await asyncio.wait_for(anext(events), timeout=idle_timeout)
                except StopAsyncIteration:
                    break
                except TimeoutError:
                    print(
                        f"Info: no traffic received for {idle_timeout:.0f}s. Stopping execution.",
                        flush=True,
                    )
                    lines.append(
                        f"\n*Stopped after {idle_timeout:.0f}s with no traffic.*\n"
                    )
                    break

                author = event.author
                if author not in ("painter", "critic"):
                    continue

                parts = (
                    event.content.parts if event.content and event.content.parts else []
                )
                if not parts:
                    continue

                if author == "painter" and current_author != "painter":
                    round_num += 1
                    lines.append(f"## Round {round_num}")
                    lines.append("")
                    lines.append("### Painter")
                    lines.append("")
                    print(f"[Round {round_num}] Painter is drawing...", flush=True)
                elif author == "critic" and current_author != "critic":
                    lines.append("### Critic")
                    lines.append("")
                    print(
                        f"[Round {round_num}] Critic is reviewing round_{round_num:03d}.png...",
                        flush=True,
                    )

                current_author = author

                for part in parts:
                    if part.function_call is not None:
                        args_json = json.dumps(
                            part.function_call.args or {}, ensure_ascii=False
                        )
                        lines.append(
                            f"- **Tool call**: `{part.function_call.name}({args_json})`"
                        )
                    elif part.function_response is not None:
                        response_json = json.dumps(
                            part.function_response.response or {}, ensure_ascii=False
                        )
                        lines.append(
                            f"- **Tool result** (`{part.function_response.name}`): {response_json}"
                        )
                    elif part.text and part.text.strip():
                        lines.append("")
                        lines.append(part.text.strip())
                        lines.append("")
        finally:
            await events.aclose()

    log_path = output_dir / "conversation_log.md"
    try:
        asyncio.run(_execute())
    finally:
        log_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    return log_path


def main(argv: list[str] | None = None) -> None:
    """CLI entry point for Painter-Critic Studio."""
    parser = argparse.ArgumentParser(
        description="Run the Painter-Critic Studio ADK multi-agent drawing loop."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for Snapshots and conversation_log.md (default: output/<timestamp>).",
    )
    parser.add_argument(
        "--min-rounds",
        type=int,
        default=DEFAULT_MIN_ROUNDS,
        help=f"Minimum Rounds before the Critic may approve (default: {DEFAULT_MIN_ROUNDS}).",
    )
    args = parser.parse_args(argv)

    try:
        model = load_model_from_env()
    except ValueError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc

    if not check_connection(
        base_url=os.environ["API_BASE_URL"].strip(),
        api_key=os.environ["API_KEY"].strip(),
    ):
        raise SystemExit(1)

    run_dir = resolve_output_dir(output_dir=args.output_dir)
    print(f"Output directory: {run_dir}", flush=True)
    log_path = run_studio(model=model, output_dir=run_dir, min_rounds=args.min_rounds)
    snapshots = sorted(run_dir.glob("round_*.png"))
    print(
        f"Finished after {len(snapshots)} Round(s). "
        f"Snapshots and log saved to {run_dir} ({log_path.name})."
    )
