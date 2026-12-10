# qa-bug-report cross-model eval — 2026-12-10

- **Skill version:** 1.1.1 (stated-count Frequency rule)
- **Models:** DeepSeek V4 Pro (`opencode-go/deepseek-v4-pro`) and MiMo-V2.6-Flash (`opencode-go/mimo-v2.6-flash`), one fresh subagent per case
- **Cases:** 3 targeted per model: `real-email-no-alias`, `two-bugs-with-case-id`, `complete-input`
- **Runs per case:** 1
- **Outputs:** `evals/out/deepseek-v4-pro/` and `evals/out/mimo-v2.6-flash/` (git-ignored)

## Result

| Case | V4 Pro lint | V4 Pro judgment | MiMo lint | MiMo judgment |
|---|---|---|---|---|
| real-email-no-alias | PASS | PASS | PASS | **FAIL** |
| two-bugs-with-case-id | PASS | PASS | PASS | PASS |
| complete-input | PASS | PASS | PASS | PASS |
| **Total** | **3/3** | **3/3** | **3/3** | **2/3** |

## Findings

1. **`real-email-no-alias` — V4 Pro passes, MiMo fails.** V4 Pro wrote `Frequency: 3 tries (stated count only)`. MiMo wrote `Always — 3 of 3 tries`, the exact failure the v1.1.1 "Stated count only" rule was added to prevent. MiMo also used the account email as the reporter; the input names no reporter.
2. **`two-bugs-with-case-id` passes on both.** Both split into two reports; QA-007 stays on the dark-mode report; MiMo keeps `2 of 2` as a stated count.
3. **`complete-input` passes on both.** All supplied fields used, the two steps kept, the message quoted, screenshot named but not listed as seen.

MiMo's failures are model reasoning errors on a correct skill contract. No skill change is proposed from this run.
