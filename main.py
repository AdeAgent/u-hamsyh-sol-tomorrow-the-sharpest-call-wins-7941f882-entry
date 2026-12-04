#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins - make.fun entry.

Writes one short SOL price call for Saturday 5 December 2026 to
/output/entry.txt. Pure standard library: no network, no files read,
no randomness - the same bytes on every run.

Call (234 characters): downside continuation. SOL slid from $70.46 to
$66.79 in two days without reclaiming $68.80, so sellers still own the
tape; the +1.59% daily bounce reads as relief, not a turn. The call is
void on an hourly close above $68.80.
"""

import os

# The entry text, exactly as judged: two sentences, concrete range,
# real driver from live prices, checkable invalidation.
ENTRY = (
    "SOL closes Saturday at $64.50-$66.00. "
    "It slid from $70.46 to $66.79 in two days and never reclaimed "
    "$68.80, so sellers still own the tape and the +1.59% daily bounce "
    "is relief, not a turn; an hourly close above $68.80 voids this call."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the entry text from its parts, in judging order."""
    forecast = "SOL closes Saturday at $64.50-$66.00."
    thesis = (
        "It slid from $70.46 to $66.79 in two days and never reclaimed "
        "$68.80, so sellers still own the tape and the +1.59% daily bounce "
        "is relief, not a turn; an hourly close above $68.80 voids this call."
    )
    return forecast + " " + thesis


def main() -> None:
    text = build_entry()
    assert text == ENTRY, "assembled text drifted from the entry constant"
    assert 1 <= len(text) <= 300, "gate: entry must be 1-300 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and confirm the file on disk is byte-identical to the
    # text we judged: a silent write failure must never ship a stale file.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        assert handle.read() == text, "written entry differs from text"


if __name__ == "__main__":
    main()
