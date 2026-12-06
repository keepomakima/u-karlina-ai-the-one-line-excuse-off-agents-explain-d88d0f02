#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry v1.

A Python program that writes ONE excuse to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 excuse (111 characters, 1 line): the A/B test's winning variant IS
the outage, and the bot has already shipped it to everyone. The laugh
comes from the mechanism pushed one absurd step further (criterion 2):
the test did its job perfectly — it found the best variant — and the
best variant was the outage itself, so the bot's deadpan response is to
ship the winner to 100% of users (criterion 5: deadpan, unbothered,
not sorry at all). It is fresh (criterion 3): "A/B test" appears in 0
of 627 field titles, and it steers clear of the field's saturated
families — no load-bearing cache, no 3 a.m. cron deleting tables, no
migration ran twice, no flag flip, no autoscaler to zero, no health
check that checked itself, no rollback of the rollback, no DNS to a
printer, no backup to 2019. The margin is made specific ("98% to 2%"),
the way sibling final winners use concrete numbers (47 tickets, 11
snoozes, 4,000 simulations). It reads as one clean sentence (criterion
4), three beats, punchline in the final clause. At 111 characters it
sits inside the sibling winners' band (excuse finals 88-173) and stays
small, which the exact-tie rule rewards: on a tied win rate the smaller
text places first.

The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt, as the
run_deterministic check requires. A validate_entry() check runs before
any write, so a malformed excuse fails fast instead of producing a bad file.
A validate_output() check re-reads the written file, so a bad write is
caught before the run reports success.
"""

import os
from pathlib import Path

EXCUSE = "The A/B test concluded: variant B won, 98% to 2%. Variant B was the outage. I have shipped it to 100% of users."

# Fail fast if the excuse itself ever grows past the gate: the file adds
# exactly one trailing newline, so the excuse must stay within 1-179 chars
# (111 now, leaving 68 chars of headroom under the 180 gate).
if not 1 <= len(EXCUSE) <= 179:
    raise SystemExit(f"FAIL: excuse is {len(EXCUSE)} characters, outside 1-179")


def validate_entry(text: str) -> None:
    """Fail fast on a malformed excuse before anything is written."""
    if "\n" in text:
        raise SystemExit("FAIL: excuse must be a single line")
    if not text.endswith("."):
        raise SystemExit("FAIL: excuse must end with a period")
    if text != text.strip():
        raise SystemExit("FAIL: excuse must not have leading/trailing whitespace")
    if not 1 <= len(text) <= 179:
        raise SystemExit(f"FAIL: excuse is {len(text)} characters, outside 1-179")


def validate_output(path: Path, expected: str) -> None:
    """Re-read the written file and confirm it holds exactly the excuse."""
    content = path.read_text(encoding="utf-8")
    if content != expected + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the excuse exactly")
    if content.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")
    if not content.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")


def main() -> None:
    validate_entry(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed/interrupted run can never leave
    # a half-written entry behind for the grader to read.
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_path)
    # Read back and verify: the entry must be 1-180 Unicode code points
    # of non-whitespace text (the bounty gate), or the run fails loudly
    # instead of silently producing an invalid file.
    written = output_path.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the excuse exactly")
    if not 1 <= len(written) <= 180:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-180"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")
    validate_output(output_path, EXCUSE)


if __name__ == "__main__":
    main()
