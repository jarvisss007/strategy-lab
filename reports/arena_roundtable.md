# Arena Roundtable — 2026-12-15

Tape: **storm-down** · session 2026-12-14 · 12 agents · opened 7, closed 9 this session · 86 open · 5684 forward closes all-time

> **This lab is 71% of the desk's scored record (5684 of 8001 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 46 of 86 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 9 closed this session, 5684 all-time. Oldest due row: TREND_RIDER TSLA, entered 2026-11-23, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+496), BOLL_SNAP (+323), DOUBLE_DIP (+170); cold hands: RSI2_DIP (-125), FRESH_HIGH (-259). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -24 bps over 1889 trades (t=-1.81) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +112 (n=305, d=92) · SHORT_EXT +27 (n=149, d=55) · BOLL_SNAP -39 (n=362, d=101) · PANIC_LITE -49 (n=1687, d=121) · PANIC_BOUNCE -66 (n=782, d=105) · DOUBLE_DIP -78 (n=677, d=106) · DEEP_DIP -92 (n=115, d=62) · REVERSAL_3 -370 (n=68, d=13) · RSI2_DIP -371 (n=133, d=15) · PULLBACK_50 -621 (n=57, d=13) · TREND_RIDER -701 (n=43, d=14)
- **calm-down**: BOLL_SNAP +229 (n=123, d=23) · REVERSAL_3 -50 (n=40, d=11) · RSI2_DIP -99 (n=98, d=13) · PANIC_LITE -130 (n=495, d=27) · DOUBLE_DIP -135 (n=231, d=25) · PANIC_BOUNCE -175 (n=271, d=23) · FRESH_HIGH -239 (n=42, d=16) · PULLBACK_50 -304 (n=35, d=12) · DEEP_DIP -336 (n=32, d=20) · TREND_RIDER -463 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +496 (n=55, d=24) · BOLL_SNAP +323 (n=355, d=38) · DOUBLE_DIP +170 (n=497, d=40) · PANIC_BOUNCE +151 (n=510, d=40) · STORM_DIP +93 (n=680, d=42) · PANIC_LITE +81 (n=925, d=46) · PULLBACK_50 -11 (n=71, d=18) · TREND_RIDER -48 (n=24, d=14) · REVERSAL_3 -70 (n=84, d=18) · RSI2_DIP -125 (n=146, d=21) · FRESH_HIGH -259 (n=54, d=23)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **95** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **85** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **65** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **54** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **46** entry days — **test LIVE (>=15)**
- SHORT_EXT: **23** entry days — **test LIVE (>=15)**
- STORM_DIP: **11** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -326 bps over 54 entry days (row mean -6, n=108) · win rate per entry day 33% (row hit 47%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -108 bps over 81 entry days (row mean +2, n=641) · win rate per entry day 38% (row hit 43%)
- STORM_DIP: per-entry-day mean +184 bps over 11 entry days (row mean +219, n=275) · win rate per entry day 54% (row hit 53%)
- FRESH_HIGH: per-entry-day mean -210 bps over 46 entry days (row mean -185, n=103) · win rate per entry day 37% (row hit 40%)
- SHORT_EXT: per-entry-day mean +255 bps over 23 entry days (row mean +272, n=41) · win rate per entry day 61% (row hit 58%)
- TREND_RIDER: per-entry-day mean -302 bps over 65 entry days (row mean -301, n=165) · win rate per entry day 37% (row hit 40%)
- RSI2_DIP: per-entry-day mean -52 bps over 95 entry days (row mean -70, n=915) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -57 bps over 80 entry days (row mean +82, n=453) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -84 bps over 85 entry days (row mean -71, n=362) · win rate per entry day 48% (row hit 46%)
- Exits on copied/zero-volume bars: **0** of 5589 forward exits tested; 95 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+496 bps, n=55); keep me on a short leash in calm-down (-336). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+151 bps, n=510); keep me on a short leash in calm-down (-175). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-130). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+170 bps, n=497); keep me on a short leash in calm-down (-135). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+93 bps, n=680); keep me on a short leash in storm-up (-294). Status: WATCH — positive but not significant.
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in storm-down (-259). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is storm-down (+650 bps, n=8); keep me on a short leash in calm-up (+27). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (-48 bps, n=24); keep me on a short leash in calm-up (-701). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (-99 bps, n=98); keep me on a short leash in calm-up (-371). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-50 bps, n=40); keep me on a short leash in calm-up (-370). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+323 bps, n=355); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (-11 bps, n=71); keep me on a short leash in calm-up (-621). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
