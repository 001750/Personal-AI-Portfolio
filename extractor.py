"""Meeting-notes -> action-items extractor (JSON output).

Usage:
    python extractor.py samples/input_01.txt            # uses prompt v2
    python extractor.py samples/input_01.txt --version v1
    python extractor.py --text "Ravi will send the report by Friday."
"""
import argparse
import json
import re
import sys

from llm import call_llm
from prompts import PROMPTS, user_message

ALLOWED_PRIORITY = {"high", "medium", "low"}


def parse_json(raw: str) -> dict:
    """Parse model output; tolerate ```json fences. Raises ValueError if invalid."""
    text = raw.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.S).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # last resort: grab the outermost {...}
        m = re.search(r"\{.*\}", text, flags=re.S)
        if not m:
            raise ValueError("No JSON object found in model output")
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {e}") from e


def validate(data: dict, notes: str) -> list[str]:
    """Responsible-AI checks. Returns a list of problems (empty = clean)."""
    problems = []
    if not isinstance(data.get("action_items"), list):
        return ["'action_items' missing or not a list"]
    notes_l = notes.lower()
    for i, item in enumerate(data["action_items"], 1):
        for key in ("task", "owner", "deadline", "priority"):
            if key not in item:
                problems.append(f"item {i}: missing '{key}'")
        owner = item.get("owner")
        if owner and owner.lower() not in notes_l:          # hallucinated person?
            problems.append(f"item {i}: owner '{owner}' not found in notes (possible hallucination)")
        if item.get("priority") not in ALLOWED_PRIORITY:
            problems.append(f"item {i}: bad priority '{item.get('priority')}'")
    return problems


def extract(notes: str, version: str = "v2") -> dict:
    raw = call_llm(PROMPTS[version], user_message(notes))
    data = parse_json(raw)
    data["_validation_problems"] = validate(data, notes)
    return data


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", help="path to a meeting-notes .txt file")
    ap.add_argument("--text", help="meeting notes passed directly")
    ap.add_argument("--version", default="v2", choices=PROMPTS.keys())
    args = ap.parse_args()

    if args.text:
        notes = args.text
    elif args.file:
        notes = open(args.file, encoding="utf-8").read()
    else:
        ap.error("give a file or --text")

    try:
        result = extract(notes, args.version)
    except Exception as e:  # network/JSON failures are reported, not hidden
        print(f"FAILED: {e}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["_validation_problems"]:
        print("\n⚠ Review needed:", *result["_validation_problems"], sep="\n - ", file=sys.stderr)


if __name__ == "__main__":
    main()
