# Painter–Critic Studio (Assignment 3)

An iterative multimodal multi-agent drawing system built with **Google ADK** (`google-adk==2.14.1`) and **LiteLLM** (`litellm==1.109.1`). A **Painter** agent draws a 200×200 digital illustration using multi-pixel Pillow tools while a **Critic** agent visually inspects each rendered PNG **Snapshot** and returns structured **Critiques** until the artwork is approved or the 30-Round limit is reached.

## Subject Prompt

**Subject:** *a rocket in flight*

The Painter is given a concrete visual checklist for the 200×200 Canvas:
- Dark starry night sky background with distant stars (and optionally a small moon or planet)
- Sleek red-and-white rocket body blasting upward or diagonally
- Pointed nose cone cleanly aligned with the fuselage
- Symmetric side fins attached to the lower body
- Circular porthole window on the fuselage
- Bright orange-and-yellow exhaust flame with layered smoke plumes trailing behind

## Setup & How to Run

### Prerequisites
- Python 3.12+
- An OpenAI-compatible API endpoint serving a multimodal (vision + tool-calling) model

### Installation

Using `uv` (recommended):
```bash
uv sync
```

Or using `pip` with the pinned [requirements.txt](requirements.txt):
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install --no-deps -e .
```

### Configuration

Create a `.env` file in the project root:
```dotenv
API_BASE_URL=https://your-openai-compatible-endpoint/v1
API_KEY=<your-api-key>
MODEL_ID=<multimodal-model-id>
```

### Running the Studio

```bash
uv run assignment-3
```
(Or `python -m assignment_3`.)

Each run creates a fresh timestamped folder under `output/YYYYMMDD_HHMMSS/` containing:
- `round_001.png`, `round_002.png`, ... — the saved 200×200 PNG Snapshots from every Round
- `conversation_log.md` — the complete Painter–Critic conversation log (tool calls, tool results, summaries, Critiques, and final approval)

To write into a specific folder or require more refinement rounds before the Critic may approve (default `--min-rounds 5`):
```bash
uv run assignment-3 --output-dir output/my_run --min-rounds 8
```

### Running Tests

```bash
uv run pytest
```

## Design Decisions

### Orchestration Pattern (`LoopAgent` Generator–Critic Loop)
- Both **Painter** and **Critic** are ADK `LlmAgent` instances orchestrated by `LoopAgent(sub_agents=[painter, critic], max_iterations=30)` (see [ADR 0001](docs/adr/0001-loop-agent-orchestration.md)). `LoopAgent` maps 1:1 to the two-step Round model (Painter → Critic) and provides a built-in `max_iterations` guard with less boilerplate than `Workflow`, whereas `SequentialAgent` runs only once and cannot iterate until approval.
- Each Round is strictly one Painter turn followed by one Critic turn.
- The Critic terminates the loop early by calling `approve_drawing`, which sets `tool_context.actions.escalate = True`. No manual Python loop is used.
- `--min-rounds 5` (CLI default) prevents premature approval on rough early Rounds 1–2 by rejecting `approve_drawing` and prompting for further refinement until the threshold is reached. At startup, the CLI runs a `/models` reachability check (30s timeout), and during execution a runtime no-traffic idle-timeout watchdog (120s timeout) stops cleanly if the endpoint stalls.
- `LoopAgent` emits a `DeprecationWarning` in ADK 2.14.1; this is expected and explicitly permitted by the assignment.

### Multimodal Vision Delivery (Transient `before_model_callback`)
- Instead of exposing a `view_canvas` tool that Gemma 4 31B (used for the live runs below) might forget to call, a `before_model_callback` automatically attaches the clean, unmodified PNG Snapshot to every Critic evaluation and every Painter turn from Round 2 onward (see [ADR 0002](docs/adr/0002-automatic-vision-injection.md)). Round 1 Painter receives no image because the Canvas starts blank white—omitting it avoids sending an empty frame and saves tokens—whereas Round 2+ Painter and every Critic turn receive the rendered PNG.
- The Snapshot is attached transiently on each `LlmRequest` (stripping any prior image parts) rather than persisted in session history, guaranteeing at most one image per request across up to 30 Rounds while preserving full multi-round text memory.
- `before_model_callback` also transiently strips completed-turn tool call/result payloads (and ADK cross-agent tool transcripts) while keeping all Painter summaries, Critic Critiques, and the active turn's trailing tool sequence intact (see [ADR 0003](docs/adr/0003-transient-tool-trace-trimming.md)), preventing context bloat and 120-second idle timeouts on long 20–30 Round runs.
- Painter's `after_agent_callback` writes `round_NNN.png` once per Round before the Critic runs, grouping multiple tool calls into one clean Snapshot per Round.

### Drawing Toolkit (5 Multi-Pixel Primitives)
The Painter has five Pillow-backed tools bound to the in-memory 200×200 RGB `Canvas` (`(0..199)` integer coordinates, `#RRGGBB` hex or named colors):
1. `draw_rectangle` — backgrounds, fuselage panels, stripes
2. `draw_ellipse` — circular porthole, rounded nose/body, moon/planets, smoke puffs
3. `draw_polygon` — pointed nose cone, angled side fins, flame tongues
4. `draw_line` — motion streaks, panel seams, antenna/details
5. `flood_fill` — fast background or enclosed region fills

