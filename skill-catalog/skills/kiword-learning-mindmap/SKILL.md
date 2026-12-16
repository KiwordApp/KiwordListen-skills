---
name: kiword-learning-mindmap
description: Turn supplied learning materials into a sourced, collapsible offline mind map with Markdown and OPML export.
---

# Mind map

Use the user's text, readable PDF or slides, accessible web pages, or supplied video captions/transcripts. Do not imply that a video itself was transcribed. Follow the requested output language. Ask for missing material when needed; do not invent evidence or structure. Identify unreadable sections and mark uncertain locations as unverified.

1. Confirm the request is for a mind map. Clarify only when the scope is ambiguous. Record the requested depth and focus; otherwise summarize the material's own structure and say what was chosen.
2. Read the material and create one persistent workspace containing the source index and the source material or permitted local excerpts. Give each source a stable ID, title, local path or URL, precise page/slide/section/timestamp where verifiable, and a short evidence excerpt. Link every node that has a specific origin to an index entry. Preserve source index IDs across regenerations.
3. Write `study-data.json` using `example/study-data.json` as the schema (`packId`, `title`, `sources`, optional `sections`, `mindmap`). The `mindmap` is a nested tree of `title`, optional `source` and `children`, mirroring the material's own hierarchy rather than inventing new claims. Node titles are plain text, so write formulas as readable text such as `A = P(1 + r)^n`. Set a unique stable `packId`.
4. Run `python <skill-dir>/scripts/build.py study-data.json --output <workspace>`. This writes `mindmap.html`. The bundled renderer uses English interface labels; translate its visible interface strings in a workspace copy of the renderer before building when the output language differs, while preserving the data and behavior. The output embeds its content, needs no server, external scripts or network, and can be shared independently.
5. Open `mindmap.html` in a desktop browser and exercise it offline: expand and collapse branches, then export Markdown and OPML. Check that the hierarchy and citations match the original. Keep `study-data.json`, the source index and the source materials in the workspace so a later chat can continue.

Do not publish or transmit learning materials without the user's instruction.
