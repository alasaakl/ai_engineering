# Painter–Critic Studio Tickets

Dependency-ordered vertical slices for the Painter–Critic Studio specification. Work the frontier: any ticket whose blockers are all complete can start immediately.

---

# 01: Tracer-bullet Painter–Critic LoopAgent end to end

**What to build:** Stand up the first complete vertical slice of Painter–Critic Studio using Google ADK's `LoopAgent` (per ADR 0001). Add `pillow` and `pytest` to the project dependencies, create a 200×200 blank white RGB `Canvas` with a single working drawing tool (`draw_rectangle`), wire a `Painter` `LlmAgent` and a `Critic` `LlmAgent` (with an `approve_drawing` tool that sets `escalate = True`) inside a `LoopAgent` constructed through a studio factory accepting an injectable ADK `BaseLlm`, save `round_001.png` via Painter's `after_agent_callback`, and prove the entire ADK `Runner` loop executes end to end offline using a scripted `BaseLlm`.

**Blocked by:** None (can start immediately)

**Status:** done

- [x] `pillow` is added as a runtime dependency and `pytest` as a dev dependency
- [x] A fresh `Canvas` initializes as a 200×200 RGB solid white surface and supports `draw_rectangle`
- [x] The studio factory accepts an injectable ADK `BaseLlm`, a `Canvas`, an output directory, and a `max_iterations` parameter (defaulting to 30)
- [x] `Painter` and `Critic` are ADK `LlmAgent` instances orchestrated by `LoopAgent(sub_agents=[painter, critic], max_iterations=...)`
- [x] Painter's `after_agent_callback` writes `round_001.png` to the output directory before `Critic` runs
- [x] `Critic` calling `approve_drawing` sets `tool_context.actions.escalate = True` and stops the `LoopAgent` cleanly
- [x] An end-to-end `pytest` test using a scripted `BaseLlm` verifies that one `Round` mutates the `Canvas`, writes a valid 200×200 PNG `Snapshot`, and stops on approval

---

# 02: Full 5-tool drawing toolkit with validation and recovery

**What to build:** Expand the `Canvas` drawing toolkit to all five Pillow-backed multi-pixel primitives (`draw_rectangle`, `draw_ellipse`, `draw_polygon`, `draw_line`, `flood_fill`) with resilient input handling so LLM arithmetic or formatting slips never abort a run. All tools operate on integer coordinates in `0..199` with `(0, 0)` at top-left, accept `#RRGGBB` hex colors (with Pillow named-color fallback) plus optional `fill`, `outline`, and `width` parameters where applicable, automatically normalize swapped bounding-box corners and clamp out-of-bounds coordinates, and return descriptive error strings instead of raising exceptions on invalid colors or polygons with fewer than three points.

**Blocked by:** 01: Tracer-bullet Painter–Critic LoopAgent end to end

**Status:** done

- [x] `Painter` has all five drawing tools bound to the shared `Canvas`: `draw_rectangle`, `draw_ellipse`, `draw_polygon`, `draw_line`, and `flood_fill`
- [x] Bounding-box tools (`draw_rectangle`, `draw_ellipse`) automatically swap inverted corners (`x0 > x1` or `y0 > y1`) and clamp coordinates to `0..199`
- [x] `draw_line`, `draw_polygon`, and `flood_fill` clamp coordinates to `0..199`
- [x] Valid `#RRGGBB` hex colors and standard Pillow color names render accurately; invalid color strings return a clear error message without raising
- [x] `draw_polygon` with fewer than 3 vertices returns a clear error message without raising
- [x] Every tool returns a concise confirmation string describing what was drawn
- [x] Direct `pytest` tests exercise all five tools on a real 200×200 `Canvas`, covering pixel mutations, corner normalization, clamping, and error recovery

---

# 03: Transient vision injection and multi-round Critique loop

