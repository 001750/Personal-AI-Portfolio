# AI Mini-Project: Meeting Notes → Action Items (JSON)

## 1. Problem 
This project solves the problem of missed or forgotten meeting tasks by automatically extracting action items, assigned owners, deadlines, and priorities from unstructured meeting notes into structured JSON format.

## 2. Solution: how it works
1. 1. The user provides meeting notes as plain text.
2. The extractor.py file sends the notes to the AI model using prompts from prompts.py.
3. The AI extracts the meeting title, action items, assigned owners, deadlines, priorities, and decisions.
4. The parse_json() function converts the AI response into valid JSON format.
5. The validate() function checks the required fields, priority values, and owner names.
6. The program displays the final JSON output.
7. If any information is missing or incorrect, a "Review needed" warning is displayed.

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
sample input
Project Meeting

Ravi will prepare the project report by Friday.
Priya will complete the presentation by Monday.
The team decided to conduct the next review meeting next Wednesday.

 sample output 
{
  "meeting_title": "Project Meeting",
  "action_items": [
    {
      "task": "Prepare the project report",
      "owner": "Ravi",
      "deadline": "Friday",
      "priority": "medium"
    },
    {
      "task": "Complete the presentation",
      "owner": "Priya",
      "deadline": "Monday",
      "priority": "medium"
    }
  ],
  "decisions": [
    "The next review meeting will be conducted next Wednesday."
  ]
}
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
I developed this project to automatically convert unstructured meeting notes into structured JSON format. I worked on designing AI prompts, extracting action items, identifying task owners and deadlines, and validating the generated output. I also improved the prompts to reduce incorrect information and maintain consistent results. Through this project, I gained practical knowledge of Python programming, AI language models, prompt engineering, JSON handling, and responsible AI usage.
