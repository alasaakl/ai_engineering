# Painter–Critic Studio

An iterative visual creation system where a Painter agent draws on a shared digital canvas and a Critic agent visually reviews each round until the artwork is approved or the round limit is reached.

## Language

**Canvas**:
The 200×200 pixel drawing surface shared across rounds and mutated by drawing tools.
_Avoid_: board, image, frame

**Subject**:
The chosen visual theme and prompt ("a rocket in flight") that defines what the Painter draws and what the Critic evaluates against.
_Avoid_: topic, brief, theme

**Round**:
One complete two-step cycle consisting of a Painter turn followed by a Critic turn.
_Avoid_: turn, iteration, step

**Snapshot**:
The PNG image saved at the end of a Painter turn (`round_NNN.png`) capturing the exact Canvas state for that Round.
_Avoid_: checkpoint, render, export

**Painter**:
The agent that produces and iteratively refines the artwork on the Canvas by invoking drawing tools.
_Avoid_: artist, drawer, generator

**Critic**:
The agent that visually inspects the latest Snapshot and either returns a Critique for the next Round or ends the session.
_Avoid_: reviewer, judge, evaluator

**Critique**:
The Critic's structured three-part evaluation (*What works well*, *What needs improvement*, *Specific next steps*) that guides the Painter's next Round.
_Avoid_: feedback, review, comment
