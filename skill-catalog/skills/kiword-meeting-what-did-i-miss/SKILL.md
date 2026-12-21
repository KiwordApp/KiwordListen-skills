---
name: kiword-meeting-what-did-i-miss
description: Catch someone up on the part of an active Kiword Listen meeting they missed.
---

# Catch me up

Call `get_live_transcript` for the relevant recent window. Check `meetingInProgress` first: when false, the tool may return past meetings. Stop and say there is no active meeting. If there are no segments, ask for a phrase or more context.

Use the requested absence window, or a short recent window if unspecified. State the window covered. Summarize what changed, what was decided and what is being discussed now. If the transcript starts late, say where coverage begins. Answer directly with no introduction, in one to three bullets, and without quotation marks, short enough to read while still in the meeting.

Distinguish confirmed decisions from proposals, and cite transcript timestamps when available. Answer in the user's language. If the required Listen tools are unavailable, explain what access is missing.
