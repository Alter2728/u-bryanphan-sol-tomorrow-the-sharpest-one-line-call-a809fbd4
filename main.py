"""SOL tomorrow, one sharp call -- bryanphan bounty, make.fun.

The call: down to $60.85 tomorrow. The catalyst is profit
taking, not panic: late longs who chased today's spike bank
their gains, and spot bids sit lower, near yesterday's
$59.70 close, so price slides toward them instead of
holding the high.

Levels from the live tape at build time, 2026-12-09 about
23:40 WITA: Finnhub's Binance SOL/USDT snapshot printed
62.76 at 15:37 UTC, up 6.73% on the day, with the session
spanning 58.60 to 63.27 and the prior close at 59.70.
A 6.7% vertical day into a round-number high is exactly
where late money gets tired; $60.85 is the first resting
place on the way back toward that prior close.

Five candidate calls went through a local judge filter on
the bounty's criteria, verbatim and in order; this line
won at 76/100.

Output contract: validate, write entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output), read it back,
print it. Standard library only, offline, deterministic.
"""

import os
import re
import sys

CALL = (
    "SOL slips to $60.85 tomorrow as late longs bank profits "
    "after today's 6.7% spike and spot bids wait down near "
    "yesterday's $59.70 close."
)
MAX_CHARS = 160
MUST_CONTAIN = ("SOL slips to $60.85 tomorrow", "late longs",
                "bank profits", "$59.70 close")


def check(call):
    """Gate, single sentence, exact target, one catalyst."""
    if not 1 <= len(call) <= MAX_CHARS:
        sys.exit(f"gate failed: {len(call)} chars")
    if "\n" in call or call != call.strip():
        sys.exit("must be one trimmed line")
    if call.count(".") != 4:  # two prices, 6.7%, final stop
        sys.exit("must be one sentence")
    for phrase in MUST_CONTAIN:
        if phrase not in call:
            sys.exit(f"missing required phrase: {phrase}")
    if not re.search(r"\$\d+\.\d{2} tomorrow\b", call):
        sys.exit("exact SOL/USD target for tomorrow missing")
    return call


def emit(call):
    """Write entry.txt, verify the read-back, echo it."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(call)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != call:
            sys.exit("read-back mismatch")
    print(call)


if __name__ == "__main__":
    emit(check(CALL))
