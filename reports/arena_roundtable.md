# Arena Roundtable — 2026-12-17

Tape: **storm-down** · session 2026-12-16 · 12 agents · opened 2, closed 3 this session · 46 open · 5733 forward closes all-time

> **This lab is 71% of the desk's scored record (5733 of 8097 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 9 of 46 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 3 closed this session, 5733 all-time. Oldest due row: TREND_RIDER MOH, entered 2026-11-25, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+594), BOLL_SNAP (+342), TREND_RIDER (+240); cold hands: RSI2_DIP (-110), FRESH_HIGH (-196). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 45% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -20 bps over 1885 trades (t=-1.52) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +112 (n=306, d=91) · SHORT_EXT +27 (n=149, d=55) · BOLL_SNAP -39 (n=362, d=101) · PANIC_LITE -49 (n=1687, d=121) · PANIC_BOUNCE -66 (n=782, d=105) · DOUBLE_DIP -78 (n=677, d=106) · DEEP_DIP -87 (n=114, d=60) · RSI2_DIP -377 (n=128, d=13) · REVERSAL_3 -385 (n=66, d=11) · PULLBACK_50 -611 (n=55, d=11) · TREND_RIDER -686 (n=36, d=12)
- **calm-down**: BOLL_SNAP +229 (n=123, d=23) · REVERSAL_3 -50 (n=40, d=11) · RSI2_DIP -82 (n=99, d=14) · PANIC_LITE -130 (n=495, d=27) · DOUBLE_DIP -135 (n=231, d=25) · PANIC_BOUNCE -175 (n=271, d=23) · FRESH_HIGH -226 (n=43, d=16) · DEEP_DIP -245 (n=33, d=20) · PULLBACK_50 -304 (n=35, d=12) · TREND_RIDER -333 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +594 (n=55, d=23) · BOLL_SNAP +342 (n=354, d=39) · TREND_RIDER +240 (n=27, d=16) · DOUBLE_DIP +214 (n=498, d=40) · PANIC_BOUNCE +147 (n=489, d=40) · STORM_DIP +133 (n=673, d=42) · PANIC_LITE +85 (n=898, d=46) · PULLBACK_50 +11 (n=79, d=20) · REVERSAL_3 -54 (n=94, d=20) · RSI2_DIP -110 (n=163, d=23) · FRESH_HIGH -196 (n=38, d=22)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **95** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **86** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **67** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **55** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **47** entry days — **test LIVE (>=15)**
- SHORT_EXT: **24** entry days — **test LIVE (>=15)**
- STORM_DIP: **12** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -300 bps over 55 entry days (row mean +4, n=109) · win rate per entry day 34% (row hit 48%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -108 bps over 81 entry days (row mean +2, n=641) · win rate per entry day 38% (row hit 43%)
- STORM_DIP: per-entry-day mean +155 bps over 12 entry days (row mean +176, n=310) · win rate per entry day 50% (row hit 50%)
- FRESH_HIGH: per-entry-day mean -229 bps over 47 entry days (row mean -194, n=104) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +303 bps over 24 entry days (row mean +299, n=42) · win rate per entry day 62% (row hit 60%)
- TREND_RIDER: per-entry-day mean -291 bps over 67 entry days (row mean -281, n=170) · win rate per entry day 37% (row hit 39%)
- RSI2_DIP: per-entry-day mean -52 bps over 95 entry days (row mean -70, n=915) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -57 bps over 80 entry days (row mean +82, n=453) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -88 bps over 86 entry days (row mean -77, n=368) · win rate per entry day 48% (row hit 46%)
- Exits on copied/zero-volume bars: **0** of 5589 forward exits tested; 144 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+594 bps, n=55); keep me on a short leash in calm-down (-245). Status: WATCH — positive but not significant.
- PANIC_BOUNCE to the desk: my weather is storm-down (+147 bps, n=489); keep me on a short leash in calm-down (-175). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-130). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+214 bps, n=498); keep me on a short leash in calm-down (-135). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+133 bps, n=673); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in calm-down (-226). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is storm-down (+694 bps, n=8); keep me on a short leash in calm-up (+27). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+240 bps, n=27); keep me on a short leash in calm-up (-686). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (-82 bps, n=99); keep me on a short leash in calm-up (-377). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-50 bps, n=40); keep me on a short leash in calm-up (-385). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+342 bps, n=354); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+11 bps, n=79); keep me on a short leash in calm-up (-611). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
