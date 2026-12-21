---
name: kiword-meeting-recent-todos
description: Collect action items and commitments from recent Kiword Listen meetings.
---

# Collect recent action items

If the user supplied a recording ID, start with `get_meeting_overview` for that ID. If missing, ask them to check it in Listen. Ask before expanding beyond supplied recordings. For an explicitly requested multi-meeting review, use `list_meetings` within the agreed scope; if the scope is unclear, establish it first. Read each relevant overview, then use `get_transcript_segment` for supporting passages. Cite meeting IDs and timestamps when available.

Start with recorded action items. Check relevant transcript passages for owners, deadlines and later closure. Merge repeated commitments, cite their meeting IDs, and mark missing owners or dates as unspecified. Present the items grouped by meeting day, newest first, separating what I owe from what others owe; label inferred items as inferred, and keep confirmed open items distinct from those with unknown status. If asked for my tasks and identity is unclear, ask before assigning them.

Answer in the user's language. If the required Listen tools are unavailable, explain what access is missing.
