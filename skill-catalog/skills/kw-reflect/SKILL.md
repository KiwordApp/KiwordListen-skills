---
name: kw-reflect
description: Review an interview from the candidate perspective and identify practical improvements.
---

# Interview reflection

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

Help the candidate review their interview. Ask which interview to use if unclear. Use the supplied notes or Kiword Listen's `get_meeting_overview` and `get_transcript_segment` for the selected meeting. If notes or transcript are missing or incomplete, say so and ask for the missing material; do not invent what happened. If the candidate's speaker identity is unclear, ask before attributing answers.

Summarize the questions and the candidate's responses, then identify strengths and concrete opportunities for improvement grounded in the available evidence. Suggest concise practice actions and unresolved questions. Distinguish observations from interpretation; do not predict the hiring outcome or invent interviewer reactions. Respond in the user's language. Produce a review only; do not alter meeting data.
