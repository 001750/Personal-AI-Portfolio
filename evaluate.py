"""Run every test case against a prompt version and write a results table.

    python evaluate.py --version v1
    python evaluate.py --version v2

A case PASSES only if ALL of these hold:
  1. the output is valid JSON with the required fields
  2. the list of owners matches test_cases.json (order ignored; null = unassigned)
  3. no validation problems (e.g. no owner that is absent from the notes)
Failures are listed with the reason - copy the interesting ones into test_results.md.
"""
import argparse
import json
import time
from collections import Counter

from extractor import extract


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default="v2", choices=["v1", "v2"])
    args = ap.parse_args()

    cases = json.load(open("test_cases.json", encoding="utf-8"))
    rows, passed = [], 0
    for c in cases:
        notes = open(c["file"], encoding="utf-8").read()
        reason = ""
        try:
            out = extract(notes, args.version)
            got = Counter(i.get("owner") for i in out["action_items"])
            want = Counter(c["expected_owners"])
            if out["_validation_problems"]:
                reason = "; ".join(out["_validation_problems"])
            elif got != want:
                reason = f"owners expected {dict(want)} but got {dict(got)}"
        except Exception as e:
            reason = f"error: {e}"
        ok = reason == ""
        passed += ok
        rows.append((c["id"], c["note"], "PASS" if ok else "FAIL", reason))
        time.sleep(1)  # be gentle with free-tier rate limits

    lines = [f"### Results for prompt {args.version}: {passed}/{len(cases)} passed\n",
             "| Case | What it tests | Result | Failure reason |", "|---|---|---|---|"]
    lines += [f"| {i} | {n} | {r} | {w or '-'} |" for i, n, r, w in rows]
    report = "\n".join(lines)
    print(report)
    open(f"results_{args.version}.md", "w", encoding="utf-8").write(report + "\n")


if __name__ == "__main__":
    main()
