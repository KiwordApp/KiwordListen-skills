---
name: kw-say
description: Draft a useful spoken contribution to the current Kiword Listen discussion.
---

# Help me contribute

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

Call `get_live_transcript` for the relevant recent window. Check `meetingInProgress` first: when false, the tool may return past meetings. Stop and say there is no active meeting. If there are no segments, ask for a phrase or more context.

Identify the immediate decision or disagreement. Draft one natural sentence that connects two points already raised, followed by a concrete next question. Favor short, plain words, and when it fits, draw on one of these angles: offer a countervailing point, invite a reframe of the subject, question an underlying assumption, ask someone to expand on a view they shared, or build on a point someone else made. Phrase an inference as a suggestion. Do not claim the user did work or holds expertise they never mentioned.

Cite the transcript timestamp supporting the contribution when available. Answer in the user's language. If the required Listen tools are unavailable, use the options in Before you start.
