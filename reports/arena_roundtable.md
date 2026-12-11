# Arena Roundtable — 2026-12-11

Tape: **storm-down** · session 2026-12-10 · 12 agents · opened 37, closed 66 this session · 100 open · 5663 forward closes all-time

> **This lab is 72% of the desk's scored record (5663 of 7912 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 12 of 100 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 66 closed this session, 5663 all-time. Oldest due row: TREND_RIDER OKTA, entered 2026-11-19, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+541), BOLL_SNAP (+348), DOUBLE_DIP (+185); cold hands: RSI2_DIP (-100), FRESH_HIGH (-299). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 45% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -22 bps over 1907 trades (t=-1.65) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +104 (n=303, d=91) · SHORT_EXT +27 (n=149, d=55) · BOLL_SNAP -39 (n=364, d=102) · PANIC_LITE -49 (n=1708, d=122) · PANIC_BOUNCE -67 (n=790, d=106) · DOUBLE_DIP -76 (n=680, d=107) · DEEP_DIP -83 (n=119, d=64) · REVERSAL_3 -357 (n=70, d=13) · RSI2_DIP -359 (n=134, d=16) · PULLBACK_50 -571 (n=61, d=14) · TREND_RIDER -705 (n=46, d=15)
- **calm-down**: BOLL_SNAP +217 (n=127, d=24) · REVERSAL_3 -29 (n=52, d=12) · RSI2_DIP -62 (n=120, d=14) · PANIC_LITE -122 (n=530, d=28) · DOUBLE_DIP -125 (n=244, d=26) · PANIC_BOUNCE -161 (n=290, d=24) · FRESH_HIGH -231 (n=52, d=18) · PULLBACK_50 -234 (n=40, d=13) · DEEP_DIP -300 (n=34, d=21) · TREND_RIDER -476 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +541 (n=53, d=23) · BOLL_SNAP +348 (n=346, d=36) · DOUBLE_DIP +185 (n=467, d=38) · PANIC_BOUNCE +168 (n=499, d=38) · PANIC_LITE +98 (n=902, d=44) · STORM_DIP +98 (n=668, d=40) · PULLBACK_50 +48 (n=64, d=16) · TREND_RIDER +20 (n=23, d=13) · REVERSAL_3 -53 (n=67, d=16) · RSI2_DIP -100 (n=133, d=19) · FRESH_HIGH -299 (n=45, d=22)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **94** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **79** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **63** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **54** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **46** entry days — **test LIVE (>=15)**
- SHORT_EXT: **23** entry days — **test LIVE (>=15)**
- STORM_DIP: **10** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -326 bps over 54 entry days (row mean -6, n=108) · win rate per entry day 33% (row hit 47%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -103 bps over 80 entry days (row mean +3, n=640) · win rate per entry day 39% (row hit 43%)
- STORM_DIP: per-entry-day mean +246 bps over 10 entry days (row mean +232, n=270) · win rate per entry day 60% (row hit 53%)
- FRESH_HIGH: per-entry-day mean -210 bps over 46 entry days (row mean -185, n=103) · win rate per entry day 37% (row hit 40%)
- SHORT_EXT: per-entry-day mean +255 bps over 23 entry days (row mean +272, n=41) · win rate per entry day 61% (row hit 58%)
- TREND_RIDER: per-entry-day mean -296 bps over 63 entry days (row mean -299, n=163) · win rate per entry day 38% (row hit 40%)
- RSI2_DIP: per-entry-day mean -50 bps over 94 entry days (row mean -69, n=908) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -71 bps over 79 entry days (row mean +80, n=452) · win rate per entry day 43% (row hit 51%)
- PULLBACK_50: per-entry-day mean -79 bps over 83 entry days (row mean -67, n=357) · win rate per entry day 49% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5334 forward exits tested; 329 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+541 bps, n=53); keep me on a short leash in calm-down (-300). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+168 bps, n=499); keep me on a short leash in calm-down (-161). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-122). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+185 bps, n=467); keep me on a short leash in calm-down (-125). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+98 bps, n=668); keep me on a short leash in storm-up (-294). Status: WATCH — positive but not significant.
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in storm-down (-299). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is storm-down (+538 bps, n=8); keep me on a short leash in calm-up (+27). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+20 bps, n=23); keep me on a short leash in calm-up (-705). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (-62 bps, n=120); keep me on a short leash in calm-up (-359). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-29 bps, n=52); keep me on a short leash in calm-up (-357). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+348 bps, n=346); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+48 bps, n=64); keep me on a short leash in calm-up (-571). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
