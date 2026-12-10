# pocketskills

[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-5-blue?style=flat-square)](skills)
[![Works with](https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20claude.ai%20%C2%B7%20SKILL.md-8A2BE2?style=flat-square)](#install)
[![Evals](https://img.shields.io/badge/evals-2%20suites-success?style=flat-square)](skills/qa-bug-report/evals/README.md)
[![GitHub stars](https://img.shields.io/github/stars/apiz23/pocket-skills?style=flat-square)](https://github.com/apiz23/pocket-skills/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/apiz23/pocket-skills?style=flat-square)](https://github.com/apiz23/pocket-skills/commits/main)

A small collection of portable agent skills — drop-in `SKILL.md` folders you can install into Claude Code, claude.ai, or any agent that reads YAML frontmatter.

Each skill is self-contained: its own folder, its own frontmatter, its own README. They are designed to inspect the project in front of them and derive their output from it, rather than hardcoding values from the skill itself.

## Skills

| Skill | Description | Status |
|---|---|---|
| [social-preview-cards](skills/social-preview-cards/) | Builds on-brand social share preview images for a web project — a 1200x630 OpenGraph link-preview card and a 1080x1920 story card — by inspecting the codebase for its framework, palette, fonts, logo and avatar, then wiring up the metadata. | tested on Next.js 16.4.0 (partially tested elsewhere); reviewed with Gemini 4 Neon on 2026-11-30 (see the skill QA notes) |
| [brand-logo-from-codebase](skills/brand-logo-from-codebase/) | Designs a logo mark, app icon, favicon or brand symbol for a project by reading its codebase for the name, purpose, palette, radius and tone, then either generating the SVG and its colorways or writing a ready-to-paste design prompt. | tested on hafizu-portfolio (Next.js 16.1.6); `logo_tools.py` re-tested & fixed with Gemini 4 Neon on 2026-11-30 (`--allow-radius`, flexible `viewBox`, transparent `flat` colorway) |
| [logo-splash-animation](skills/logo-splash-animation/) | Builds an animated splash screen or loading intro for a project's logo — stroke draw-on, hard snaps, optional scanline — as standalone HTML or a React / Next.js component with Framer Motion. | tested on hafizu-portfolio (Next.js 16.1.6); `annotate_svg.py` & template re-tested & fixed with Gemini 4 Neon on 2026-11-30 (HTML escaping, comma `viewBox`, reduced-motion `DONE_MS`) |
| [qa-test-cases](skills/qa-test-cases/) | Generates manual end-to-end QA cases from a code change or handoff, with observable results and a target build or source reference. | tested on synthetic handoffs, a portfolio route, and `pasted-login-lockout` via `lint_cases.py` with Gemini 4 Neon on 2026-11-30 (`example.md` priority fix applied); v1.1 evaluated on 10 cases with DeepSeek V4.1 Flash 1017 on 2026-12-10 (10/10 lint, 8/10 judgment — [results](skills/qa-test-cases/evals/results/2026-12-10-deepseek-v4.1-flash.md)); v1.1.1 API-only & refactor rule fixes verified 3× with Gemini 4 Neon (8/8 lint & judgment — [results](skills/qa-test-cases/evals/results/2026-12-10-gemini-4-neon.md)); cross-model check on v1.1.1 with DeepSeek V4 Pro (4/4) and MiMo V2.6 Flash (2/4) on 2026-12-10 — [results](skills/qa-test-cases/evals/results/2026-12-10-deepseek-v4-pro-and-mimo-v2.6-flash.md) |
| [qa-bug-report](skills/qa-bug-report/) | Turns a rough bug note, log excerpt or failed test case into a clean, reproducible report, with exact quotes, redacted secrets and explicit gaps instead of guesses. | tested on synthetic notes, 14 eval cases, and `secrets-and-injection` via `lint_report.py` with Gemini 4 Neon on 2026-11-30 (`example.md` section-order fix applied); v1.1 evaluated on 14 cases with DeepSeek V4.1 Flash 1017 on 2026-12-10 (14/14 lint, 13/14 judgment — [results](skills/qa-bug-report/evals/results/2026-12-10-deepseek-v4.1-flash.md)); v1.1.1 frequency rule fix verified 3× with Gemini 4 Neon (5/5 lint & judgment — [results](skills/qa-bug-report/evals/results/2026-12-10-gemini-4-neon.md)); cross-model check on v1.1.1 with DeepSeek V4 Pro (3/3) and MiMo V2.6 Flash (2/3) on 2026-12-10 — [results](skills/qa-bug-report/evals/results/2026-12-10-deepseek-v4-pro-and-mimo-v2.6-flash.md) |

## Install

### Claude Code

Copy the skill folder (use the folder name):

```bash
mkdir -p ~/.claude/skills
cp -R skills/social-preview-cards ~/.claude/skills/
cp -R skills/brand-logo-from-codebase ~/.claude/skills/
cp -R skills/logo-splash-animation ~/.claude/skills/
cp -R skills/qa-test-cases ~/.claude/skills/
cp -R skills/qa-bug-report ~/.claude/skills/
```

Then start (or restart) Claude Code and ask for the task in plain language — the `name` and `description` fields in the frontmatter drive discovery.

### claude.ai

Zip the skill folder so the archive is named `<name>.skill`, then upload it:

```bash
cd skills
zip -r social-preview-cards.skill social-preview-cards
zip -r brand-logo-from-codebase.skill brand-logo-from-codebase
zip -r logo-splash-animation.skill logo-splash-animation
zip -r qa-test-cases.skill qa-test-cases
zip -r qa-bug-report.skill qa-bug-report
```

Upload each `<name>.skill` in claude.ai under Settings → Capabilities → Skills. The zips must keep the bundle contents (`SKILL.md`, `scripts/`, `assets/`, `references/`) at the archive root, as above.

### Other agents

Any agent that loads `SKILL.md` files with YAML frontmatter works. Copy the skill folder into that agent's skills directory — for example, Hermes Agent uses `~/.hermes/skills/`.

## Skill documentation

Each skill folder has its own documentation:

- [social-preview-cards README](skills/social-preview-cards/README.md) · [QA notes](skills/social-preview-cards/qa/README.md)
- [brand-logo-from-codebase SKILL.md](skills/brand-logo-from-codebase/SKILL.md) · [QA notes](skills/brand-logo-from-codebase/qa/README.md)
- [logo-splash-animation SKILL.md](skills/logo-splash-animation/SKILL.md) · [QA notes](skills/logo-splash-animation/qa/README.md)
- [qa-test-cases README](skills/qa-test-cases/README.md) · [developer-to-QA workflow](skills/qa-test-cases/README.md#from-developer-to-qa)
- [qa-bug-report README](skills/qa-bug-report/README.md) · [eval suite](skills/qa-bug-report/evals/README.md)

## Contributors

- **Muhammad Hafizuddin ([apiz23](https://github.com/apiz23))** — author and maintainer
- **Claude** (Anthropic) — skill authoring, evals, and verification
- **Antigravity (`agy`)** (Google Gemini) — script hardening, QA testing, and documentation updates

## License

MIT — see [LICENSE](LICENSE).
