# Arena Roundtable — 2026-12-04

Tape: **storm-down** · session 2026-12-04 · 12 agents · opened 137, closed 37 this session · 204 open · 5419 forward closes all-time

> **This lab is 72% of the desk's scored record (5382 of 7483 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 0 of 204 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 37 closed this session, 5419 all-time. No due rows on the book. This pass ran outside market hours, so every due row was eligible to close.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+677), BOLL_SNAP (+360), PANIC_BOUNCE (+276); cold hands: RSI2_DIP (-103), FRESH_HIGH (-213). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -19 bps over 1874 trades (t=-1.4) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +62 (n=320, d=92) · SHORT_EXT +19 (n=149, d=56) · BOLL_SNAP -39 (n=365, d=103) · PANIC_LITE -47 (n=1735, d=124) · PANIC_BOUNCE -61 (n=806, d=107) · DEEP_DIP -76 (n=118, d=60) · DOUBLE_DIP -77 (n=681, d=109) · RSI2_DIP -247 (n=191, d=21) · REVERSAL_3 -311 (n=83, d=17) · PULLBACK_50 -459 (n=71, d=17) · TREND_RIDER -749 (n=51, d=19)
- **calm-down**: BOLL_SNAP +217 (n=127, d=24) · REVERSAL_3 -25 (n=49, d=12) · DOUBLE_DIP -113 (n=248, d=27) · RSI2_DIP -120 (n=108, d=14) · PANIC_LITE -123 (n=532, d=29) · PANIC_BOUNCE -164 (n=291, d=25) · FRESH_HIGH -209 (n=52, d=18) · DEEP_DIP -233 (n=32, d=21) · PULLBACK_50 -237 (n=39, d=13) · TREND_RIDER -365 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +677 (n=47, d=22) · BOLL_SNAP +360 (n=339, d=33) · PANIC_BOUNCE +276 (n=405, d=34) · DOUBLE_DIP +254 (n=413, d=35) · STORM_DIP +150 (n=574, d=36) · PANIC_LITE +150 (n=776, d=40) · PULLBACK_50 +108 (n=49, d=11) · REVERSAL_3 -78 (n=52, d=11) · RSI2_DIP -103 (n=92, d=14) · FRESH_HIGH -213 (n=38, d=20)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **91** entry days — **test LIVE (>=15)**
- PANIC_LITE: **87** entry days — **test LIVE (>=15)**
- PANIC_BOUNCE: **79** entry days — **test LIVE (>=15)**
- REVERSAL_3: **79** entry days — **test LIVE (>=15)**
- PULLBACK_50: **79** entry days — **test LIVE (>=15)**
- DOUBLE_DIP: **77** entry days — **test LIVE (>=15)**
- BOLL_SNAP: **77** entry days — **test LIVE (>=15)**
- TREND_RIDER: **63** entry days — **test LIVE (>=15)**
- DEEP_DIP: **52** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **45** entry days — **test LIVE (>=15)**
- SHORT_EXT: **21** entry days — **test LIVE (>=15)**
- STORM_DIP: **9** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -373 bps over 52 entry days (row mean -75, n=100) · win rate per entry day 31% (row hit 43%)
- PANIC_BOUNCE: per-entry-day mean -44 bps over 79 entry days (row mean -79, n=756) · win rate per entry day 47% (row hit 46%)
- PANIC_LITE: per-entry-day mean -80 bps over 87 entry days (row mean -120, n=1268) · win rate per entry day 40% (row hit 41%)
- DOUBLE_DIP: per-entry-day mean -106 bps over 77 entry days (row mean +10, n=600) · win rate per entry day 39% (row hit 44%)
- STORM_DIP: per-entry-day mean +273 bps over 9 entry days (row mean +271, n=230) · win rate per entry day 56% (row hit 57%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 21 entry days (row mean +235, n=38) · win rate per entry day 57% (row hit 55%)
- TREND_RIDER: per-entry-day mean -296 bps over 63 entry days (row mean -299, n=163) · win rate per entry day 38% (row hit 40%)
- RSI2_DIP: per-entry-day mean -54 bps over 91 entry days (row mean -73, n=880) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -32 bps over 79 entry days (row mean -54, n=492) · win rate per entry day 39% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -75 bps over 77 entry days (row mean +78, n=448) · win rate per entry day 43% (row hit 51%)
- PULLBACK_50: per-entry-day mean -78 bps over 79 entry days (row mean -66, n=342) · win rate per entry day 51% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5173 forward exits tested; 246 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+677 bps, n=47); keep me on a short leash in calm-down (-233). Status: WATCH — positive but not significant.
- PANIC_BOUNCE to the desk: my weather is storm-down (+276 bps, n=405); keep me on a short leash in calm-down (-164). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-123). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+254 bps, n=413); keep me on a short leash in calm-down (-113). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+150 bps, n=574); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+954 bps, n=10); keep me on a short leash in storm-down (-213). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is calm-up (+19 bps, n=149); keep me on a short leash in calm-down (-125). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+331 bps, n=16); keep me on a short leash in calm-up (-749). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-103 bps, n=92); keep me on a short leash in calm-up (-247). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-25 bps, n=49); keep me on a short leash in calm-up (-311). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+360 bps, n=339); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+108 bps, n=49); keep me on a short leash in calm-up (-459). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
