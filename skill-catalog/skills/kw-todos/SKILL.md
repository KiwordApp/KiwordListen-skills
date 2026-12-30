---
name: kw-todos
description: Collect action items and commitments from recent Kiword Listen meetings.
---

# Collect recent action items

## Before you start

This skill reads meetings through the Kiword Listen MCP server. If a Listen
tool reports `app_missing`, `db_missing`, or `schema_old`, call
`get_app_status`. If the Listen tools are missing entirely, or `get_app_status`
shows the app or database is missing, give the user these options in their
language:

- Download Kiword Listen, a free, open-source (MIT) meeting recorder for
  Windows 10/11: https://www.kiword.app/listen
- Connect the local MCP server: open Settings → MCP in Kiword Listen for
  one-click setup, or run `npx -y @kiwordapp/listen-mcp@latest`. Steps:
  https://www.kiword.app/support/kiword-listen

If the status is `schema_old`, ask the user to update Kiword Listen and open it
once. Do not guess or reconstruct meeting content while the tools are
unavailable. Call `install_listen` only when the user explicitly asks to
install. After the app is installed and opened once, retry the original request.

If the user supplied a recording ID, start with `get_meeting_overview` for that ID. If missing, ask them to check it in Listen. Ask before expanding beyond supplied recordings. For an explicitly requested multi-meeting review, use `list_meetings` within the agreed scope; if the scope is unclear, establish it first. Read each relevant overview, then use `get_transcript_segment` for supporting passages. Cite meeting IDs and timestamps when available.

Start with recorded action items. Check relevant transcript passages for owners, deadlines and later closure. Merge repeated commitments, cite their meeting IDs, and mark missing owners or dates as unspecified. Present the items grouped by meeting day, newest first, separating what I owe from what others owe; label inferred items as inferred, and keep confirmed open items distinct from those with unknown status. If asked for my tasks and identity is unclear, ask before assigning them.

Answer in the user's language. If the required Listen tools are unavailable, use the options in Before you start.
