#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt (or to the path given as argv[1]):
a single predicted lowest SOL price in USD plus a short reason.

Basis (checked 2026-12-09 ~02:50 UTC, Finnhub/CoinGlass public quotes):
SOL traded near $59.3-$59.6, with a 24h range of $58.54-$61.14 and a
roughly -15% move over the prior week. The $58.54-$58.68 area had been
tested on three consecutive sessions (Dec 7 low 58.94, Dec 8 low 58.68,
Dec 9 low 58.58) while every bounce stalled below $61.16, and a Federal
Reserve decision falls inside the next 24 hours. A support level tested
that often on a weak bounce, in a downtrend, into a macro event is a
level that gives way: the call is a break to $57.38 before buyers step
back in, still above the Dec 6 capitulation wick low of $56.49.
"""

import re
import sys
from pathlib import Path

ENTRY = (
    "$57.38 — SOL's 24h low: triple-tested $58.54 support breaks "
    "tonight; bounces keep dying under $61.16, the week is -15%, and "
    "the Fed decision lands inside the window."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def check_gate(text: str) -> None:
    """Raise ValueError unless text passes the bounty gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"gate: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("gate: entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("gate: entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not re.search(r"\$\d+\.\d{2}\b", text):
        raise ValueError("format: entry must name one exact USD price")
    if "—" not in text:
        raise ValueError("format: entry must give a reason after the price")


def main(argv: list[str]) -> int:
    check_gate(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    if len(payload.decode("utf-8")) > MAX_CHARS:
        raise ValueError("gate: file content exceeds 180 characters")
    out = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
