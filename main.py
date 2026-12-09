"""ETH Tomorrow: Sharpest Price Call Wins entry.

Writes one two-sentence ETH call for tomorrow (Dec 10, 2026) to
/output/entry.txt: direction, key catalyst, exact invalidation level.
The call is 196 characters, inside the 1-240 gate.

The call was chosen from 6 candidates built and judged locally against
the published judge brief (see CANDIDATES.md). Grounded in real market
context verified 2026-12-09 ~00:10 UTC: ETH ~$1,430, -1.0% in 24h,
rebounding from the Dec 5 low near $1,245, stalled below $1,500
(Dec 7 high $1,518.35), daily RSI 27.67 (oversold), spot ETH ETFs on a
15-session net-outflow streak, and the Fed's Dec 9 decision (25bp hike
to 4.00-4.25% about 95% priced in, per CME FedWatch) with the 2027 dot
plot as the surprise risk. $1,400 is the level defended on Dec 7
(low $1,416.83) and Dec 8 (low $1,423.80); a daily close below it breaks
the bounce. Nov CPI lands Dec 10, 8:30am ET.
"""

import os
import sys

MAX_CHARS = 240

ENTRY = (
    "On Dec 10, ETH reclaims $1,500 as the Fed's fully priced 25bp hike "
    "lands with a softer 2027 dot plot, sparking a relief rally off "
    "oversold RSI. The call is dead if ETH closes the day below $1,400."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} gate",
              file=sys.stderr)
        return 1
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        print(f"entry has {len(sentences)} sentences, need 1-2",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
