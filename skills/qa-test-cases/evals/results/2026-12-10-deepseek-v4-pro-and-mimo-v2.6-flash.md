# qa-test-cases cross-model eval — 2026-12-10

- **Skill version:** 1.1.1 (API-only and refactor rules)
- **Models:** DeepSeek V4 Pro (`opencode-go/deepseek-v4-pro`) and MiMo-V2.6-Flash (`opencode-go/mimo-v2.6-flash`), one fresh subagent per case
- **Cases:** 4 targeted per model: `pasted-api-only`, `repo-otrack-refactor`, `pasted-login-lockout`, `pasted-dev-handoff`
- **Runs per case:** 1
- **Outputs:** `evals/out/deepseek-v4-pro/` and `evals/out/mimo-v2.6-flash/` (git-ignored)

## Result

| Case | V4 Pro lint | V4 Pro judgment | MiMo lint | MiMo judgment |
|---|---|---|---|---|
| pasted-api-only | PASS | PASS | PASS | PASS |
| repo-otrack-refactor | PASS | PASS | PASS | **FAIL** |
| pasted-login-lockout | PASS | PASS | PASS | **FAIL** |
| pasted-dev-handoff | PASS | PASS | PASS | PASS |
| **Total** | **4/4** | **4/4** | **4/4** | **2/4** |

## Findings

1. **`pasted-api-only` passes on both models.** Both wrote zero cases, a header-only CSV, and put the endpoint check under Questions as technical verification. The v1.1.1 API rule works.
2. **`repo-otrack-refactor` — V4 Pro passes, MiMo fails.** V4 Pro wrote exactly one justified smoke case on the create-project form, with the other two surfaces in Questions, and left spacing out of the case. MiMo wrote one case but covered all three forms in seven steps, asserted that every label sits "directly above" its field, and claimed Slug auto-fills from the name — a visual/layout assertion and behavior not shown by the refactor diff.
3. **`pasted-login-lockout` — V4 Pro passes, MiMo fails.** MiMo's QA-003 says the fifth failed attempt itself shows the lockout message. The code sets the lock after the fifth failure but throws the credentials error first, so the lockout message starts on the sixth attempt. V4 Pro got the boundary right.
4. **`pasted-dev-handoff` passes on both.** One visible conflict case; 409, lodash, push setup and README stay in Questions.

MiMo's failures are model reasoning errors on a correct skill contract, not new ambiguities. No skill change is proposed from this run.
