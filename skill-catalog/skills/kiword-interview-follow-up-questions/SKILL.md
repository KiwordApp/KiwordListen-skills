---
name: kiword-interview-follow-up-questions
description: Suggest grounded follow-up questions during an interview.
---

# Interview follow-up questions

Use `get_live_transcript` for the recent discussion and check `meetingInProgress`: if false, discard returned historical content and ask the user for the current answer. If unavailable or empty, ask the user for the recent answer.

Offer up to three concise, open-ended follow-up questions grounded in what was actually said and relevant to the role. Do not infer speaker identity when attribution is missing; avoid repeating answered questions and avoid questions about protected or unrelated personal traits.

Answer in the user's language. If required Listen tools or inputs are unavailable, explain the limitation and request the missing material.
