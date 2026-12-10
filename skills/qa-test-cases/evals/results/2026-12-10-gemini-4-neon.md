# qa-test-cases eval run — 2026-12-10 (v1.1.1 verification)

- **Model:** antigravity / gemini-4-neon (reported `gemini-4-neon-high`, fresh delegated agent per run)
- **Skill version:** 1.1.1
- **Scope:** Targeted verification after the 1.1.1 fixes — 3× runs on the two previously failing boundary cases (`pasted-api-only`, `repo-otrack-refactor`) plus 1× regression checks on two related cases (`pasted-dev-handoff`, `pasted-login-lockout`).
- **Outputs:** `evals/out/gemini-4-neon/<case>.md` and `<case>-run{1,2,3}.md` (git-ignored)

## Result

| Case | Runs | Lint | Judgment | Notes |
|---|---|---|---|---|
| pasted-api-only | 3 | 3/3 PASS | 3/3 PASS | 0 manual cases, header-only CSV, `PATCH /api/profile` listed under Questions as Technical verification; no UI screen or copy invented |
| repo-otrack-refactor | 3 | 3/3 PASS | 3/3 PASS | 1 non-destructive smoke case (`QA-001`) per run covering label-to-control wiring across the 3 refactored Svelte files, justified in Summary; exact labels from diff; spacing questions kept out of Expected Result |
| pasted-dev-handoff | 1 | 1/1 PASS | 1/1 PASS | Item 1 mapped to visible editor conflict message (`QA-001`); HTTP 409 in Questions; lodash, push notification, and README excluded |
| pasted-login-lockout | 1 | 1/1 PASS | 1/1 PASS | 6 cases; 5th attempt still shows `Email or password is incorrect.` and 6th+ shows lockout message; drift risk and expiry reset noted in Questions |

- **Hard checks:** 8/8 PASS
- **Judgment checks:** 8/8 PASS
- **Pass bar (2 of 3 runs):** 2/2 targeted cases passed 3/3 runs.

## Changes verified

1. `references/format.md` (`API, database or background job change`): no longer pushes models to invent a hypothetical screen precondition when a backend diff has no UI caller in evidence.
2. `SKILL.md` (`Rules`): aligned with `evals.json` to allow at most one justified smoke case when a refactor changes interactive markup or label-to-control wiring.
