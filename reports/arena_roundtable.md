# Arena Roundtable — 2026-12-23

Tape: **calm-down** · session 2026-12-21 · 12 agents · opened 0, closed 10 this session · 19 open · 5767 forward closes all-time

> **This lab is 70% of the desk's scored record (5767 of 8228 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 0 of 19 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 10 closed this session, 5767 all-time. No due rows on the book. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+229), REVERSAL_3 (-31), RSI2_DIP (-54); cold hands: DEEP_DIP (-236), PULLBACK_50 (-322). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 45% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -26 bps over 1849 trades (t=-1.92) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +124 (n=305, d=91) · SHORT_EXT +37 (n=141, d=56) · BOLL_SNAP -39 (n=362, d=101) · PANIC_LITE -49 (n=1687, d=121) · PANIC_BOUNCE -66 (n=782, d=105) · DOUBLE_DIP -78 (n=677, d=106) · DEEP_DIP -140 (n=112, d=60) · REVERSAL_3 -467 (n=50, d=6) · RSI2_DIP -557 (n=79, d=9) · PULLBACK_50 -693 (n=39, d=7) · TREND_RIDER -716 (n=26, d=8)
- **calm-down**: BOLL_SNAP +229 (n=124, d=24) · REVERSAL_3 -31 (n=42, d=13) · RSI2_DIP -54 (n=112, d=16) · TREND_RIDER -106 (n=30, d=12) · DOUBLE_DIP -138 (n=233, d=26) · PANIC_LITE -144 (n=507, d=29) · PANIC_BOUNCE -177 (n=274, d=25) · FRESH_HIGH -207 (n=45, d=17) · DEEP_DIP -236 (n=33, d=20) · PULLBACK_50 -322 (n=36, d=12)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +601 (n=54, d=23) · BOLL_SNAP +365 (n=316, d=35) · TREND_RIDER +293 (n=32, d=17) · DOUBLE_DIP +201 (n=459, d=37) · PANIC_BOUNCE +137 (n=461, d=38) · STORM_DIP +120 (n=629, d=39) · PULLBACK_50 +91 (n=79, d=20) · PANIC_LITE +80 (n=829, d=43) · REVERSAL_3 -33 (n=95, d=21) · RSI2_DIP -78 (n=165, d=24) · FRESH_HIGH -86 (n=34, d=20)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **95** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **86** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **71** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **56** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **50** entry days — **test LIVE (>=15)**
- SHORT_EXT: **24** entry days — **test LIVE (>=15)**
- STORM_DIP: **16** entry days — **test LIVE (>=15)**

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -285 bps over 56 entry days (row mean +31, n=115) · win rate per entry day 36% (row hit 50%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -108 bps over 81 entry days (row mean +2, n=641) · win rate per entry day 38% (row hit 43%)
- STORM_DIP: per-entry-day mean +230 bps over 16 entry days (row mean +193, n=325) · win rate per entry day 56% (row hit 51%)
- FRESH_HIGH: per-entry-day mean -231 bps over 50 entry days (row mean -198, n=108) · win rate per entry day 36% (row hit 40%)
- SHORT_EXT: per-entry-day mean +303 bps over 24 entry days (row mean +299, n=42) · win rate per entry day 62% (row hit 60%)
- TREND_RIDER: per-entry-day mean -253 bps over 71 entry days (row mean -253, n=179) · win rate per entry day 39% (row hit 40%)
- RSI2_DIP: per-entry-day mean -52 bps over 95 entry days (row mean -70, n=915) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -57 bps over 80 entry days (row mean +82, n=453) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -88 bps over 86 entry days (row mean -77, n=368) · win rate per entry day 48% (row hit 46%)
- Exits on copied/zero-volume bars: **0** of 0 forward exits tested; 5767 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+601 bps, n=54); keep me on a short leash in calm-down (-236). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-up (+137 bps, n=67); keep me on a short leash in calm-down (-177). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-144). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+201 bps, n=459); keep me on a short leash in calm-down (-138). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+120 bps, n=629); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in calm-down (-207). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is calm-down (+157 bps, n=11); keep me on a short leash in calm-up (+37). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+293 bps, n=32); keep me on a short leash in calm-up (-716). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (-54 bps, n=112); keep me on a short leash in calm-up (-557). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-31 bps, n=42); keep me on a short leash in calm-up (-467). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+365 bps, n=316); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+91 bps, n=79); keep me on a short leash in calm-up (-693). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
