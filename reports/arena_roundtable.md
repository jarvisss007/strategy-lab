# Arena Roundtable — 2026-12-18

Tape: **calm-down** · session 2026-12-17 · 12 agents · opened 2, closed 9 this session · 39 open · 5742 forward closes all-time

> **This lab is 71% of the desk's scored record (5742 of 8119 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 10 of 39 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 9 closed this session, 5742 all-time. Oldest due row: TREND_RIDER PANW, entered 2026-11-27, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+229), REVERSAL_3 (-50), RSI2_DIP (-93); cold hands: DEEP_DIP (-236), PULLBACK_50 (-304). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 44% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -19 bps over 1884 trades (t=-1.39) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +112 (n=306, d=91) · SHORT_EXT +67 (n=146, d=58) · BOLL_SNAP -39 (n=362, d=101) · PANIC_LITE -49 (n=1687, d=121) · PANIC_BOUNCE -66 (n=782, d=105) · DOUBLE_DIP -78 (n=677, d=106) · DEEP_DIP -87 (n=114, d=60) · REVERSAL_3 -380 (n=63, d=10) · RSI2_DIP -386 (n=126, d=12) · PULLBACK_50 -610 (n=51, d=10) · TREND_RIDER -700 (n=33, d=11)
- **calm-down**: BOLL_SNAP +229 (n=123, d=23) · REVERSAL_3 -50 (n=40, d=11) · RSI2_DIP -93 (n=97, d=13) · PANIC_LITE -130 (n=495, d=27) · DOUBLE_DIP -135 (n=231, d=25) · PANIC_BOUNCE -175 (n=271, d=23) · FRESH_HIGH -222 (n=43, d=16) · TREND_RIDER -226 (n=27, d=11) · DEEP_DIP -236 (n=33, d=20) · PULLBACK_50 -304 (n=35, d=12)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +630 (n=55, d=23) · BOLL_SNAP +358 (n=354, d=38) · TREND_RIDER +328 (n=31, d=17) · DOUBLE_DIP +226 (n=497, d=39) · PANIC_BOUNCE +148 (n=489, d=40) · STORM_DIP +133 (n=671, d=41) · PANIC_LITE +89 (n=897, d=46) · PULLBACK_50 +65 (n=79, d=20) · REVERSAL_3 -35 (n=95, d=21) · RSI2_DIP -88 (n=165, d=24) · FRESH_HIGH -131 (n=36, d=22)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **95** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **86** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **68** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **55** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **48** entry days — **test LIVE (>=15)**
- SHORT_EXT: **24** entry days — **test LIVE (>=15)**
- STORM_DIP: **13** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -300 bps over 55 entry days (row mean +4, n=109) · win rate per entry day 34% (row hit 48%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -108 bps over 81 entry days (row mean +2, n=641) · win rate per entry day 38% (row hit 43%)
- STORM_DIP: per-entry-day mean +151 bps over 13 entry days (row mean +175, n=315) · win rate per entry day 54% (row hit 50%)
- FRESH_HIGH: per-entry-day mean -232 bps over 48 entry days (row mean -198, n=106) · win rate per entry day 35% (row hit 40%)
- SHORT_EXT: per-entry-day mean +303 bps over 24 entry days (row mean +299, n=42) · win rate per entry day 62% (row hit 60%)
- TREND_RIDER: per-entry-day mean -282 bps over 68 entry days (row mean -274, n=172) · win rate per entry day 38% (row hit 40%)
- RSI2_DIP: per-entry-day mean -52 bps over 95 entry days (row mean -70, n=915) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -57 bps over 80 entry days (row mean +82, n=453) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -88 bps over 86 entry days (row mean -77, n=368) · win rate per entry day 48% (row hit 46%)
- Exits on copied/zero-volume bars: **0** of 5589 forward exits tested; 153 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+630 bps, n=55); keep me on a short leash in calm-down (-236). Status: WATCH — positive but not significant.
- PANIC_BOUNCE to the desk: my weather is storm-down (+148 bps, n=489); keep me on a short leash in calm-down (-175). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-130). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+226 bps, n=497); keep me on a short leash in calm-down (-135). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+133 bps, n=671); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in calm-down (-222). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is calm-down (+193 bps, n=10); keep me on a short leash in calm-up (+67). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+328 bps, n=31); keep me on a short leash in calm-up (-700). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-88 bps, n=165); keep me on a short leash in calm-up (-386). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is storm-down (-35 bps, n=95); keep me on a short leash in calm-up (-380). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+358 bps, n=354); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+65 bps, n=79); keep me on a short leash in calm-up (-610). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
