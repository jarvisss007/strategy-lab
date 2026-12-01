# Arena Roundtable — 2026-12-01

Tape: **calm-down** · session 2026-11-30 · 12 agents · opened 24, closed 38 this session · 88 open · 5321 forward closes all-time

> **This lab is 73% of the desk's scored record (5321 of 7339 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 32 of 88 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 38 closed this session, 5321 all-time. Oldest due row: TREND_RIDER TXN, entered 2026-11-09, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+224), REVERSAL_3 (-22), DOUBLE_DIP (-111); cold hands: PULLBACK_50 (-299), TREND_RIDER (-362). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 44% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -17 bps over 1867 trades (t=-1.26) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +96 (n=305, d=91) · SHORT_EXT +17 (n=153, d=56) · BOLL_SNAP -39 (n=365, d=103) · PANIC_LITE -47 (n=1735, d=124) · PANIC_BOUNCE -61 (n=806, d=107) · DOUBLE_DIP -77 (n=681, d=109) · DEEP_DIP -160 (n=115, d=61) · RSI2_DIP -212 (n=221, d=24) · REVERSAL_3 -274 (n=97, d=20) · PULLBACK_50 -392 (n=84, d=21) · TREND_RIDER -485 (n=59, d=21)
- **calm-down**: BOLL_SNAP +224 (n=125, d=23) · REVERSAL_3 -22 (n=45, d=10) · DOUBLE_DIP -111 (n=246, d=26) · PANIC_LITE -124 (n=512, d=27) · PANIC_BOUNCE -160 (n=290, d=24) · RSI2_DIP -162 (n=88, d=12) · FRESH_HIGH -185 (n=55, d=17) · DEEP_DIP -241 (n=31, d=20) · PULLBACK_50 -299 (n=30, d=10) · TREND_RIDER -362 (n=21, d=9)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +830 (n=48, d=21) · BOLL_SNAP +359 (n=349, d=34) · PANIC_BOUNCE +272 (n=414, d=37) · DOUBLE_DIP +259 (n=420, d=38) · STORM_DIP +153 (n=586, d=39) · PANIC_LITE +149 (n=798, d=43) · PULLBACK_50 +104 (n=49, d=11) · REVERSAL_3 -78 (n=52, d=11) · FRESH_HIGH -95 (n=54, d=23) · RSI2_DIP -97 (n=92, d=14)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **87** entry days — **test LIVE (>=15)**
- PANIC_LITE: **83** entry days — **test LIVE (>=15)**
- PANIC_BOUNCE: **77** entry days — **test LIVE (>=15)**
- PULLBACK_50: **77** entry days — **test LIVE (>=15)**
- REVERSAL_3: **76** entry days — **test LIVE (>=15)**
- DOUBLE_DIP: **75** entry days — **test LIVE (>=15)**
- BOLL_SNAP: **75** entry days — **test LIVE (>=15)**
- TREND_RIDER: **60** entry days — **test LIVE (>=15)**
- DEEP_DIP: **52** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **44** entry days — **test LIVE (>=15)**
- SHORT_EXT: **21** entry days — **test LIVE (>=15)**
- STORM_DIP: **7** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -373 bps over 52 entry days (row mean -75, n=100) · win rate per entry day 31% (row hit 43%)
- PANIC_BOUNCE: per-entry-day mean -54 bps over 77 entry days (row mean -80, n=754) · win rate per entry day 47% (row hit 46%)
- PANIC_LITE: per-entry-day mean -105 bps over 83 entry days (row mean -120, n=1241) · win rate per entry day 40% (row hit 42%)
- DOUBLE_DIP: per-entry-day mean -134 bps over 75 entry days (row mean -62, n=573) · win rate per entry day 39% (row hit 42%)
- STORM_DIP: per-entry-day mean +274 bps over 7 entry days (row mean +260, n=225) · win rate per entry day 57% (row hit 57%)
- FRESH_HIGH: per-entry-day mean -209 bps over 44 entry days (row mean -182, n=100) · win rate per entry day 36% (row hit 40%)
- SHORT_EXT: per-entry-day mean +221 bps over 21 entry days (row mean +235, n=38) · win rate per entry day 57% (row hit 55%)
- TREND_RIDER: per-entry-day mean -291 bps over 60 entry days (row mean -295, n=157) · win rate per entry day 40% (row hit 41%)
- RSI2_DIP: per-entry-day mean -57 bps over 87 entry days (row mean -74, n=862) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 76 entry days (row mean -54, n=486) · win rate per entry day 41% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -71 bps over 75 entry days (row mean +80, n=445) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -73 bps over 77 entry days (row mean -65, n=340) · win rate per entry day 52% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5173 forward exits tested; 148 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+830 bps, n=48); keep me on a short leash in calm-down (-241). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+272 bps, n=414); keep me on a short leash in calm-down (-160). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-124). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+259 bps, n=420); keep me on a short leash in calm-down (-111). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+153 bps, n=586); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+954 bps, n=10); keep me on a short leash in calm-down (-185). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is storm-down (+615 bps, n=9); keep me on a short leash in calm-up (+17). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+166 bps, n=16); keep me on a short leash in calm-up (-485). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-97 bps, n=92); keep me on a short leash in calm-up (-212). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-22 bps, n=45); keep me on a short leash in calm-up (-274). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+359 bps, n=349); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+104 bps, n=49); keep me on a short leash in calm-up (-392). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
