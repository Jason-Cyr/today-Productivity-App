# Build your own Today

When you have half an hour between meetings, what deserves your attention? Today brings your priorities, meeting prep and promises into one place. This is a build kit for making your own version with a coding agent. You choose the sources, the priorities and the interface.

## Give this to your coding agent

> Read README.md, AGENTS.md, TOOLS.md and the definitions in agents/. Run the offline example. Then help me build a private Today dashboard. Ask for my timezone, up to five active priorities, and which email and calendar providers I use. Show me my Home view using the example before requesting access to any account. Start with one read-only connector and show me what evidence supports each suggested action.

## Try a day in Today

Run `python3 demo.py` from the repository root with Python 3.8 or newer. It prints a fictional morning dashboard, including the original email behind each follow-up. No packages, API keys or network connection are required. Change a due date or a meeting's priority in `examples/day.json` and run it again. The example demonstrates the output format with structured inputs; your coding agent implements the extraction and live connectors.

## What to build

- **Home** shows the next action, why it matters, upcoming meeting prep and what you are waiting for.
- **Priorities** holds up to five active outcomes. You choose their order and can leave work unassigned.
- **Commitments** keeps “I owe” separate from “waiting on,” with an owner, evidence and an optional due date.
- **Week in review** compares meeting time to priorities and drafts a status update from completed work and your notes.

Start with the [build instructions](AGENTS.md), [tool access guide](TOOLS.md) and [agent roles](agents/README.md).

## Reuse

The code, agent definitions, documentation and fictional example are available under the [MIT License](LICENSE). Fork or download this kit to build your own Today. Keep personal inputs, connector credentials and live outputs in a private workspace.
