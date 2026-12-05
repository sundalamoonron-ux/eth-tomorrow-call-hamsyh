#!/usr/bin/env python3
"""ETH Tomorrow — Sharpest Price Call Wins (make.fun).

Writes one short ETH forecast for tomorrow to /output/entry.txt.

Forecast (checked 2026-12-05T20:30:00Z via CoinGecko public API):
  ETH $1,319.19, 24h -12.97% (high $1,537.82 / low $1,253.92, 24h vol $45.2B)
  BTC $43,322, 24h -9.48%
  ETH 7d -19.87%, 30d -41.61%

Thesis, in one line: the washout is already in the tape. The -18.5%
peak-to-trough flush on $45B volume liquidated the leveraged longs
yesterday; tomorrow's flow is short-covering plus dip bids, and ETH's
high beta works in reverse on a flat BTC day. The bounce is mechanical,
so it stops at $1,380 — a stabilization, not a reversal.
Invalidation: a close below $1,250 (under the 24h low) means fresh
selling, not a spent cascade.
"""

import os

ENTRY = (
    "ETH closes 7 Dec at $1,380. The washout is already in the tape: "
    "ETH fell $1,538 to $1,254 in 24 hours on $45B volume, a -18.5% flush "
    "that wipes 10x longs and margin-calls 5x \u2014 the forced sellers sold "
    "yesterday. ETH fell -13% while BTC fell only -9.5%, so ETH was the "
    "high-beta leg of a market-wide de-risking; on a flat BTC day its beta "
    "works in reverse, and it is already +5% off the low. The bounce is "
    "mechanical, so it stops at $1,380. Wrong if ETH closes below $1,250: "
    "under the 24h low means fresh selling, not a spent cascade."
)


def main():
    # Gate self-check (RULES: entry.txt must be 1-600 UTF-8 chars, not blank).
    assert 1 <= len(ENTRY) <= 600, "entry length %d outside gate" % len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