**What to build:** Complete the multimodal visual feedback loop (per ADR 0002) and agent instructions. Add a `before_model_callback` that transiently attaches the clean, unmodified `Canvas` PNG bytes to every `Critic` model call and to `Painter` model calls from Round 2 onward, ensuring at most one image is ever present in any request while full text session history is preserved across Rounds. Author the full *"a rocket in flight"* `Subject` visual checklist and 3–10 tool-call pacing guidance for `Painter`, and the explicit visual rubric and three-part `Critique` structure (*What works well*, *What needs improvement*, *Specific next steps*) with a configurable minimum Round threshold (`--min-rounds`, default 5 on the CLI) before `Critic` may approve.

**Blocked by:** 01: Tracer-bullet Painter–Critic LoopAgent end to end

**Status:** done

- [x] `Critic` receives the exact unmodified latest `Snapshot` PNG on every `Round` via `before_model_callback`
- [x] `Painter` receives the exact unmodified latest `Snapshot` PNG from Round 2 onward (and not a duplicate stack of historical images)
- [x] No outgoing LLM request ever contains more than one image part, while multi-round text history remains intact
- [x] `Painter` instructions encode the *"a rocket in flight"* `Subject` visual checklist and encourage 3–10 meaningful drawing calls per `Round`
- [x] `Critic` instructions enforce the three-part `Critique` format and explicit visual rubric, calling `approve_drawing` only when all criteria are satisfied
- [x] End-to-end scripted `BaseLlm` tests verify: multi-round `round_001.png` / `round_002.png` progression, exact PNG bytes delivered to both agents, single-image cap per request, Snapshot saving on a Painter no-op Round, early approval termination, and clean termination at `max_iterations`

---

# 04: CLI runner, LiteLLM configuration, timestamped outputs, and conversation log

**What to build:** Wire the production CLI entry point so the studio runs end to end from the command line against the configured LiteLLM endpoint. Load `API_BASE_URL`, `API_KEY`, and `MODEL_ID` from the local environment, instantiate `LiteLlm` for both `Painter` and `Critic`, create a timestamped run directory under `output/` by default (with an optional `--output-dir` CLI override so multiple runs are preserved), execute the ADK `Runner`, and write a complete human-readable conversation log capturing every Round's Painter tool calls, tool results, Painter summaries, and Critic Critiques or approval alongside the `round_NNN.png` Snapshots.

**Blocked by:** 01: Tracer-bullet Painter–Critic LoopAgent end to end, 02: Full 5-tool drawing toolkit with validation and recovery, 03: Transient vision injection and multi-round Critique loop

**Status:** done

- [x] Running the project CLI script or module executes a full Painter–Critic Studio session without manual intervention
- [x] Configuration reads `API_BASE_URL`, `API_KEY`, and `MODEL_ID` from `.env` / environment and fails fast with a clear message if any required variable is missing
- [x] By default, each run writes into a fresh timestamped folder under `output/` so prior runs are preserved; passing `--output-dir` overrides the destination
- [x] Every run writes a complete conversation log in the run directory containing Round headers, Painter tool calls/results, Painter responses, and Critic Critiques or final approval
- [x] End-to-end tests verify timestamped directory creation, `--output-dir` override, missing-env error handling, and conversation log completeness

---

# 05: Live run verification, pinned requirements export, and submission README

**What to build:** Verify the complete system live against Gemma 4 31B on Lehmus and finalize all assignment deliverables. Run a real multi-round session to generate the submission Snapshots and conversation log, inspect the rendered artwork, export pinned dependencies for submission, and write the repository README covering setup and run instructions, the chosen `Subject` prompt, architectural and tool design decisions (including `LoopAgent`, the five-tool set, and transient vision injection), and candid observations on what went well and what went wrong in the Painter's output images.

**Blocked by:** 04: CLI runner, LiteLLM configuration, timestamped outputs, and conversation log

**Status:** done

- [x] A live run against Lehmus (Gemma 4 31B) completes cleanly without unhandled errors, producing sequential `round_NNN.png` Snapshots and a full conversation log
- [x] Pinned dependencies are exported to a requirements file with exact versions
- [x] The repository README documents setup, environment variables, run instructions, the `Subject` prompt, design decisions (orchestration pattern, vision injection, drawing tools), and visual observations on the live run's Snapshots
- [x] All automated `pytest` tests pass cleanly
