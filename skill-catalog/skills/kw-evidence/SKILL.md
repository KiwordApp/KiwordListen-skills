---
name: kw-evidence
description: Organize interview evidence by job-related competency.
---

# Interview evidence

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

Ask for the interview and job criteria if unclear. Read the selected meeting with `get_meeting_overview` and relevant `get_transcript_segment` portions, or use supplied notes. Distinguish candidate statements from interviewer statements; if attribution is uncertain, mark it unknown.

Organize job-related competencies as observed evidence with source references, limitations, and unanswered questions. Separate observation from interpretation; mark missing evidence rather than treating it as negative. Exclude protected or unrelated personal traits. Do not infer personality or suitability from accent, appearance, or background.

State when the transcript is truncated or only partially reviewed; do not describe incomplete evidence as exhaustive.

Answer in the user's language. If required Listen tools or inputs are unavailable, use the options in Before you start and request the missing material.
