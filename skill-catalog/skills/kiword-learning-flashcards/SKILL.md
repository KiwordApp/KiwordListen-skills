---
name: kiword-learning-flashcards
description: Turn supplied learning materials into a sourced offline flashcard deck with review tracking and Anki export.
---

# Flashcards

Use the user's text, readable PDF or slides, accessible web pages, or supplied video captions/transcripts. Do not imply that a video itself was transcribed. Follow the requested output language. Ask for missing material when needed; do not invent evidence or answers. Identify unreadable sections and mark uncertain locations as unverified.

1. Confirm the request is for flashcards. Clarify only when the scope is ambiguous. Record the requested deck size and focus; otherwise cover the material reasonably and say what was chosen.
2. Read the material and create one persistent workspace containing the source index and the source material or permitted local excerpts. Give each source a stable ID, title, local path or URL, precise page/slide/section/timestamp where verifiable, and a short evidence excerpt. Use stable section IDs and link every card to an index entry and section. Preserve source index IDs and card IDs across regenerations.
3. Write `study-data.json` using `example/study-data.json` as the schema (`packId`, `title`, `sources`, `sections`, `cards`). Each card has an `id`, a `question`, an `answer`, a `source` and a `section`. Questions must be answerable from the sources alone, and answers must match the sources. Formulas use LaTeX; write inline math between single `$...$` and display math between `$$...$$`. Set a unique stable `packId`.
4. Run `python <skill-dir>/scripts/build.py study-data.json --output <workspace>`. This writes `flashcards.html`. The bundled renderer uses English interface labels; translate its visible interface strings in a workspace copy of the renderer before building when the output language differs, while preserving the data and behavior. The output embeds its content, KaTeX and the math fonts, needs no server, external scripts or network, and can be shared independently.
5. Open `flashcards.html` in a desktop browser and exercise it offline: flip, Remembered, Review again, the retry filter, Anki TSV export and progress export/restore. Check citations against the original. Browser storage is local to that browser and file origin; export progress JSON before moving or clearing browser data. Keep `study-data.json`, the source index and the source materials in the workspace so a later chat can continue.

Do not publish or transmit learning materials without the user's instruction.
