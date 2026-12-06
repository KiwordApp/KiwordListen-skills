---
name: kiword-meeting-key-decisions
description: Trace confirmed decisions and changes of direction across Kiword Listen meetings.
---

# Trace key decisions

If the user supplied a recording ID, start with `get_meeting_overview` for that ID. If missing, ask them to check it in Listen. Ask before expanding beyond supplied recordings. For an explicitly requested multi-meeting review, use `list_meetings` within the agreed scope; if the scope is unclear, establish it first. Read each relevant overview, then use `get_transcript_segment` for supporting passages. Cite meeting IDs and timestamps when available.

Separate approved choices from proposals. For each confirmed decision give the choice, meeting ID, and stated rationale if available. When a later meeting supersedes an earlier choice, show both in date order. Flag contradictions without inventing consensus.

Answer in the user's language. If the required Listen tools are unavailable, explain what access is missing.
