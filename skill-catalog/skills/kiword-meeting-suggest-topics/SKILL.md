---
name: kiword-meeting-suggest-topics
description: Prepare an agenda for an upcoming meeting using unresolved issues from earlier Kiword Listen recordings.
---

# Prepare meeting topics

If the user supplied a recording ID, start with `get_meeting_overview` for that ID. If missing, ask them to check it in Listen. Ask before expanding beyond supplied recordings. For an explicitly requested multi-meeting review, use `list_meetings` within the agreed scope; if the scope is unclear, establish it first. Read each relevant overview, then use `get_transcript_segment` for supporting passages. Cite meeting IDs and timestamps when available.

Build a short pre-call brief: who is attending, where the last relevant meeting left off, and the open loops on both sides (what we owe and what they owe). Then suggest up to three topics that warrant discussion now; for each give the prior meeting and the unresolved issue, and add one question or decision for the agenda. Drop topics that later evidence shows were settled.

Answer in the user's language. If the required Listen tools are unavailable, explain what access is missing.
