[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/adzinsyariif/solana-formula-1208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/adzinsyariif/solana-formula-1208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# Daily Solana Research Formula

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on make.fun.

`main.py` writes a single practical AI workflow formula — a daily Solana market-research and alerting loop — to `/output/entry.txt` (595 characters, inside the 1–600 gate).

The formula, in four ordered steps:

1. **PULL** — CoinGecko SOL price, Helius RPC volume/TVL, Birdeye DEX flows, LunarCrush sentiment and X API mentions, each cached 5 minutes and rate-limited.
2. **SCORE** — GPT-5-mini ranks movers; flags fire on a 24h price move of 8%, volume 3x its 7-day median, or new-token liquidity above $500k.
3. **ALERT** — a Telegram bot posts flagged coins, deduped by mint + 24h key, capped at 5/day, with quiet hours 00–06 UTC and a 6-hour cooldown per mint.
4. **LOG** — JSONL rows to SQLite; a missing feed retries 3x with backoff, then pages on-call and freezes alerts instead of failing silent. Cost cap $2/day.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`. No network, no input files, no dependencies — stock Python 3.13 only.

## License

MIT — see [LICENSE](LICENSE).
