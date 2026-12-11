# Painter–Critic Studio Specification

## Problem Statement

Building a single-pass image-drawing agent produces static, unverified output that cannot inspect or correct its own visual mistakes. To satisfy the assignment and demonstrate genuine multimodal agentic iteration, the user needs a self-contained Google ADK system where one agent draws a digital illustration on a 200×200 Canvas using multi-pixel drawing tools and a second agent visually inspects each rendered Snapshot, giving structured Critique until the artwork meets quality standards or hits the maximum Round limit—while preserving every Snapshot and the full conversation log for evaluation and write-up.

## Solution

Painter–Critic Studio is a runnable Python application built on Google ADK (`LoopAgent` + `LlmAgent`) and LiteLLM targeting any configured OpenAI-compatible multimodal model (e.g., Gemma 4 31B). Given the Subject *"a rocket in flight"*, the Painter iteratively constructs and refines a 200×200 RGB illustration using five Pillow-backed geometric and fill tools. At the end of each Painter turn, the system saves an unmodified PNG Snapshot (`round_NNN.png`). Both the Critic (every Round) and the Painter (from Round 2 onward) automatically receive the latest unmodified Snapshot via vision input so every Critique and revision is grounded in the actual rendered pixels. The Critic pushes for concrete improvements until a configurable minimum Round count is reached (default 5 on the CLI), after which it either returns a three-part Critique or approves the drawing to terminate the loop early (capped at 30 Rounds). At startup, the CLI checks and prints connection status (with a 30-second timeout), and during execution a 120-second no-traffic watchdog stops cleanly if the endpoint stalls. Each execution saves all Snapshots and a complete conversation log into a dedicated timestamped run directory so multiple runs are preserved side by side.

## User Stories

1. As a student running the assignment, I want to launch the entire Painter–Critic Studio from a single CLI command, so that the system runs end to end without manual intervention.
2. As a student running multiple experiments, I want each run to write its outputs into a timestamped folder by default, so that earlier runs are never accidentally overwritten.
3. As a student comparing runs or preparing a submission, I want an optional CLI flag to override the output directory, so that I can direct a run's artifacts wherever I need.
4. As a student configuring the model endpoint, I want the application to read the API base URL, API key, and model identifier (`API_BASE_URL`, `API_KEY`, `MODEL_ID`) from the local environment configuration, so that any OpenAI-compatible provider works with no hardcoded secrets or hostnames.
5. As a student using a single multimodal model, I want both the Painter and the Critic to run on the same configured LiteLLM model, so that setup stays simple and consistent.
6. As a course grader verifying framework compliance, I want both the Painter and the Critic implemented as Google ADK `LlmAgent` instances, so that the solution is genuinely built on ADK rather than raw API calls.
7. As a course grader verifying orchestration compliance, I want the Painter–Critic Rounds orchestrated by ADK's built-in `LoopAgent` rather than a manual Python loop, so that turn sequencing and termination follow ADK's native workflow model.
8. As a course grader inspecting iterative progress, I want each Round to consist of exactly one Painter turn followed by one Critic turn, so that every Critique corresponds directly to a single Snapshot.
9. As a course grader checking safety bounds, I want the loop to stop automatically after at most 30 Rounds if the Critic never approves, so that a run cannot loop indefinitely.
10. As a Critic evaluating the artwork, I want a dedicated approval tool that terminates the `LoopAgent` early, so that the session ends as soon as the drawing meets all visual criteria.
11. As a Painter starting a new artwork, I want a fresh blank white 200×200 RGB Canvas, so that I paint the entire scene—including the dark night sky—myself.
12. As a Painter creating the Subject *"a rocket in flight"*, I want a clear visual checklist in my instructions (dark starry night sky, sleek red-and-white rocket body, pointed nose cone, circular porthole, side fins, bright orange-and-yellow exhaust flame with smoke plumes, distant stars or planet), so that I have concrete visual landmarks to build toward.
13. As a Painter drawing on the Canvas, I want five distinct multi-pixel drawing tools (rectangle, ellipse, polygon, line, and flood fill) with optional fill, outline, and line width parameters, so that I can compose layered shapes efficiently each Round.
14. As a Painter making progress across Rounds, I want my instructions to encourage 3–10 meaningful drawing calls per Round, so that each Snapshot shows clear, observable progress without stalling or over-calling.
15. As a Painter specifying coordinates on a 200×200 grid, I want integer coordinates in the range `0..199` with `(0, 0)` at the top-left corner, so that positioning is unambiguous.
16. As a Painter specifying colors, I want to pass `#RRGGBB` hex strings (with standard named-color fallback), so that color selection is reliable and forgiving.
17. As a Painter that occasionally passes swapped bounding-box corners or slightly out-of-bounds coordinates, I want the drawing tools to normalize corners and clamp coordinates to `0..199` automatically, so that minor arithmetic slips never crash a multi-round run.
18. As a Painter that passes an invalid color string, malformed coordinates/width, or invalid polygon vertices, I want the tool to return a clear error message instead of raising an unhandled exception, so that I can self-correct on the next tool call.
19. As a course grader inspecting artwork progression, I want a PNG Snapshot (`round_001.png`, `round_002.png`, ...) saved automatically at the end of every Painter turn, so that every Round's visual state is preserved—even if the Painter made multiple tool calls or zero tool calls in that Round.
20. As a Critic reviewing a Round, I want the latest unmodified Snapshot injected automatically into my model input before every evaluation, so that my Critique is always based on the actual rendered image without needing to call a separate viewing tool.
21. As a Painter revising the artwork from Round 2 onward, I want the latest unmodified Snapshot injected automatically into my model input alongside the Critic's latest Critique, so that I can visually verify where existing shapes sit before making edits.
22. As a developer managing context-window limits over up to 30 Rounds, I want the Canvas PNG and completed-turn tool call/result payloads stripped transiently per model call rather than accumulating in outgoing requests, so that at most one image is ever sent per request and prompt size stays lean while Painter summaries, Critic Critiques, and the full conversation log remain preserved.
23. As a Painter acting on feedback, I want the Critic's Critique to follow a consistent three-part structure (*What works well*, *What needs improvement*, *Specific next steps*), so that every revision has concrete, actionable guidance.
24. As a course grader assessing evaluation quality, I want the Critic to judge each Snapshot against an explicit visual rubric for the Subject (silhouette and symmetry, nose cone and fins, porthole, exhaust flame, starry sky, overall polish) and keep finding improvements until a configurable minimum Round count (`--min-rounds`, default 5 on the CLI) is reached, so that the artwork undergoes genuine multi-round refinement instead of premature approval.
25. As a course grader auditing agent interactions, I want the full conversation log between the Painter and the Critic—including Painter tool calls, tool results, Painter summaries, and Critic Critiques or approval—saved to a readable log file in the run directory, so that I can trace every decision across all Rounds.
26. As a student submitting the assignment, I want a pinned requirements export and a clear README documenting setup, run instructions, the Subject prompt, architectural and tool design choices, and observations on the resulting Snapshots, so that all deliverables are complete and reproducible.

