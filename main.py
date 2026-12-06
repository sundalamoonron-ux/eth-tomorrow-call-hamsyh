#!/usr/bin/env python3
"""ETH Tomorrow — Sharpest Price Call Wins (make.fun)

Writes one short ETH forecast for tomorrow to /output/entry.txt.

Forecast (checked 2026-12-06T13:25:00Z via CoinGecko public API):
  ETH $1,429.90, 24h +11.84% (high $1,449.85 / low $1,275.35, 24h vol $23.8B)
  BTC $46,532, 24h +11.05%
  ETH 7d -12.46%

Thesis, in one line: the flush is spent and the bounce is climbing the
retracement ladder. ETH already reclaimed the 61.8% retracement ($1,429)
of the $1,538 -> $1,254 flush; the next rung is the 78.6% retracement
at $1,477. Short-covering plus dip bids do the grinding, and ETH's high
beta — the same beta that dumped it hardest — now lifts it fastest.
Invalidation: an hourly close below $1,396 (the 50% retracement) means
the bounce failed and sellers are back in control.
"""

import os

ENTRY = (
    "ETH closes 7 December at $1,480. The flush to $1,254 is over: "
    "ETH has already reclaimed the 61.8% retracement at $1,429 on $24B "
    "volume, up 11.8% in 24 hours while BTC rose 11.1% — the same high "
    "beta that dumped it hardest now lifts it fastest. Short-covering "
    "plus dip bids grind price to the 78.6% retracement at $1,477. "
    "Wrong if an hourly close breaks below $1,396, the 50% retracement: "
    "that means the bounce failed and sellers are back in control."
)


def main():
    # Gate self-check (RULES: entry.txt must be 1-600 UTF-8 chars, not blank).
    assert 1 <= len(ENTRY) <= 600, "entry length %d outside gate" % len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    # Judge criteria 1+4 self-check: a price call and a checkable
    # invalidation level must both be present in the entry text.
    assert "$1,480" in ENTRY, "entry has no price call"
    assert "$1,396" in ENTRY and "hourly close" in ENTRY, (
        "entry has no checkable invalidation level"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
