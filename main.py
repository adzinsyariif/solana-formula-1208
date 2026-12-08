#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Writes the research-loop formula to /output/entry.txt. The text is kept
in this file so the graded run needs no network, no input files and no
environment beyond the stock Python 3.13 runtime.
"""

import os
import sys

# The formula itself: one ordered daily loop, named sources and tools,
# real thresholds, alert routing with dedupe, and fail-safe behaviour.
ENTRY = (
    "DAILY SOLANA RESEARCH LOOP, 07:00 UTC GitHub Actions cron. "
    "1) PULL: CoinGecko SOL price, Helius RPC volume/TVL, Birdeye DEX flows, "
    "LunarCrush sentiment, X API mentions, each cached 5 min, rate-limited. "
    "2) SCORE: GPT-5-mini ranks movers; flag if 24h price moves 8%, volume "
    "is 3x its 7d median, or new-token liquidity tops $500k. "
    "3) ALERT: Telegram bot posts flagged coins; dedupe by mint + 24h key, "
    "max 5/day, quiet 00-06 UTC, 6h cooldown per mint. "
    "4) LOG: JSONL rows to SQLite; a missing feed retries 3x with backoff, "
    "then pages on-call and freezes alerts, never failing silent. "
    "Cost cap $2/day."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
