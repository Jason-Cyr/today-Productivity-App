# Connect the owner's email and calendar

Set up each source independently. The original installation uses Outlook. A new owner can choose Google for both roles, mix mail and calendar providers, connect a single role, or leave both empty. The public kit ships without account grants.

## What the implementing agent does

1. Discover the mail and calendar readers the owner's actual runtime exposes. Confirm which account each reader can see through a read-only profile or principal lookup. A connector in a chat session may differ from the one on the laptop that runs scheduled jobs.
2. Offer the available accounts and a custom provider option. Ask for a choice only when the request or the signed-in identity is ambiguous. Save the provider, role, account ID, selected folders or calendars, date window, and connection method in the **private** installation. Keep credentials with the signed-in client or OS credential store.
3. Prefer an authorized native connector. Otherwise use an installed API client or implement a read-only adapter for the owner's tool. For example, an IMAP reader can use a read-only mailbox selection and fetch metadata/excerpts without marking messages read. A CalDAV reader can query the selected calendar over a bounded interval. A privately supplied ICS feed can provide calendar events where supported. Verify authentication requirements, recurrence support, stable IDs and scope against the actual service. A private feed URL belongs in the user's local credential store.
4. Run a small live read, recording its account, window, pagination, exclusions and counts. A verified empty calendar is a successful scan of zero events. A missing connector, inaccessible calendar or rejected account gets an explicit waiting, partial or failed result. Test the scheduler's own read path separately.
5. Normalize only actionable mail evidence and relevant calendar events. Namespace external IDs by provider, account and role. Include the mailbox or calendar identifier when IDs are only unique within a container. Preserve owner edits. Reject late batches from previous connection settings and start fresh coverage when a source changes.

## Portable local adapter

The optional [Python runner](runner.py) works with an owner-installed executable. The implementing agent can copy it into the private app and call `collect(config, job, source, today, timezone)`. Choose one executable per role. Supply it as an argument list in a private configuration file. The runner never uses a shell or resolves an executable selected by a webpage.

```json
{
  "adapters": {
    "calendar": {
      "provider": "Team calendar",
      "command": ["/absolute/path/to/my-authorized-calendar-reader"]
    }
  }
}
```

The program receives one JSON object on stdin with `version`, `job`, `provider`, `account`, `scope`, `date`, `timezone` and `previous_run`. The previous run may contain a continuation cursor. Return JSON on stdout using the record shapes in the brief. This example represents a completely checked, empty calendar.

```json
{
  "account": "reader@example.org",
  "records": [],
  "outputs": [],
  "coverage": {
    "status": "success", "expected": 0, "accessible": 0, "scanned": 0,
    "complete": true, "window": "2026-06-07 through 2026-06-13",
    "cursor": "", "detail": "Checked the selected calendar and exhausted pagination."
  }
}
```

Derive the returned account from the authenticated provider. Compare it to the owner's selection before accepting a successful or partial batch. If identity cannot be verified, return waiting with an empty account and a reason. Credentials, attachments and full messages stay outside this exchange. The app validates the schema and commits the results and run history in one transaction.

## Tests to run for a new owner

Use fictional Gmail plus a different calendar provider. Change just the calendar to a custom reader. Verify the Gmail configuration survives, a late scan from the previous calendar is rejected, an empty read can succeed, and an account mismatch or missing executable leaves the workspace data intact. Verify that demo mode cannot launch either reader. Live credentials and test results belong only in the private build.
