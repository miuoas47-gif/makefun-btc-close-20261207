#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December 2026 — make.fun entry.

Writes one short text file holding exactly two things:
  1. One exact Bitcoin price in USD for the Binance BTC/USDT daily
     close on 7 December 2026.
  2. One sentence of concrete reasoning behind that number.

The price and reasoning were researched on 6 December 2026 and are
embedded below as data. No network access, no randomness, no arguments:
two runs produce byte-identical output.
"""

import os
import sys

# Researched 6 December 2026 (all times UTC):
# - Binance BTC/USDT daily candles: 2 Dec close $58,934.83; 3 Dec close
#   $52,853.16; 4 Dec open $52,853.16, high $53,637.54, low $42,000,
#   close $45,500 — a flash crash of 14-22% in 24 hours.
# - 5 Dec: price stabilised in the mid-$44,000s (about $43,400-$44,700),
#   after dipping below $41,000 for the first time since January 2024.
# - Flows: US spot Bitcoin ETFs saw a record $6.2bn of net outflows in
#   November, a ten-session outflow streak, then only brief inflows
#   ($63m on 1 Dec, $190m on 2 Dec) before $715.6m left on 3 Dec.
# - Liquidations: about $1.9bn of crypto long positions liquidated in
#   24 hours on 3 Dec. Fear & Greed Index at 12 (Extreme Fear).
# - Levels: $50,000 psychological support broken and now resistance;
#   next visible major support $44,942; deeper support $41,500.
# - Catalyst ahead: the Fed rate decision on Wednesday 9 December.
#
# Call: the oversold bounce off the $42,000 flash-crash low stalls just
# under the $44,942 level, with ETF outflows still dragging and traders
# waiting on the 9 December Fed decision, so the 7 December daily close
# lands at $44,850.

PRICE_USD = 44850

REASONING = (
    "After the 4 December flash crash to a $42,000 Binance low on $1.9bn "
    "of long liquidations and a record $6.2bn November ETF outflow, buyers "
    "are defending the mid-$44,000s and the next visible level is $44,942, "
    "so the 7 December close lands just under it as the oversold bounce "
    "stalls ahead of the 9 December Fed decision."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is a directory; default to /output/entry.txt.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    text = (
        "Bitcoin (BTC/USDT) daily close on 7 December 2026: $%s\n%s\n"
        % (format(PRICE_USD, ",d"), REASONING)
    )
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
