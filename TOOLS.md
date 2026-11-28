# Source access for a faithful Today build

The original system uses a local Codex runtime, Outlook, Webex and optional OneDrive. Each new installation chooses its own email and calendar independently. See [provider setup and the executable adapter contract](connectors/README.md). Discover the capabilities available on the owner's installation. Implement the adapter contracts even where account authorization remains pending. [The rebuild brief](REBUILD-BRIEF.md) defines the authoritative API, permissions, coverage and scheduling behavior in §§5–9.

| Job or component | Access the implementing agent should arrange |
|---|---|
| Calendar collector | Read the selected provider’s calendars in a bounded date window, with stable event IDs, links, timezone, pagination and visibility. Preserve assignments separately from suggested priorities. |
| Email monitor | Read the selected provider’s folders or labels, including Inbox and Sent when authorized. Retrieve enough context to identify who asked or promised what. Keep concise evidence and a link. |
| Spaces monitor | Enumerate and read configured, accessible Webex direct and group spaces and their messages. Report expected, accessible and scanned scope, cursor and errors. |
| Recording/transcript monitor | Inspect metadata for ended meetings and authorized recording, recap or transcript availability. Record gaps. An explicitly authorized browser fallback may read permitted content. Retain concise evidence by default. |
| Follow-through investigator, insights coach and weekly status preparer | Read scoped Today state and relevant authorized evidence. Write bounded research replies, insights and editable drafts through the authenticated local agent API. |
| Optional second-brain publisher | Write curated dated Markdown only to the owner-selected OneDrive or second-brain folder. SQLite remains canonical. |
| Codex runtime and local app | Local files, database migrations, loopback HTTP, secure credential storage and a timezone-aware scheduler. The demo uses synthetic records without external connections. |

Discover available providers at first setup and allow either source to be changed independently later. Document which reference capabilities each adapter satisfies, which it lacks, and the scope the owner approved. Use read-only external source access except for the optional scoped export. Account sign-in and consent belong to the owner. Display partial or unavailable coverage explicitly.
