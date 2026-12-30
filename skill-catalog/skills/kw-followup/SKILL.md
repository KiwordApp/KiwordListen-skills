---
name: kw-followup
description: Draft a candidate interview thank-you or status follow-up message.
---

# Interview follow-up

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

Draft a concise candidate follow-up after an interview. Ask which interview to use if unclear. Use supplied notes or Kiword Listen's `get_meeting_overview` and `get_transcript_segment` for the selected meeting. Ask whether the user wants a thank-you or a status inquiry if this is unclear. Use the conversation only for relevant specifics; distinguish missing information from fact and use placeholders for unknown names, dates, or details. If the transcript or notes are missing, ask for key details or produce a clearly generic draft.

Provide a subject line and a short, professional message in the user's language. Avoid inventing commitments, interviewer sentiment, or an application outcome. Produce a draft only; never send a message or modify meeting records.
