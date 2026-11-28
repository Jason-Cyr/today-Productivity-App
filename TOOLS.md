# What access does Today need?

| Capability | Example providers | Narrowest useful access | What works without it |
|---|---|---|---|
| Email | Gmail, Outlook | Search/read selected threads, sender, dates, relevant message text and a link. Start with one label or folder. | Paste a message or enter a commitment manually. |
| Calendar | Google Calendar, Outlook | List selected calendars' events for the requested time range, with start/end, title, attendees and description as needed for prep. | Enter upcoming meetings manually. Free/busy alone supports time totals but cannot identify meeting purpose. |
| Chat (optional) | Slack, Teams, Webex | Read selected conversations or user-selected message links. | Email and manual follow-ups still work. |
| Meeting notes (optional) | A chosen notes folder, Drive, OneDrive | Read selected files or existing transcripts linked to meetings. | Produce prep from event details and related threads. |
| Private state | Local SQLite or a private workspace | Read/write priorities, review decisions, source pointers and timestamps. | The offline demo prints a read-only example. |

Use delegated user access for the account and folders the owner selects. List the actual connector operations or OAuth scopes before connecting. If a connector only offers broader permissions, explain that and offer an import instead. Sending email, changing meetings, recording calls and posting to channels are outside the starter workflow. Use a private backend for live credentials. Show the source and time coverage for each result.