## Implementation Decisions

### Module Architecture
- **Canvas & Drawing Tools Module**: Owns the in-memory 200×200 RGB `Canvas` (initialized to solid white), exposes five Pillow-backed drawing operations (`draw_rectangle`, `draw_ellipse`, `draw_polygon`, `draw_line`, `flood_fill`), and provides Snapshot serialization to PNG bytes (`to_png_bytes`). Tool functions are bound to a `Canvas` instance so ADK exposes clean, JSON-schema-friendly signatures without leaking internal state.
- **Agents & Orchestration Module**: Provides a studio factory that accepts a configured ADK model (`BaseLlm`), a `Canvas`, an output directory, an optional max-round limit (defaulting to 30), and an optional `min_rounds` threshold. It constructs the `Painter` `LlmAgent`, the `Critic` `LlmAgent` (with its `approve_drawing` tool), the `LoopAgent(sub_agents=[painter, critic], max_iterations=30)`, and all agent/model callbacks.
- **CLI & Runner Module**: Loads provider-agnostic environment variables (`API_BASE_URL`, `API_KEY`, `MODEL_ID`), instantiates the `LiteLlm` model adapter, runs a startup connection check that prints reachability status to the terminal, creates the timestamped run directory (or uses `--output-dir`, clearing any stale `round_*.png` files before starting), executes the ADK `Runner` with a 120-second no-traffic watchdog (30s for the startup check), streams/captures every agent event, and writes the complete human-readable conversation log (even on timeout or interruption).

### Orchestration & Stopping Contract (Respects ADR 0001)
- Uses ADK `LoopAgent` with `max_iterations=30`, accepting ADK 2.14.1's `DeprecationWarning` as explicitly permitted by the assignment.
- One `Round` equals one iteration of `LoopAgent`: `Painter` runs to completion (making 0..N tool calls and returning a brief summary), then `Critic` runs to completion.
- `Critic` stops the loop early by calling `approve_drawing`, which sets `tool_context.actions.escalate = True` and records the final approval message—provided `round_number >= min_rounds`. Before `min_rounds` is reached (CLI default `--min-rounds 5`), both the Critic's injected per-round guidance and `approve_drawing` reject early approval and instruct the Critic to return a structured Critique with further improvements.

### Vision Injection & Context Management (Respects ADR 0002 & ADR 0003)
- Both agents receive the clean, unmodified Canvas PNG (no coordinate grid or overlay).
- A `before_model_callback` attaches the current PNG bytes transiently to the outgoing `LlmRequest` for the `Critic` on every Round and for the `Painter` from Round 2 onward, skipping tool-response turns so LiteLLM/Gemma chat templates never see a user turn immediately after tool output.
- On every model call (including tool-response turns), `before_model_callback` also transiently strips completed-turn tool calls and results—both the agent's own `function_call`/`function_response` parts and ADK's cross-agent tool transcript messages—while preserving the currently executing turn's trailing tool sequence and all Painter summaries and Critic Critiques across Rounds.
- Because both Snapshot injection and tool-trace trimming happen transiently on `LlmRequest` rather than mutating ADK's session events, session history and `conversation_log.md` retain the complete trace while never accumulating more than one image or stale tool-call JSON per LLM request.
- A Painter `after_agent_callback` increments the Round counter and writes `round_NNN.png` (zero-padded to 3 digits) to the run directory before the `Critic` executes, guaranteeing one Snapshot per Round even if the Painter makes zero tool calls.

