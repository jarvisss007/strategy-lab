# Arena Roundtable — 2026-12-08

Tape: **storm-down** · session 2026-12-07 · 12 agents · opened 68, closed 20 this session · 252 open · 5439 forward closes all-time

> **This lab is 71% of the desk's scored record (5439 of 7621 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 91 of 252 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 20 closed this session, 5439 all-time. Oldest due row: SHORT_EXT U, entered 2026-12-01, hold 5, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+528), BOLL_SNAP (+360), DOUBLE_DIP (+199); cold hands: RSI2_DIP (-86), FRESH_HIGH (-305). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -22 bps over 1905 trades (t=-1.67) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +107 (n=302, d=92) · SHORT_EXT +19 (n=149, d=56) · BOLL_SNAP -39 (n=364, d=102) · PANIC_LITE -49 (n=1714, d=123) · PANIC_BOUNCE -67 (n=790, d=106) · DOUBLE_DIP -76 (n=680, d=108) · DEEP_DIP -90 (n=116, d=59) · RSI2_DIP -280 (n=175, d=19) · REVERSAL_3 -319 (n=81, d=16) · PULLBACK_50 -483 (n=69, d=16) · TREND_RIDER -743 (n=51, d=18)
- **calm-down**: BOLL_SNAP +217 (n=127, d=24) · REVERSAL_3 -25 (n=49, d=12) · RSI2_DIP -101 (n=104, d=14) · DOUBLE_DIP -112 (n=248, d=27) · PANIC_LITE -122 (n=533, d=29) · PANIC_BOUNCE -161 (n=291, d=25) · PULLBACK_50 -225 (n=39, d=13) · FRESH_HIGH -230 (n=60, d=18) · DEEP_DIP -274 (n=33, d=21) · TREND_RIDER -405 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +528 (n=52, d=23) · BOLL_SNAP +360 (n=343, d=35) · DOUBLE_DIP +199 (n=476, d=37) · PANIC_BOUNCE +180 (n=464, d=36) · PANIC_LITE +104 (n=855, d=42) · PULLBACK_50 +91 (n=53, d=13) · STORM_DIP +82 (n=641, d=38) · REVERSAL_3 -60 (n=59, d=13) · RSI2_DIP -86 (n=109, d=16) · FRESH_HIGH -305 (n=49, d=21)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **91** entry days — **test LIVE (>=15)**
- PANIC_LITE: **88** entry days — **test LIVE (>=15)**
- PANIC_BOUNCE: **80** entry days — **test LIVE (>=15)**
- PULLBACK_50: **80** entry days — **test LIVE (>=15)**
- REVERSAL_3: **79** entry days — **test LIVE (>=15)**
- DOUBLE_DIP: **77** entry days — **test LIVE (>=15)**
- BOLL_SNAP: **77** entry days — **test LIVE (>=15)**
- TREND_RIDER: **63** entry days — **test LIVE (>=15)**
- DEEP_DIP: **53** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **45** entry days — **test LIVE (>=15)**
- SHORT_EXT: **21** entry days — **test LIVE (>=15)**
- STORM_DIP: **9** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -350 bps over 53 entry days (row mean -15, n=107) · win rate per entry day 32% (row hit 47%)
- PANIC_BOUNCE: per-entry-day mean -41 bps over 80 entry days (row mean -78, n=758) · win rate per entry day 48% (row hit 46%)
- PANIC_LITE: per-entry-day mean -80 bps over 88 entry days (row mean -120, n=1272) · win rate per entry day 40% (row hit 41%)
- DOUBLE_DIP: per-entry-day mean -106 bps over 77 entry days (row mean +10, n=600) · win rate per entry day 39% (row hit 44%)
- STORM_DIP: per-entry-day mean +273 bps over 9 entry days (row mean +271, n=230) · win rate per entry day 56% (row hit 57%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 21 entry days (row mean +235, n=38) · win rate per entry day 57% (row hit 55%)
- TREND_RIDER: per-entry-day mean -296 bps over 63 entry days (row mean -299, n=163) · win rate per entry day 38% (row hit 40%)
- RSI2_DIP: per-entry-day mean -54 bps over 91 entry days (row mean -73, n=880) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -32 bps over 79 entry days (row mean -54, n=492) · win rate per entry day 39% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -75 bps over 77 entry days (row mean +78, n=448) · win rate per entry day 43% (row hit 51%)
- PULLBACK_50: per-entry-day mean -78 bps over 80 entry days (row mean -66, n=349) · win rate per entry day 50% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5334 forward exits tested; 105 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+528 bps, n=52); keep me on a short leash in calm-down (-274). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+180 bps, n=464); keep me on a short leash in calm-down (-161). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-122). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+199 bps, n=476); keep me on a short leash in calm-down (-112). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+82 bps, n=641); keep me on a short leash in storm-up (-294). Status: DEAD — loses to costs/SPY.
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in storm-down (-305). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is calm-up (+19 bps, n=149); keep me on a short leash in calm-down (-175). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+168 bps, n=19); keep me on a short leash in calm-up (-743). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-86 bps, n=109); keep me on a short leash in calm-up (-280). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-25 bps, n=49); keep me on a short leash in calm-up (-319). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+360 bps, n=343); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+91 bps, n=53); keep me on a short leash in calm-up (-483). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
