---
name: kiword-meeting-suggest-questions
description: Suggest follow-up questions grounded in the current Kiword Listen discussion.
---

# Suggest questions

Call `get_live_transcript` for the relevant recent window. Check `meetingInProgress` first: when false, the tool may return past meetings. Stop and say there is no active meeting. If there are no segments, ask for a phrase or more context.

Find the latest unresolved assumption, trade-off or ownership gap. Offer up to three short questions the user can ask verbatim. Connect each to what was said and omit questions already answered.

Do not present assumptions as facts; cite the transcript timestamp when available. Answer in the user's language. If the required Listen tools are unavailable, explain what access is missing.
