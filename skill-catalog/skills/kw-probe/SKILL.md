---
name: kw-probe
description: Suggest grounded follow-up questions during an interview.
---

# Interview follow-up questions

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

Use `get_live_transcript` for the recent discussion and check `meetingInProgress`: if false, discard returned historical content and ask the user for the current answer. If unavailable or empty, ask the user for the recent answer.

Offer up to three concise, open-ended follow-up questions grounded in what was actually said and relevant to the role. Do not infer speaker identity when attribution is missing; avoid repeating answered questions and avoid questions about protected or unrelated personal traits.

Answer in the user's language. If required Listen tools or inputs are unavailable, use the options in Before you start and request the missing material.
