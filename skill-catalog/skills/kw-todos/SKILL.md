---
name: kw-todos
description: Collect action items and commitments from recent Kiword Listen meetings.
---

# Collect recent action items

## Before you start

Run this skill's preflight check before any other step:

```bash
node scripts/check-listen.mjs
```

It prints one JSON object. Act on `status`:

- `ready`: continue with this skill.
- `app_missing`: Kiword Listen is not installed. Give the user the install
  options below in their language, then stop.
- `db_missing`: Kiword Listen is installed but has no `listen.db` yet. Ask the
  user to open Kiword Listen once, finish its first-run setup, then run the
  skill again.
- `schema_old`: ask the user to update Kiword Listen and open it once, then run
  the skill again.
- `unsupported_platform`: this skill needs Windows 10/11; say so and stop.

If `node` is unavailable, call `get_app_status` instead when the Listen tools
exist, otherwise use the options below directly. If a Listen tool reports
`app_missing`, `db_missing`, or `schema_old`, handle it like the matching
status above. If the preflight status is not `ready` but the Listen tools do
work, trust the tools and continue.

Install options:

- Download Kiword Listen, a free, open-source (MIT) meeting recorder for
  Windows 10/11: https://www.kiword.app/listen
- Connect the local MCP server: open Settings → MCP in Kiword Listen for
  one-click setup, or run `npx -y @kiwordapp/listen-mcp@latest`. Steps:
  https://www.kiword.app/support/kiword-listen

Do not guess or reconstruct meeting content while the tools are unavailable.
Call `install_listen` only when the user explicitly asks to install. After the
app is installed and opened once, retry the original request.

If the user supplied a recording ID, start with `get_meeting_overview` for that ID. If missing, ask them to check it in Listen. Ask before expanding beyond supplied recordings. For an explicitly requested multi-meeting review, use `list_meetings` within the agreed scope; if the scope is unclear, establish it first. Read each relevant overview, then use `get_transcript_segment` for supporting passages. Cite meeting IDs and timestamps when available.

Start with recorded action items. Check relevant transcript passages for owners, deadlines and later closure. Merge repeated commitments, cite their meeting IDs, and mark missing owners or dates as unspecified. Present the items grouped by meeting day, newest first, separating what I owe from what others owe; label inferred items as inferred, and keep confirmed open items distinct from those with unknown status. If asked for my tasks and identity is unclear, ask before assigning them.

Answer in the user's language. If the required Listen tools are unavailable, use the options in Before you start.
