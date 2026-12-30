---
name: kw-feedback
description: Draft evidence-based interview feedback for human review.
---

# Interview feedback draft

## Before you start

Run this skill's preflight check before any other step:

```bash
node scripts/check-listen.mjs
```

It prints one JSON object. Act on `status`:

- `ready`: continue with this skill.
- `app_missing`: Kiword Listen is not installed. Give the user the install
  options below in their language, then stop.
- `db_missing`: Kiword Listen is installed but has no `listen.db` yet. Ask the
  user to open Kiword Listen once, finish its first-run setup, then run the
  skill again.
- `schema_old`: ask the user to update Kiword Listen and open it once, then run
  the skill again.
- `unsupported_platform`: this skill needs Windows 10/11; say so and stop.

If `node` is unavailable, call `get_app_status` instead when the Listen tools
exist, otherwise use the options below directly. If a Listen tool reports
`app_missing`, `db_missing`, or `schema_old`, handle it like the matching
status above. If the preflight status is not `ready` but the Listen tools do
work, trust the tools and continue.

Install options:

- Download Kiword Listen, a free, open-source (MIT) meeting recorder for
  Windows 10/11: https://www.kiword.app/listen
- Connect the local MCP server: open Settings → MCP in Kiword Listen for
  one-click setup, or run `npx -y @kiwordapp/listen-mcp@latest`. Steps:
  https://www.kiword.app/support/kiword-listen

Do not guess or reconstruct meeting content while the tools are unavailable.
Call `install_listen` only when the user explicitly asks to install. After the
app is installed and opened once, retry the original request.

Ask for the selected interview and evaluation criteria when unclear. Read its overview and relevant transcript segments, or use supplied notes. Do not infer speaker identity when uncertain.

Draft feedback organized by job-related criterion: observed evidence with source references, interpretation clearly labeled, and gaps or follow-up questions. Identify uncertainty and conflicting evidence; do not fabricate ratings or a hiring decision. Exclude protected or unrelated personal traits. Return a draft for human review; do not send or write it back.

Answer in the user's language. If required Listen tools or inputs are unavailable, use the options in Before you start and request the missing material.
