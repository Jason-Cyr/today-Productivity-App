# Walk a fictional week through Today

Use these scenarios alongside every criterion in §11 of the rebuild brief. Turn them into integration tests against the application you build. All names and records below are fictional.

| Given | When | Expected behavior |
|---|---|---|
| Five active priorities and a sixth in backlog | Activate the sixth, then pause an active priority and retry | The first change is rejected atomically. The second succeeds. A backlog priority remains available for calendar assignment. |
| A meeting with a suggested priority | The owner assigns a different priority and the calendar collector refreshes | The assignment survives. Scheduled hours reflect the owner's assignment. |
| A recap says “Someone will send the garden plan” | The transcript monitor and investigator process it twice | One owner-verification action, zero confirmed promises. No invented name, attendance or deadline. |
| Rowan explicitly promises the owner a floor plan | The owner completes the linked follow-up | The action and commitment complete together. Both retain source evidence. |
| An action comment asks “Which layout did we agree on?” | The investigator finds two conflicting notes | A reply appears on that action with both source references and the unresolved question. |
| Twelve scoped spaces and a failure after scanning eight | The run ends and a retry later succeeds | The first run reports partial coverage and its window. The retry fills the gap without duplicate actions or changes to user edits. |
| A laptop sleeps through a scheduled scan | The owner opens Today the next morning | The missed window and last successful scan are visible. No synthetic success or fresh live trend is generated. |
| Two day notes, only one selected for status | The weekly job runs at the configured local closeout | The editable draft uses the selected note, cites evidence, and remains private. |
| A demo and a live workspace have the same external record ID | Read state, ingest, export, and switch workspaces | No read, write, trend or export crosses the boundary. Demo never calls external sources. |
| Gmail plus a different calendar provider | Change only the calendar to a custom authorized reader | Mail scope and cursor survive. Equal event IDs across accounts never collide. The old calendar's late batch is rejected. |
| A selected source returns a different signed-in account or no reader | Run its first scan | No records are imported and the source reports the specific access gap. A verified, fully scanned empty calendar reports zero. |
