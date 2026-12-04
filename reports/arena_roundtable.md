# Arena Roundtable — 2026-12-04

Tape: **storm-down** · session 2026-12-03 · 12 agents · opened 26, closed 17 this session · 104 open · 5382 forward closes all-time

> **This lab is 72% of the desk's scored record (5382 of 7482 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 37 of 104 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 17 closed this session, 5382 all-time. Oldest due row: TREND_RIDER CVX, entered 2026-11-12, hold 15, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+854), BOLL_SNAP (+360), PANIC_BOUNCE (+273); cold hands: RSI2_DIP (-103), FRESH_HIGH (-169). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 45% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -19 bps over 1876 trades (t=-1.4) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +70 (n=314, d=92) · SHORT_EXT +16 (n=150, d=56) · BOLL_SNAP -39 (n=365, d=103) · PANIC_LITE -47 (n=1735, d=124) · PANIC_BOUNCE -61 (n=806, d=107) · DOUBLE_DIP -77 (n=681, d=109) · DEEP_DIP -158 (n=119, d=62) · RSI2_DIP -231 (n=204, d=21) · REVERSAL_3 -295 (n=86, d=18) · PULLBACK_50 -455 (n=72, d=18) · TREND_RIDER -756 (n=51, d=19)
- **calm-down**: BOLL_SNAP +218 (n=127, d=24) · REVERSAL_3 -22 (n=49, d=12) · DOUBLE_DIP -112 (n=248, d=27) · RSI2_DIP -121 (n=107, d=14) · PANIC_LITE -122 (n=532, d=29) · PANIC_BOUNCE -163 (n=291, d=25) · FRESH_HIGH -193 (n=50, d=18) · DEEP_DIP -228 (n=33, d=21) · PULLBACK_50 -231 (n=38, d=13) · TREND_RIDER -347 (n=28, d=12)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +854 (n=42, d=19) · BOLL_SNAP +360 (n=339, d=33) · PANIC_BOUNCE +273 (n=408, d=35) · DOUBLE_DIP +251 (n=415, d=36) · PANIC_LITE +147 (n=781, d=41) · STORM_DIP +146 (n=577, d=37) · PULLBACK_50 +112 (n=49, d=11) · REVERSAL_3 -78 (n=52, d=11) · RSI2_DIP -103 (n=92, d=14) · FRESH_HIGH -169 (n=46, d=21)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **90** entry days — **test LIVE (>=15)**
- PANIC_LITE: **86** entry days — **test LIVE (>=15)**
- PANIC_BOUNCE: **79** entry days — **test LIVE (>=15)**
- PULLBACK_50: **79** entry days — **test LIVE (>=15)**
- REVERSAL_3: **78** entry days — **test LIVE (>=15)**
- DOUBLE_DIP: **76** entry days — **test LIVE (>=15)**
- BOLL_SNAP: **76** entry days — **test LIVE (>=15)**
- TREND_RIDER: **62** entry days — **test LIVE (>=15)**
- DEEP_DIP: **52** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **45** entry days — **test LIVE (>=15)**
- SHORT_EXT: **21** entry days — **test LIVE (>=15)**
- STORM_DIP: **9** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -373 bps over 52 entry days (row mean -75, n=100) · win rate per entry day 31% (row hit 43%)
- PANIC_BOUNCE: per-entry-day mean -44 bps over 79 entry days (row mean -79, n=756) · win rate per entry day 47% (row hit 46%)
- PANIC_LITE: per-entry-day mean -77 bps over 86 entry days (row mean -117, n=1251) · win rate per entry day 41% (row hit 42%)
- DOUBLE_DIP: per-entry-day mean -102 bps over 76 entry days (row mean +11, n=598) · win rate per entry day 40% (row hit 45%)
- STORM_DIP: per-entry-day mean +273 bps over 9 entry days (row mean +271, n=230) · win rate per entry day 56% (row hit 57%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 21 entry days (row mean +235, n=38) · win rate per entry day 57% (row hit 55%)
- TREND_RIDER: per-entry-day mean -295 bps over 62 entry days (row mean -298, n=161) · win rate per entry day 39% (row hit 41%)
- RSI2_DIP: per-entry-day mean -55 bps over 90 entry days (row mean -74, n=869) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -32 bps over 78 entry days (row mean -54, n=489) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -73 bps over 76 entry days (row mean +79, n=446) · win rate per entry day 43% (row hit 51%)
- PULLBACK_50: per-entry-day mean -78 bps over 79 entry days (row mean -66, n=342) · win rate per entry day 51% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5173 forward exits tested; 209 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+854 bps, n=42); keep me on a short leash in calm-down (-228). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+273 bps, n=408); keep me on a short leash in calm-down (-163). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-122). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+251 bps, n=415); keep me on a short leash in calm-down (-112). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+146 bps, n=577); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+954 bps, n=10); keep me on a short leash in calm-down (-193). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is calm-up (+16 bps, n=150); keep me on a short leash in calm-down (-146). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+375 bps, n=16); keep me on a short leash in calm-up (-756). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-103 bps, n=92); keep me on a short leash in calm-up (-231). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-22 bps, n=49); keep me on a short leash in calm-up (-295). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+360 bps, n=339); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+112 bps, n=49); keep me on a short leash in calm-up (-455). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
