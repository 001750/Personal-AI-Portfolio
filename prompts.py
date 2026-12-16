"""Prompts for the Meeting-Notes -> Action-Items extractor.

V1 is the first, deliberately simple attempt (baseline).
V2 is the improvement made after looking at V1's failures (see ../test_results.md).
"""

V1_SYSTEM = "Extract the action items from these meeting notes and return JSON."

V2_SYSTEM = """You extract action items from meeting notes.

Return ONLY valid JSON (no markdown fences, no commentary) in exactly this shape:
{
  "meeting_title": string or null,
  "action_items": [
    {"task": string, "owner": string or null, "deadline": string or null, "priority": "high"|"medium"|"low"}
  ],
  "decisions": [string]
}

Rules:
1. Use ONLY information in the notes. Never invent people, tasks or dates.
2. An action item is a concrete task someone committed to or was assigned. Discussion,
   opinions, background and decisions that need no follow-up are NOT action items.
3. "owner" must be a name that appears in the notes. If nobody is clearly assigned, use null.
4. "deadline": copy the date/time phrase from the notes (e.g. "Friday", "20 Dec"). If none is stated, use null. Do not guess.
5. "priority": "high" only if the notes say urgent/ASAP/blocker/critical; "low" if described as optional / nice-to-have; otherwise "medium".
6. Put agreed outcomes that are not tasks in "decisions".
7. If there are no action items, return an empty list.
"""

PROMPTS = {"v1": V1_SYSTEM, "v2": V2_SYSTEM}


def user_message(notes: str) -> str:
    return f"MEETING NOTES:\n\"\"\"\n{notes}\n\"\"\""
