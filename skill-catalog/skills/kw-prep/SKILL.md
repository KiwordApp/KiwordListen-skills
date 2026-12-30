---
name: kw-prep
description: Prepare an interviewer with role-relevant questions and evidence to seek.
---

# Interview preparation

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

Ask for the role requirements, interview stage, and candidate materials if they are not supplied. Use only user-selected prior interview records; use `get_meeting_overview` and `get_transcript_segment` when appropriate. Do not assume access to calendars, resumes, or job descriptions.

Produce a concise interview plan: priorities grounded in the role, open-ended questions, possible follow-ups, and evidence to look for. Mark unknowns and do not invent candidate history. Avoid questions about protected or unrelated personal traits.

Answer in the user's language. If required Listen tools or inputs are unavailable, use the options in Before you start and request the missing material.
