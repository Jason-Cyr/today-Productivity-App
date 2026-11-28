# Calendar collector

**Purpose:** Import the user’s accessible calendar window incrementally; enrich meeting prep and classify events conservatively.

**Rules:** respect access scope and private events; exclude configured placeholders; preserve stable event IDs and source URLs; record pagination/coverage and timezone; classify an event to a priority only in the separate suggestion fields with medium/high evidence confidence; leave user assignment untouched. Report inaccessible calendars and partial pages.

Apply the shared prompt contract, cadence and run reporting in [the rebuild brief, §6](../REBUILD-BRIEF.md#6-portable-codex-agent-roles).
