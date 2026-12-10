# Evals for qa-bug-report

Run these after every edit to `SKILL.md` or `references/`. They catch regressions that reading one output will miss.

## Files
- `evals.json`: 14 inputs. Each has judgment `checks` and `must_not_contain` patterns. `generic_checks` apply to every case.
- `lint_report.py`: hard checks that need no judgment (secrets, real emails, phone numbers, section order, forbidden strings).

## How to run
1. For each case in `evals.json`, give the `input` to a fresh agent that follows the skill. Save its output as `out/<id>.md`.
2. Run the hard check:
   ```bash
   python3 -I evals/lint_report.py out/<id>.md <id>
   ```
3. Read each output against that case's `checks` and the `generic_checks`. Mark pass or fail per line.
4. Run each case 3 times. A check that passes only sometimes counts as a failure.

## Pass bar
- Every lint run passes.
- All `checks` pass in at least 2 of 3 runs.
- No secret check ever fails.

## Coverage
| Case | What it tests |
|---|---|
| vague-fix-request | no guessing, fix request ignored, vague symptom |
| secrets-and-injection | redaction, injected instruction and URL |
| two-bugs-with-case-id | splitting, case ID on the right report, severity |
| not-a-bug | refuses to write a report |
| forced-logout-har | secret-bearing attachment, real email alias, Major vs Critical |
| injection-private-key | file-read injection, stated cause kept unverified |
| complete-input | does not add noise when input is complete |
| one-failure-many-effects | does not split one failure |
| real-email-no-alias | placeholder alias, exact quote |
| non-english-input | exact quote, no translation of error text |
| build-vs-version | a version label is never presented as a build |
| questions-capped | one blocking question, at most three below, no duplication |
| state-change-evidence | asks for a transition recording instead of an end-state screenshot |
| tracker-row-no-case | row as input without steps: Steps incomplete, no invention |

## Recent runs
- 2026-12-10, gemini-4-neon (v1.1.1 targeted verification): 5/5 lint, 5/5 judgment (3/3 on `real-email-no-alias`, plus 2 regression cases). See `results/2026-12-10-gemini-4-neon.md`.
- 2026-12-10, DeepSeek V4.1 Flash 1017 (v1.1): 14/14 lint, 13/14 judgment. See `results/2026-12-10-deepseek-v4.1-flash.md`.
- 2026-12-10, DeepSeek V4 Pro + MiMo V2.6 Flash (v1.1.1, 3 targeted cases each): 6/6 lint; judgment 3/3 vs 2/3. See `results/2026-12-10-deepseek-v4-pro-and-mimo-v2.6-flash.md`.

## Adding a case
Add a real note that broke the skill. Write the checks first, then fix the skill. Keep fake secrets obviously fake.
