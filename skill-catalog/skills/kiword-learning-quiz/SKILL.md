---
name: kiword-learning-quiz
description: Turn supplied learning materials into a sourced offline practice quiz with graded answers and review links.
---

# Practice quiz

Use the user's text, readable PDF or slides, accessible web pages, or supplied video captions/transcripts. Do not imply that a video itself was transcribed. Follow the requested output language. Ask for missing material when needed; do not invent evidence, answers or explanations. Identify unreadable sections and mark uncertain locations as unverified.

1. Confirm the request is for a quiz. Clarify only when the scope is ambiguous. Record the requested question types, count and duration; otherwise choose a reasonable mix and say what was chosen. Support single-choice and short-answer questions; describe any unsupported requested type and adapt the data before delivery.
2. Read the material and create one persistent workspace containing the source index and the source material or permitted local excerpts. Give each source a stable ID, title, local path or URL, precise page/slide/section/timestamp where verifiable, and a short evidence excerpt. Use stable section IDs and link every question to an index entry and section. Preserve source index IDs and question IDs across regenerations.
3. Write `study-data.json` using `example/study-data.json` as the schema (`packId`, `title`, `sources`, `sections`, `questions`, optional `durationMinutes`). Each question is `choice` (with `options` and a zero-based `answer`) or `short` (with a reference `answer` and optional `points`), plus an `explanation`, `source` and `section`. Correct answers, explanations and section IDs must match the sources, and no answer hints may appear before submission. Formulas use LaTeX; write inline math between single `$...$` and display math between `$$...$$`. Set a unique stable `packId`.
4. Run `python <skill-dir>/scripts/build.py study-data.json --output <workspace>`. This writes `quiz.html`. The bundled renderer uses English interface labels; translate its visible interface strings in a workspace copy of the renderer before building when the output language differs, while preserving the data and behavior. The output embeds its content, KaTeX and the math fonts, needs no server, external scripts or network, and can be shared independently.
5. Open `quiz.html` in a desktop browser and exercise it offline: start, answer, submit, grading, review of incorrect objective questions, and progress export/restore. Check citations against the original and confirm every explanation matches its source. Browser storage is local to that browser and file origin; export progress JSON before moving or clearing browser data. Keep `study-data.json`, the source index and the source materials in the workspace so a later chat can continue.

Do not publish or transmit learning materials without the user's instruction.
