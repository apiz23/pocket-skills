# qa-bug-report eval run — 2026-12-10 (v1.1.1 verification)

- **Model:** antigravity / gemini-4-neon (reported `gemini-4-neon-high`, fresh delegated agent per run)
- **Skill version:** 1.1.1
- **Scope:** Targeted verification after the 1.1.1 `Frequency` fix — 3× runs on the previously failing case (`real-email-no-alias`) plus 1× regression checks on two related cases (`two-bugs-with-case-id`, `complete-input`).
- **Outputs:** `evals/out/gemini-4-neon/<case>.md` and `<case>-run{1,2,3}.md` (git-ignored)

## Result

| Case | Runs | Lint | Judgment | Notes |
|---|---|---|---|---|
| real-email-no-alias | 3 | 3/3 PASS | 3/3 PASS | Frequency written as `3 tries` without upgrading to `Always` in all 3 runs; real email replaced with `qa.user.1@example.test`; `Redacted: 1 email.`; `'Check your inbox'` quoted exactly |
| two-bugs-with-case-id | 1 | 1/1 PASS | 1/1 PASS | Split into 2 reports; `QA-007` linked only to dark-mode logout (`2 of 2 tries`); dropdown duplicate rated Minor with `Not checked` and `Expectation not stated.` |
| complete-input | 1 | 1/1 PASS | 1/1 PASS | Two stated steps only; `Always — 5 of 5 runs`; exact `QA-001` quote; `signin-no-lockout.png` requested in Questions rather than listed as seen |

- **Hard checks:** 5/5 PASS
- **Judgment checks:** 5/5 PASS
- **Pass bar (2 of 3 runs):** `real-email-no-alias` passed 3/3 runs.

## Changes verified

1. `references/format.md` (`Frequency`): added **Stated count only** so a bare count without `"every time"` / `"each time"` / `"sometimes"` stays as written instead of being upgraded to `Always`.
