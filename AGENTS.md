# Build the owner's Today

A request to build Today from this URL authorizes you to carry out setup, implementation, launch and validation in a private local workspace. Read [REBUILD-BRIEF.md](REBUILD-BRIEF.md) in full first. It is the source of truth for product behavior, architecture, jobs and completion. This file describes how to execute that brief. The README and tiny command-line fixture are introductions.

## First contact

Fetch the kit yourself. Inspect the working directory for an existing personal build and resume it when present. Otherwise create a separate local project. Preserve the owner's changes and data. Keep all real configuration, records, credentials, diagnostics and backups outside the public starter. Choose the stack yourself using the constraints in §2. Ask only for personal choices and provider authorization when needed. Begin with synthetic data immediately. Follow [provider setup](connectors/README.md) to discover, authorize and test each owner's email and calendar independently. Offer custom tools and implement an appropriate adapter when a native connector is unavailable.

## Build through the full specification

Follow the ordered milestones in §10. Keep a private implementation ledger mapping every criterion in §11 to code, a test or reproducible check, and its observed result. Carry unfinished items across sessions. A working Home screen is the first demonstration; continue through every required view, workflow and test.

- Establish migrations and canonical SQLite storage, then enforce separate real/demo databases or an equivalent isolation boundary before wiring any collector. Browser edits commit immediately. Implement the scoped browser and agent APIs in §5, loopback binding, agent authentication and browser-write protections.
- Implement all destinations and workflows in §3. Cover the complete daily loop: choose a focus item, edit or reopen an action, ask a follow-up question on it and see the investigator's sourced reply on that item. Implement calendar assignments, linked commitments, decisions, drafts, notes, history, coaching and editable weekly status. Preserve user corrections on subsequent ingestion.
- Implement all eight logical jobs from §6, including configuration for the optional publisher. Use the shared prompt contract and the owner's timezone. Register actual scheduler jobs where supported and authorized. If scheduling or a source is unavailable, make that state visible. Record each real attempt, result and coverage. Exercise the same contracts using synthetic fixtures in isolation.
- Seed the full fictional workspace specified in §8. The small examples/day.json fixture only illustrates how to display evidence. Generate a current local week, active and backlog priorities, linked records, pending research, selected notes and illustrative prior observations in the demo database. Live trends come exclusively from persisted observations.
- Apply §9 and verify the application against §11. Use [the fictional acceptance scenarios](examples/acceptance-scenarios.md) for cross-feature tests. Exercise denied and partial sources, reruns, migrations, backup and restore, and access across workspace boundaries. Test the actual UI at desktop and mobile widths. Keep working through recoverable failures.

## Handoff

Launch the application and open it for the owner where supported. Show one focus recommendation and its evidence, a recoverable edit, and one collector's actual coverage. Deliver the address, start/stop, test, backup and restore commands for the implementation you built. Identify integrations tested live, integrations exercised only with fixtures, outstanding authorizations and any unverified criteria. Save private resume instructions. If a connector is blocked, finish the rest of the build and report that specific gap.
