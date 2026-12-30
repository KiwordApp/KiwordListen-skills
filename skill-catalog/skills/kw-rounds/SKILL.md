---
name: kw-rounds
description: Synthesize evidence across explicitly identified interview rounds.
---

# Interview rounds synthesis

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

Ask the user to identify the candidate and the relevant interview rounds and role criteria. Only combine materials explicitly confirmed to concern the same candidate; do not infer identity from names, proximity, or speaker labels. Read the selected meeting overviews and relevant transcript segments, or use supplied notes. If speaker attribution is unclear, label it unknown.

Summarize job-related evidence by criterion, identify source and round, disagreements, missing evidence, and suggested follow-ups. Distinguish observation from interpretation and do not invent a consensus or hiring decision. Exclude protected or unrelated personal traits. Produce a draft only; do not send or write it back.

State when the transcript is truncated or only partially reviewed; do not describe incomplete evidence as exhaustive.

Answer in the user's language. If required Listen tools or inputs are unavailable, use the options in Before you start and request the missing material.
