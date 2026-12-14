# Operator manual

## 1. Install
Python 3.11+, then `pip install -r requirements.txt` (jinja2 only). See README for the quick start.

## 2. Create a scenario
Copy a file from `data/scenarios/` and edit. Required fields: `scenario_id`, `name`, `synthetic` (must be
`true`), `organisation_type`, `jurisdiction`, `roles` (3 roles recommended: frontline, lead, senior).
Scenarios containing email addresses, phone numbers or ID-like numbers are rejected. Never use real people
or organisations' confidential details.

## 3. Run
`python -m cli.main run --scenario data/scenarios/s2_workplace.json --run-id workplace-1`

Exit code 0 = all tasks approved; 1 = at least one task failed (read the printed table and
`outputs/<run-id>/execution_report.md`).

## 4. Read the outputs (`outputs/<run-id>/`)
| File | Meaning |
|---|---|
| `SOP.md` | The assembled draft SOP |
| `chapters/*.md` | One file per chapter |
| `requirements_traceability.md` | Acceptance criteria -> modules -> tests, with honest status |
| `release_report.md` | Release checks (PASS / WARN / SKIPPED / FAIL) |
| `agent_reference.md` | Generated agent summary |
| `test_report.md` | Present when the QA agent ran the suite |
| `execution_report.json/.md`, `execution.log` | Progress, retries, tokens, cost, structured logs |

## 5. Human review is mandatory
Before any use: a qualified reviewer must (a) approve procedures, (b) define the `[PLACEHOLDER: ...]` items
(timeframes, risk criteria, retention), (c) have counsel confirm legal items, and (d) verify every source
flagged `unverified` (exact provision/page and deep URL).

## 6. Interrupted or failed runs
`python -m cli.main resume --run-id <id>`. Failures are listed under "ESCALATED TO HUMAN REVIEW".

## 7. Transcripts
`python -m cli.main export-transcripts --run-id <id>` -> `ai_interaction_log/<id>.md` and `.jsonl`.

## 8. Limitations
Mock mode produces fixed template content (it demonstrates the pipeline, not LLM quality). The source
registry is a starting list and not verified. The pipeline is not an emergency service.
