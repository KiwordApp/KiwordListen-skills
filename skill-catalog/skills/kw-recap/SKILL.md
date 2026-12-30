---
name: kw-recap
description: Summarize a Kiword Listen meeting, its decisions, and action items using its MCP tools.
---

# Meeting recap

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

Ask for the meeting if its identity is unclear. Use Kiword Listen's
`get_meeting_overview` and `get_transcript_segment` tools to inspect the
selected meeting. Summarize decisions, open questions, and action items in
the user's language. Distinguish missing information from confirmed facts and
do not invent owners or deadlines. Ask before writing changes back.
