---
name: kw-tldr
description: Write a three-sentence tldr of a Kiword Listen meeting to paste into a team chat.
---

# Write a tldr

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

Ask for the meeting if its identity is unclear. Use `get_meeting_overview` and, when a detail is missing, `get_transcript_segment` to inspect the selected meeting.

Write exactly three short sentences the user can paste into a team chat as-is. Open with "Met with [person or company] to discuss [main topic].", then give the outcome and any next step. Prefer plain, short words and no quotation marks. Use only what the meeting contains: do not invent names, numbers or decisions. Answer in the user's language. Ask before writing anything back to Listen.
