---
name: kiword-meeting-what-does-that-mean
description: Explain an unfamiliar term or statement in the current Kiword Listen meeting.
---

# Explain a term

Call `get_live_transcript` for the relevant recent window. Check `meetingInProgress` first: when false, the tool may return past meetings. Stop and say there is no active meeting. If there are no segments, ask for a phrase or more context.

Locate the phrase in the surrounding exchange. Explain its likely meaning in one or two sentences and tie it to the issue being discussed. If several phrases or expansions fit, quote short candidates and ask which the user meant.

Distinguish interpretation from what was said, and cite the transcript timestamp when available. Answer in the user's language. If the required Listen tools are unavailable, explain what access is missing.
