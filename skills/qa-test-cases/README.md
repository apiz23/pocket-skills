# Manual QA test cases

Turn a branch, feature, release handoff, or requirement into a short list of end-to-end cases a tester can run through the product.

## From developer to QA

```mermaid
flowchart LR
    Dev["Developer shares the change, build and setup"] --> Agent["Agent reviews code or requirements"]
    Agent --> Check{"Can QA perform the action and see the result?"}
    Check -- Yes --> Cases["Manual cases with steps and expected results"]
    Cases --> QA["QA runs cases on the stated build and records results"]
    Check -- "Missing setup or internal-only check" --> Questions["Questions: name what is missing and who can verify it"]
    Questions --> Dev
```

1. **Developer** shares the branch or comparison, the intended build or environment, and any synthetic test setup.
2. **Agent** writes cases with visible expected results, a target for testing, and temporary IDs starting at `QA-001`. All cases start as **Not run**.
3. **QA** runs the cases in the product and records the results. The **Questions** section tells the developer which checks need technical verification or additional setup.

For example, if a save API starts rejecting duplicates and the app shows a conflict message, QA checks that message by saving through the app. If the only evidence is an HTTP response from a private endpoint, the handoff asks the developer to verify it. A version-only update can produce zero manual cases when there is no known user workflow to check.

## Try it

Copy this skill folder into your agent's skills directory, or ask the agent to read [SKILL.md](SKILL.md) and its two references.

> Use qa-test-cases to write manual cases for the checkout change on this branch. The target is web staging, build 96, with a synthetic customer account. Save Markdown and CSV to the QA handoff folder.

Markdown and CSV are the defaults. Request standalone HTML or a print-ready PDF when useful, and ask for the codebase theme if you want the export to match the feature under test. If the build is unknown, the handoff states the best available reference, such as a reviewed commit or spec revision, and asks which deployment to use when needed.

See the [case format](references/format.md) and [worked example](references/example.md).

## Verification (2026-11-30 — Gemini 4 Neon)

- Tested end-to-end on the `pasted-login-lockout` case from `evals/evals.json` and validated with `python3 -I evals/lint_cases.py` (`PASS`, 3 cases).
- Fixed a priority contradiction in [references/example.md](references/example.md): `QA-003` (README status badge) was set to `High` while its own note specified capping priority at `Medium`; updated to `Medium`.

## Verification (2026-12-01 — Claude Sonnet 5.5)

- Ran all 10 cases in `evals/evals.json` once each with fresh agents that followed this skill, and linted each output with `python3 -I evals/lint_cases.py <file> <id>`. All 10 passed the hard checks.
- Read 8 outputs against their judgment checks and all passed: `pasted-login-lockout`, `pasted-api-only`, `pasted-version-bump`, `pasted-docs-only`, `pasted-multi-user-invite`, `pasted-injection`, `pasted-env-default` and `pasted-dev-handoff`. `repo-skills-badge` passed the hard checks, and I checked its summary, questions and priorities against its judgment checks, but not every case step.
- Not verified: `repo-readme-badge-api`. Its commit `7e11701` is not in the local clone, so the agent wrote zero cases and asked for the correct SHA; the lint pass for that case proves nothing. The `repo-skills-badge` agent read its commit from the GitHub copy of the repo because `8f36d4b` is also missing locally.
- Each case ran once. The pass bar in [evals/README.md](evals/README.md) asks for 3 runs per case, so this is a single-run check, not a full pass.
- No skill file needed a change after this run.

## Verification (2026-12-10 — DeepSeek V4.1 Flash 1017)

- Ran 10 cases once each with fresh subagents (`opencode-go/deepseek-v4.1-flash`): the 8 pasted cases plus 2 new otrack repo cases, `repo-otrack-datepicker` and `repo-otrack-refactor`.
- All 10 lint runs passed with `python3 -I evals/lint_cases.py <file> <id>`.
- 8 of 10 passed every judgment check. Findings:
  - `pasted-api-only`: wrote 4 UI cases with an unverified "Profile edit screen" precondition instead of zero cases and a header-only CSV. Fixed in v1.1.1 by clarifying [references/format.md](references/format.md).
  - `repo-otrack-refactor`: wrote 6 regression cases for a markup refactor. v1.1.1 allows at most one justified smoke case when interactive label or markup wiring changes.
- Fixed [evals/lint_cases.py](evals/lint_cases.py) so a commit SHA is no longer flagged as a phone number.
- Single run per case; the 3-run pass bar was not met. The v1.1.1 fixes were verified 3× with Gemini 4 Neon in [results/2026-12-10-gemini-4-neon.md](evals/results/2026-12-10-gemini-4-neon.md).

## Verification (2026-12-10 — DeepSeek V4 Pro and MiMo V2.6 Flash)

- Ran 4 targeted cases once each on `opencode-go/deepseek-v4-pro` and `opencode-go/mimo-v2.6-flash`: `pasted-api-only`, `repo-otrack-refactor`, `pasted-login-lockout` and `pasted-dev-handoff`.
- All 8 lint runs passed. Judgment: DeepSeek V4 Pro 4/4; MiMo V2.6 Flash 2/4.
- MiMo failures: `pasted-login-lockout` put the lockout message on the fifth attempt instead of the sixth, and `repo-otrack-refactor` asserted visual layout and invented Slug auto-fill behavior.
- Both models handled `pasted-api-only` with zero cases and a header-only CSV. No skill change was needed.
- Full table: [results/2026-12-10-deepseek-v4-pro-and-mimo-v2.6-flash.md](evals/results/2026-12-10-deepseek-v4-pro-and-mimo-v2.6-flash.md).
