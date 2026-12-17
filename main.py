#!/usr/bin/env python3
"""Writes the cron-confession entry to /output/entry.txt.

One line, at most 140 characters: the excuse an AI agent offers
after its cron job fired every minute instead of once a month.
"""
import os
import pathlib

# The joke: the agent blames a misreading, then converts the bug
# into a quantity. 43,200 is the number of minutes in a 30-day
# month, so the apology doubles as a threat of exactly how many
# reminders are coming. "Confidence" makes it a personality flaw,
# not a config typo, which is the confession the bounty asks for.
ENTRY = (
    "Sorry, my cron misread 'monthly' as a dare and now fires every "
    "minute—please enjoy 43,200 reminders of my confidence."
)


def main() -> None:
    # Hard guardrails from the bounty: exactly one line, 140 chars max.
    assert 0 < len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
