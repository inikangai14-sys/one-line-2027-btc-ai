# One Line, 2027: The Bold Bitcoin and AI Call

A single bold, checkable prediction about Bitcoin and AI in 2027,
written by a deterministic program to `/output/entry.txt`.

## The line

> In 2027 Bitcoin ships post-quantum signatures and reclaims the 100k line — the AI scare that crashed it to the 41k floor becomes its upgrade story.

147 characters. It names Bitcoin, AI, and 2027, and commits to two things
a reader in 2027 can check and call wrong: Bitcoin shipping post-quantum
signatures, and Bitcoin trading back above the 100k line.

## Why this line

Written on 6 December 2026, the morning after Bitcoin crashed to a
~$41,700 low (Finnhub/Binance BTC/USDT: $44,845.67 at 2026-12-05 17:46 UTC,
day low $40,832.87; CoinGlass: $42,981.6 at 2026-12-06 00:48 UTC+8;
Reuters: $41,399.77, down 13.8% on 5 Dec). The trigger was a 2 December
2026 joint NSA/CISA/ONCD statement that frontier AI companies had found
weaknesses in existing cryptography — a post-quantum scare that drove
$3.62B of liquidations in 24 hours (497,530 traders, CoinGlass) and the
largest capitulation day in Bitcoin's history ($4B realized losses,
Glassnode). Nine Bitcoin developers have since made post-quantum
signatures their top priority, with implementation proposals targeted for
the end of January 2027. The line bets the scare becomes the upgrade:
the lock AI threatened gets rebuilt, and the price reclaims the 100k
line from the 41k floor.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic: no network, no clock, no randomness, no input.
Running it twice produces byte-identical output.