### Drawing Tool Contracts
- All coordinates are integers on a `0..199` grid with `(0, 0)` at top-left.
- Bounding-box tools (`draw_rectangle`, `draw_ellipse`) automatically swap inverted corners (`x0 > x1` or `y0 > y1`) and clamp all coordinates to `0..199`.
- `draw_line` and `draw_polygon` clamp all coordinates to `0..199`. `draw_polygon` requires at least 3 `[x, y]` coordinate pairs and returns an informative error string if fewer or malformed points are provided.
- Colors accept `#RRGGBB` hex strings (with Pillow's built-in color parser as fallback). Invalid color strings and non-numeric coordinates or widths return an informative error string rather than raising an exception.
- `flood_fill` clamps the seed `(x, y)` to `0..199` and fills contiguous pixels matching the seed color with the target color.
- Every tool returns a concise confirmation string describing what was drawn (or the validation error) so the Painter has clear feedback in its tool trace.

### Dependencies & Deliverables
- Declare `pillow`, `httpx`, and `python-dotenv` in the project dependencies alongside pinned `google-adk==2.14.1` and `litellm==1.109.1`.
- Export a pinned requirements file via `uv` for submission compatibility.
- Document setup, execution, Subject prompt, design choices (LoopAgent pattern, 5-tool set, transient vision injection), and post-run visual observations in the repository README.

## Testing Decisions

### What Makes a Good Test
- Tests verify **external behavior and observable contracts** (saved PNG pixels and dimensions, exact Snapshot bytes delivered to each agent, Round sequencing, early termination via approval vs max-round cutoff, error-recovery strings, and conversation log contents), never private helper internals or prompt phrasing details.

### Testing Seams & Modules Covered
- **Primary seam — injectable ADK `BaseLlm` at the studio factory boundary**: By accepting the `model` instance in the studio builder instead of instantiating `LiteLlm` internally, end-to-end tests supply a lightweight scripted `BaseLlm` and execute the real ADK `Runner`, real `LoopAgent`, real `Painter` and `Critic` agents, real drawing tools, real `before_model_callback` vision injection, real `after_agent_callback` Snapshot saving, and real conversation logging completely offline and deterministically.
  - Verifies multi-round execution produces sequential `round_001.png`, `round_002.png`, ... files with mutated pixels.
  - Verifies `Critic` receives the exact unmodified Snapshot PNG on every Round, `Painter` receives it from Round 2 onward, and each LLM request carries at most one image `Part`.
  - Verifies `Critic` calling `approve_drawing` stops the loop early via escalation, and that omitting approval stops cleanly at `max_iterations`.
  - Verifies a Painter no-op Round still saves a Snapshot and hands off to the Critic.
  - Verifies the conversation log captures both agents' messages and tool activity.
- **Direct (seam-free) tests on the Canvas & Drawing Tools module**: Exercise all five public drawing tools against a real 200×200 `Canvas` to verify pixel mutations, swapped-corner normalization, out-of-bounds clamping, and non-crashing error responses for invalid colors, malformed coordinates/widths, or invalid/fewer-than-3-point polygons.

### Prior Art
- This is a greenfield repository with no existing test suite. The tests introduced here will establish `pytest` as the project's test runner using temporary directories for Snapshot and log outputs.

## Out of Scope

- Interactive human-in-the-loop critique or live GUI canvas preview during execution.
- Coordinate grid overlays or visual annotation guides injected onto the Painter's vision input.
- Alternative orchestration engines (`Workflow`, LangGraph, or manual Python loops).
- Undo/redo stacks, layer blending, alpha compositing, or freehand brush/bezier tools beyond the five geometric and fill primitives.
- Multi-model routing (using different LLMs for Painter vs Critic) or automatic prompt/subject generation.
- Fallback environment variable aliases for typos or provider-specific names in `.env` (configuration strictly expects `API_BASE_URL`, `API_KEY`, and `MODEL_ID`).

## Further Notes

- Ensure `.env` defines `API_BASE_URL`, `API_KEY`, and `MODEL_ID` for your chosen OpenAI-compatible multimodal endpoint before running live sessions.
- `LoopAgent` in `google-adk==2.14.1` emits a `DeprecationWarning`; this is expected and explicitly permitted by the assignment specification.
- After running a full live session against Gemma 4 31B, review the generated Snapshots in the timestamped output folder and fill in the README's *Observations on Output Images* section (what went well and what went wrong) before final submission.
- Domain vocabulary is maintained in the repository glossary (`Canvas`, `Subject`, `Round`, `Snapshot`, `Painter`, `Critic`, `Critique`), and the two key architectural trade-offs are recorded as ADRs.
