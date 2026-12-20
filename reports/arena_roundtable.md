# Arena Roundtable — 2026-12-20

Tape: **calm-down** · session 2026-12-18 · 12 agents · opened 3, closed 10 this session · 32 open · 5752 forward closes all-time

> **This lab is 71% of the desk's scored record (5752 of 8150 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 0 of 32 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 10 closed this session, 5752 all-time. No due rows on the book. This pass ran outside market hours, so every due row was eligible to close.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+229), REVERSAL_3 (-50), RSI2_DIP (-86); cold hands: DEEP_DIP (-236), PULLBACK_50 (-304). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -19 bps over 1868 trades (t=-1.4) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +112 (n=306, d=91) · SHORT_EXT +50 (n=142, d=57) · BOLL_SNAP -39 (n=362, d=101) · PANIC_LITE -49 (n=1687, d=121) · PANIC_BOUNCE -66 (n=782, d=105) · DOUBLE_DIP -78 (n=677, d=106) · DEEP_DIP -87 (n=114, d=60) · RSI2_DIP -377 (n=111, d=11) · REVERSAL_3 -396 (n=59, d=9) · PULLBACK_50 -661 (n=46, d=9) · TREND_RIDER -734 (n=32, d=10)
- **calm-down**: BOLL_SNAP +229 (n=123, d=23) · REVERSAL_3 -50 (n=40, d=11) · RSI2_DIP -86 (n=96, d=13) · PANIC_LITE -130 (n=495, d=27) · DOUBLE_DIP -135 (n=231, d=25) · PANIC_BOUNCE -175 (n=271, d=23) · FRESH_HIGH -222 (n=43, d=16) · TREND_RIDER -234 (n=27, d=11) · DEEP_DIP -236 (n=33, d=20) · PULLBACK_50 -304 (n=35, d=12)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +660 (n=54, d=23) · BOLL_SNAP +373 (n=349, d=37) · TREND_RIDER +335 (n=31, d=17) · DOUBLE_DIP +231 (n=496, d=38) · PANIC_BOUNCE +163 (n=483, d=39) · STORM_DIP +147 (n=663, d=40) · PANIC_LITE +100 (n=878, d=45) · PULLBACK_50 +62 (n=79, d=20) · REVERSAL_3 -33 (n=95, d=21) · RSI2_DIP -87 (n=165, d=24) · FRESH_HIGH -96 (n=34, d=23)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **95** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **86** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **69** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **55** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **49** entry days — **test LIVE (>=15)**
- SHORT_EXT: **24** entry days — **test LIVE (>=15)**
- STORM_DIP: **14** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -300 bps over 55 entry days (row mean +4, n=109) · win rate per entry day 34% (row hit 48%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -108 bps over 81 entry days (row mean +2, n=641) · win rate per entry day 38% (row hit 43%)
- STORM_DIP: per-entry-day mean +200 bps over 14 entry days (row mean +190, n=322) · win rate per entry day 57% (row hit 51%)
- FRESH_HIGH: per-entry-day mean -236 bps over 49 entry days (row mean -200, n=107) · win rate per entry day 35% (row hit 39%)
- SHORT_EXT: per-entry-day mean +303 bps over 24 entry days (row mean +299, n=42) · win rate per entry day 62% (row hit 60%)
- TREND_RIDER: per-entry-day mean -259 bps over 69 entry days (row mean -256, n=174) · win rate per entry day 39% (row hit 40%)
- RSI2_DIP: per-entry-day mean -52 bps over 95 entry days (row mean -70, n=915) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -57 bps over 80 entry days (row mean +82, n=453) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -88 bps over 86 entry days (row mean -77, n=368) · win rate per entry day 48% (row hit 46%)
- Exits on copied/zero-volume bars: **0** of 5589 forward exits tested; 163 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+660 bps, n=54); keep me on a short leash in calm-down (-236). Status: WATCH — positive but not significant.
- PANIC_BOUNCE to the desk: my weather is storm-down (+163 bps, n=483); keep me on a short leash in calm-down (-175). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-130). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+231 bps, n=496); keep me on a short leash in calm-down (-135). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+147 bps, n=663); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in calm-down (-222). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is calm-down (+193 bps, n=10); keep me on a short leash in calm-up (+50). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+335 bps, n=31); keep me on a short leash in calm-up (-734). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (-86 bps, n=96); keep me on a short leash in calm-up (-377). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is storm-down (-33 bps, n=95); keep me on a short leash in calm-up (-396). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+373 bps, n=349); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+62 bps, n=79); keep me on a short leash in calm-up (-661). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
