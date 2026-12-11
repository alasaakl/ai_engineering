# Use LoopAgent for Painter–Critic Orchestration

In `google-adk==2.14.1`, `LoopAgent` emits a `DeprecationWarning` in favor of `Workflow`, yet we chose `LoopAgent(sub_agents=[painter, critic], max_iterations=30)` with a Critic tool setting `tool_context.actions.escalate = True` to stop early. The assignment explicitly pins ADK 2.14.1 and permits `LoopAgent`, which maps 1:1 to the two-step Round model and provides a built-in `max_iterations` guard with less boilerplate than `Workflow`.