These 5 multi-pixel geometric and flood-fill primitives were chosen over single-pixel plotting (which would exhaust per-Round tool budgets on a 200×200 canvas) and freehand/bezier brushes (which require dense, error-prone coordinate paths), giving the model simple, reliable ways to compose the scene.

All tools normalize swapped bounding-box corners, clamp coordinates to `0..199`, and return descriptive error strings instead of raising exceptions on invalid colors or `< 3`-point polygons so the Painter can self-correct without aborting a run.

## Observations on Output Images

Observed from the 30-Round live run in [`output/20261211_125723/`](output/20261211_125723/) (30 Rounds, 182 tool calls, 0 tool errors, ~9m 41s total at a steady ~18–23s/Round, hitting the `max_iterations=30` safety limit without premature approval; see [`conversation_log.md`](output/20261211_125723/conversation_log.md) and [`round_001.png`](output/20261211_125723/round_001.png)–[`round_030.png`](output/20261211_125723/round_030.png)), compared against the earlier 5-Round run in [`output/20261211_122600/`](output/20261211_122600/) and the pre-trimming run in [`output/20261211_123252/`](output/20261211_123252/):

- **What went well:**
  - **Stable 30-Round execution after tool-trace trimming:** The run completed all 30 Rounds (182 tool calls, 0 errors, steady ~18–23s/Round) with zero timeouts, whereas the pre-trimming run ([`output/20261211_123252/`](output/20261211_123252/)) stalled and hit the 120-second idle timeout during Round 10.
  - **Clear visual refinement across Rounds:** The artwork progressed from a narrow white silhouette ([`round_001.png`](output/20261211_125723/round_001.png)) to a wider shaded fuselage with a pointed nose cone, rimmed and highlighted porthole, billowing multi-tone grey smoke, and a sharp jagged orange-and-yellow exhaust flame ([`round_025.png`](output/20261211_125723/round_025.png)–[`round_030.png`](output/20261211_125723/round_030.png)).
  - **Strict Critic discipline:** Unlike the 5-Round run ([`output/20261211_122600/`](output/20261211_122600/)) that approved prematurely despite visual defects, the Critic consistently withheld approval while rubric gaps (sparse stars, solid purple nebula circles, invisible fins) remained, cleanly exercising the 30-Round `LoopAgent` safety cap.
- **What went wrong:**
  - **Camouflaged fins on matching smoke:** The Painter drew light-grey (`#D3D3D3`) triangular fins directly over the `#D3D3D3` smoke plume, making them invisible to the Critic, and omitted the requested red rocket accent entirely.
  - **Opaque purple "nebula" discs & overdraw:** Without alpha blending, large dark-purple and indigo ellipses (`#1A0033`, `#2E0854`) rendered as solid overlapping discs rather than soft gas clouds, and later circles overwrote earlier stars and the shooting star in the upper right.
  - **Fuselage shading & ghost porthole:** A second vertical grey shading rectangle drawn around Round 15 covered half of the original porthole; redrawing the porthole slightly lower in Rounds 20–30 without repainting the fuselage white left the old blue circle peeking out above the new one.
  - **Sparse starfield under per-Round tool budgets:** Because the Painter makes 3–10 calls per Round and lacks a batch/scatter star tool, Critic requests for "60–100 stars" translated into only 2–4 pixels per Round, leaving the night sky mostly empty even at Round 30.
  - **Simple canvas limits painter:** Because the canvas has no layers, the only option for editing the picture is painting over it, this causes limitations combined with the restricted ammount of tool calls the painter is allowed to make. This often lead to overlapping on the picture, where previously correct details were painted over.
