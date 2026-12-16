# AI Mini-Project: Meeting Notes → Action Items (JSON)

## 1. Problem (one line)
After meetings, people lose time and miss tasks because action items are buried in free-text notes; this tool extracts them as structured JSON (task, owner, deadline, priority).

## 2. Solution: how it works
1. Input: meeting notes as plain text (`samples/input_XX.txt` or `--text`).
2. `extractor.py` sends the notes to an LLM with a system prompt from `prompts.py` (temperature 0 for repeatability).
3. The model must return JSON only: `meeting_title`, `action_items[]`, `decisions[]`.
4. `parse_json()` strips code fences and parses the output; invalid JSON counts as a failure.
5. `validate()` runs safety checks: required fields present, priority is allowed, and the owner's name really appears in the notes (hallucination check).
6. Output is printed as JSON, with a "Review needed" warning if any check fails.

Prompts: see `prompts.py` (V1 = baseline, V2 = improved).

## 3. Run it
```bash
cd 4-ai-mini-project
pip install -r requirements.txt

# pick ONE provider
export GEMINI_API_KEY="..."            # free key from https://aistudio.google.com/apikey
#   or: export LLM_PROVIDER=anthropic ANTHROPIC_API_KEY="..."

python extractor.py samples/input_01.txt
python extractor.py --text "Ravi will send the report by Friday."
```
Windows PowerShell: use `$env:GEMINI_API_KEY="..."` instead of `export`.

## 4. Sample input → output
See `samples/input_01.txt` and `sample_output_01.json` (**replace with your real output after running**).

## 5. Testing
- 8 test cases in `test_cases.json` (clear tasks, no tasks, unassigned task, informal text, urgent task, long notes, decision vs task).
- Run `python evaluate.py --version v1` then `--version v2`.
- Record numbers and failure analysis in `test_results.md`.

## 6. Improvement
Change made: V1 (one-line prompt) → V2 (strict schema + rules: no invention, null owner if unassigned, decisions separate from tasks, priority rules). Before/after numbers go in `test_results.md`. If V2 is not better, report that honestly.

## 7. Responsible AI
| Risk | Check applied |
|---|---|
| Hallucinated owner / task / date | Prompt rule "use only the notes"; `validate()` flags owners not present in the notes; deadlines copied, never guessed |
| Wrong priority | Priority rule tied to explicit words in notes |
| Privacy (names, business info sent to a third-party API) | Use only sample/fake notes; do not paste confidential meetings into a public API |
| Silent errors | Output is a draft for a human to review; failures are reported, not hidden |
| Missed tasks | Tested with an "informal wording" case; human skim still recommended |

## 8. My individual contribution
*(Write 3-4 lines in your own words: what you designed, what you changed after testing, what you learned.)*
