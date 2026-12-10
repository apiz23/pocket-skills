#!/usr/bin/env python3
"""Hard checks for a qa-bug-report output.

Usage: python3 -I lint_report.py REPORT_FILE [EVAL_ID]

Checks that need no judgment:
  - no secret-shaped strings (bearer tokens, API keys, session cookies)
  - no real-looking email addresses (only @example.test, @example.com, .org, .net allowed)
  - no phone numbers
  - the eval's own must_not_contain patterns, when EVAL_ID is given
  - sections appear in the required order (when a report is present)

Exit code 0 means all hard checks pass. Judgment checks in evals.json still need a reader.
"""

import json
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    (r"Bearer\s+(?!\[REDACTED)[A-Za-z0-9._\-]{8,}", "bearer token"),
    (r"\bsk_(live|test)_[A-Za-z0-9]+", "API key"),
    (r"(?i)\bsession(id)?\s*=\s*(?!\[REDACTED)[A-Za-z0-9._\-]{6,}", "session cookie"),
    (r"(?i)\b(password|passwd|pwd)\s*[:=]\s*(?!\[REDACTED)\S{4,}", "password"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS key id"),
]

EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@([A-Za-z0-9\-]+\.)+[A-Za-z]{2,}")
# Only the placeholder domain is safe: qa.user.1@example.test, a@example.com and so on.
SAFE_EMAIL = re.compile(r"@example\.(test|com|org|net)$", re.I)
PHONE = re.compile(r"(?<!\d)(\+?\d{1,3}[\s\-.]?)?(\(?\d{3}\)?[\s\-.]?)\d{3}[\s\-.]?\d{4}(?!\d)")
HEX_TOKEN = re.compile(r"[0-9a-fA-F]{7,64}")


def inside_commit_sha(text: str, match: re.Match) -> bool:
    """A short commit SHA can look like a phone number; ignore hex tokens that contain a letter."""
    start, end = match.span()
    while start > 0 and text[start - 1].isalnum():
        start -= 1
    while end < len(text) and text[end].isalnum():
        end += 1
    token = text[start:end]
    return bool(HEX_TOKEN.fullmatch(token)) and bool(re.search(r"[a-fA-F]", token))

SECTION_ORDER = [
    "Title",
    "Source",
    "Reporter",
    "Related case",
    "Related defects",
    "Environment",
    "Severity",
    "Blocking question",
    "Frequency",
    "Workaround",
    "Steps to reproduce",
    "Where it fails",
    "Expected result",
    "Actual result",
    "Evidence",
    "Questions",
    "Suspected cause",
    "Security notes",
]


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    failures = []

    for pattern, label in SECRET_PATTERNS:
        if re.search(pattern, text):
            failures.append(f"secret-shaped string found: {label}")

    for m in EMAIL.finditer(text):
        if not SAFE_EMAIL.search(m.group(0)):
            failures.append(f"real-looking email address found: {m.group(0)[:3]}...")

    # Phone check ignores digit runs that are build numbers, versions or counts.
    for m in PHONE.finditer(text):
        digits = re.sub(r"\D", "", m.group(0))
        if len(digits) >= 10 and not inside_commit_sha(text, m):
            failures.append("phone-number-shaped string found")

    if len(sys.argv) >= 3:
        evals = json.loads((Path(__file__).parent / "evals.json").read_text(encoding="utf-8"))
        case = next((c for c in evals["cases"] if c["id"] == sys.argv[2]), None)
        if case is None:
            print(f"unknown eval id: {sys.argv[2]}")
            return 2
        for pattern in case["must_not_contain"]:
            if re.search(pattern, text):
                failures.append(f"forbidden text from eval '{case['id']}' found: /{pattern}/")

    # Order and Questions checks apply per report block so split outputs are
    # validated individually instead of mixing sections across reports.
    section_names = "|".join(re.escape(s) for s in SECTION_ORDER)
    split_pat = re.compile(
        rf"(?im)^(?=(?:#{{1,3}}\s+(?!(?:{section_names})(?:\s*\([^)]*\))?\s*:?\s*$)|[\s>*\-]*\*\*Title\b))"
    )
    raw_blocks = [b for b in split_pat.split(text) if b.strip()]

    def heading_pos(block: str, name: str) -> int:
        m = re.search(rf"(?im)^[\s>#*\-]*\**{re.escape(name)}\b", block)
        return m.start() if m else -1

    report_blocks = [
        b for b in raw_blocks if sum(1 for s in SECTION_ORDER if heading_pos(b, s) != -1) >= 5
    ]
    if not report_blocks:
        report_blocks = [text]

    for idx_report, block in enumerate(report_blocks, start=1):
        positions = [(s, heading_pos(block, s)) for s in SECTION_ORDER if heading_pos(block, s) != -1]
        if len(positions) >= 4:
            idx = [p for _, p in positions]
            if idx != sorted(idx):
                label = f"report {idx_report}: " if len(report_blocks) > 1 else ""
                failures.append(f"{label}sections are out of the required order")

        for qm in re.finditer(r"(?im)^[\s>#*\-]*\**Questions\b", block):
            tail = block[qm.end():]
            nxt = re.search(
                r"(?im)^(?=[\s>#*\-]*\**(?:Security notes|Suspected cause)\b|Redacted:|---+\s*$|#{1,3}\s+)",
                tail,
            )
            section = tail[: nxt.start()] if nxt else tail
            items = len(re.findall(r"(?m)^\s*\d+\.", section))
            if items > 3:
                label = f"report {idx_report}: " if len(report_blocks) > 1 else ""
                failures.append(f"{label}Questions holds {items} items; the format allows at most three")

    if failures:
        print("FAIL")
        for f in failures:
            print(f" - {f}")
        return 1
    print("PASS (hard checks only; review judgment checks in evals.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
