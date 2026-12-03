# Arena Roundtable — 2026-12-03

Tape: **calm-down** · session 2026-12-02 · 12 agents · opened 26, closed 12 this session · 95 open · 5365 forward closes all-time

> **This lab is 72% of the desk's scored record (5365 of 7442 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 13 of 95 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 12 closed this session, 5365 all-time. Oldest due row: TREND_RIDER ANET, entered 2026-11-11, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+226), REVERSAL_3 (-30), PANIC_LITE (-106); cold hands: PULLBACK_50 (-269), TREND_RIDER (-331). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -14 bps over 1874 trades (t=-1.08) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +82 (n=310, d=92) · SHORT_EXT +15 (n=150, d=56) · BOLL_SNAP -39 (n=365, d=103) · PANIC_LITE -47 (n=1735, d=124) · PANIC_BOUNCE -61 (n=806, d=107) · DOUBLE_DIP -77 (n=681, d=109) · DEEP_DIP -158 (n=119, d=62) · RSI2_DIP -225 (n=208, d=22) · REVERSAL_3 -286 (n=88, d=18) · PULLBACK_50 -427 (n=76, d=19) · TREND_RIDER -723 (n=55, d=20)
- **calm-down**: BOLL_SNAP +226 (n=128, d=25) · REVERSAL_3 -30 (n=49, d=12) · PANIC_LITE -106 (n=530, d=29) · DOUBLE_DIP -114 (n=248, d=27) · RSI2_DIP -147 (n=99, d=13) · PANIC_BOUNCE -162 (n=291, d=25) · FRESH_HIGH -181 (n=63, d=18) · DEEP_DIP -206 (n=33, d=21) · PULLBACK_50 -269 (n=34, d=12) · TREND_RIDER -331 (n=25, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +926 (n=42, d=19) · BOLL_SNAP +360 (n=339, d=33) · PANIC_BOUNCE +269 (n=406, d=35) · DOUBLE_DIP +256 (n=413, d=36) · STORM_DIP +147 (n=576, d=37) · PANIC_LITE +145 (n=779, d=41) · PULLBACK_50 +90 (n=49, d=11) · REVERSAL_3 -78 (n=52, d=11) · RSI2_DIP -105 (n=92, d=14) · FRESH_HIGH -196 (n=38, d=21)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **89** entry days — **test LIVE (>=15)**
- PANIC_LITE: **84** entry days — **test LIVE (>=15)**
- PULLBACK_50: **78** entry days — **test LIVE (>=15)**
- PANIC_BOUNCE: **77** entry days — **test LIVE (>=15)**
- REVERSAL_3: **77** entry days — **test LIVE (>=15)**
- DOUBLE_DIP: **76** entry days — **test LIVE (>=15)**
- BOLL_SNAP: **75** entry days — **test LIVE (>=15)**
- TREND_RIDER: **61** entry days — **test LIVE (>=15)**
- DEEP_DIP: **52** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **45** entry days — **test LIVE (>=15)**
- SHORT_EXT: **21** entry days — **test LIVE (>=15)**
- STORM_DIP: **8** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -373 bps over 52 entry days (row mean -75, n=100) · win rate per entry day 31% (row hit 43%)
- PANIC_BOUNCE: per-entry-day mean -54 bps over 77 entry days (row mean -80, n=754) · win rate per entry day 47% (row hit 46%)
- PANIC_LITE: per-entry-day mean -106 bps over 84 entry days (row mean -120, n=1248) · win rate per entry day 39% (row hit 41%)
- DOUBLE_DIP: per-entry-day mean -110 bps over 76 entry days (row mean +9, n=597) · win rate per entry day 40% (row hit 45%)
- STORM_DIP: per-entry-day mean +324 bps over 8 entry days (row mean +263, n=227) · win rate per entry day 62% (row hit 58%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 21 entry days (row mean +235, n=38) · win rate per entry day 57% (row hit 55%)
- TREND_RIDER: per-entry-day mean -292 bps over 61 entry days (row mean -296, n=159) · win rate per entry day 39% (row hit 41%)
- RSI2_DIP: per-entry-day mean -49 bps over 89 entry days (row mean -73, n=866) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -30 bps over 77 entry days (row mean -54, n=488) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -71 bps over 75 entry days (row mean +80, n=445) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -75 bps over 78 entry days (row mean -65, n=341) · win rate per entry day 51% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5173 forward exits tested; 192 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+926 bps, n=42); keep me on a short leash in calm-down (-206). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+269 bps, n=406); keep me on a short leash in calm-down (-162). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-106). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+256 bps, n=413); keep me on a short leash in calm-down (-114). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+147 bps, n=576); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+954 bps, n=10); keep me on a short leash in storm-down (-196). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is storm-down (+571 bps, n=8); keep me on a short leash in calm-up (+15). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+369 bps, n=16); keep me on a short leash in calm-up (-723). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-105 bps, n=92); keep me on a short leash in calm-up (-225). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-30 bps, n=49); keep me on a short leash in calm-up (-286). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+360 bps, n=339); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+90 bps, n=49); keep me on a short leash in calm-up (-427). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
