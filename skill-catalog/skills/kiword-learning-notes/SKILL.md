---
name: kiword-learning-notes
description: Turn supplied learning materials into polished, sourced offline notes with highlights, tables, formulas, and figures.
---

# Polished notes

Use the user's text, readable PDF or slides, accessible web pages, or supplied video captions/transcripts. Do not imply that a video itself was transcribed. Follow the requested output language. Ask for missing material when needed; do not invent evidence, page numbers, or timestamps. Identify unreadable sections and mark uncertain locations as unverified.

1. Confirm the request is for notes. Clarify only when the scope is ambiguous. Notes are one artifact of the shared study schema; this skill builds notes only.
2. Read the material and create one persistent workspace containing the source index and the source material or permitted local excerpts. Give each source a stable ID, title, local path or URL, precise page/slide/section/timestamp where verifiable, and a short evidence excerpt. Use stable section IDs and link each claim to an index entry and section. Preserve source index IDs across later outputs. Cite original locations rather than generated notes. Do not copy more source text than necessary.
3. Write `study-data.json` using `example/study-data.json` as the schema. For each section provide a one-line `summary`, an `explanation`, key `highlights`, and any supported `formulas`, `table`, `example`, or `figures`. Link every section to its `source`.
   - Formulas use LaTeX. Put standalone equations in `formulas` (`tex`, optional `caption`) and inline math in text between single `$...$` or display `$$...$$`.
   - Tables use structured `columns` and `rows` so they render as real tables rather than plain text.
   - Figures: generate an illustration for a supported point, save it in the workspace (for example `figures/`), and reference it by relative `src`. When no image tool is available or generation fails, set the figure `kind` to `placeholder` and give a clear `alt`. Never present a generated illustration as a source photo, and keep captions faithful to the evidence.
4. Run `python <skill-dir>/scripts/build.py study-data.json --output <workspace> --mode notes`. The bundled renderer uses English interface labels; translate its visible interface strings in a workspace copy of the renderer before building when the output language differs, while preserving the data and behavior. The output `notes.html` embeds its content, KaTeX and the math fonts, needs no server, external scripts or network, and can be shared independently.
5. Open `notes.html` in a desktop browser and check it offline: navigation, highlights, tables, formulas, figures and source citations. Confirm every formula renders and each claim points to the right source. Print to PDF when the user wants a handout. Keep `study-data.json`, the source index and the source materials in the workspace so a later chat can continue.

Do not publish or transmit learning materials without the user's instruction.
