# Arena Roundtable — 2026-12-02

Tape: **calm-down** · session 2026-12-01 · 12 agents · opened 25, closed 32 this session · 81 open · 5353 forward closes all-time

> **This lab is 73% of the desk's scored record (5353 of 7383 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 12 of 81 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 32 closed this session, 5353 all-time. Oldest due row: RSI2_DIP LLY, entered 2026-11-27, hold 3, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+222), REVERSAL_3 (-18), DOUBLE_DIP (-109); cold hands: PULLBACK_50 (-290), TREND_RIDER (-319). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 45% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 81% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -17 bps over 1866 trades (t=-1.28) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +92 (n=306, d=91) · SHORT_EXT +17 (n=152, d=56) · BOLL_SNAP -39 (n=365, d=103) · PANIC_LITE -47 (n=1735, d=124) · PANIC_BOUNCE -61 (n=806, d=107) · DOUBLE_DIP -77 (n=681, d=109) · DEEP_DIP -159 (n=119, d=62) · RSI2_DIP -221 (n=215, d=23) · REVERSAL_3 -281 (n=92, d=19) · PULLBACK_50 -395 (n=81, d=20) · TREND_RIDER -579 (n=57, d=20)
- **calm-down**: BOLL_SNAP +222 (n=127, d=24) · REVERSAL_3 -18 (n=46, d=11) · DOUBLE_DIP -109 (n=248, d=27) · PANIC_LITE -124 (n=514, d=28) · RSI2_DIP -144 (n=99, d=13) · PANIC_BOUNCE -160 (n=291, d=25) · FRESH_HIGH -191 (n=57, d=18) · DEEP_DIP -241 (n=31, d=20) · PULLBACK_50 -290 (n=31, d=11) · TREND_RIDER -319 (n=23, d=10)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +838 (n=45, d=20) · BOLL_SNAP +365 (n=343, d=34) · PANIC_BOUNCE +273 (n=412, d=36) · DOUBLE_DIP +263 (n=417, d=37) · PANIC_LITE +150 (n=793, d=42) · STORM_DIP +149 (n=583, d=38) · PULLBACK_50 +106 (n=49, d=11) · REVERSAL_3 -76 (n=52, d=11) · RSI2_DIP -90 (n=92, d=14) · FRESH_HIGH -154 (n=46, d=22)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **88** entry days — **test LIVE (>=15)**
- PANIC_LITE: **83** entry days — **test LIVE (>=15)**
- PULLBACK_50: **78** entry days — **test LIVE (>=15)**
- PANIC_BOUNCE: **77** entry days — **test LIVE (>=15)**
- REVERSAL_3: **76** entry days — **test LIVE (>=15)**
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
- PANIC_LITE: per-entry-day mean -105 bps over 83 entry days (row mean -120, n=1241) · win rate per entry day 40% (row hit 42%)
- DOUBLE_DIP: per-entry-day mean -110 bps over 76 entry days (row mean +9, n=597) · win rate per entry day 40% (row hit 45%)
- STORM_DIP: per-entry-day mean +324 bps over 8 entry days (row mean +263, n=227) · win rate per entry day 62% (row hit 58%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 21 entry days (row mean +235, n=38) · win rate per entry day 57% (row hit 55%)
- TREND_RIDER: per-entry-day mean -292 bps over 61 entry days (row mean -296, n=159) · win rate per entry day 39% (row hit 41%)
- RSI2_DIP: per-entry-day mean -48 bps over 88 entry days (row mean -73, n=863) · win rate per entry day 39% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 76 entry days (row mean -54, n=486) · win rate per entry day 41% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -71 bps over 75 entry days (row mean +80, n=445) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -75 bps over 78 entry days (row mean -65, n=341) · win rate per entry day 51% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5173 forward exits tested; 180 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+838 bps, n=45); keep me on a short leash in calm-down (-241). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+273 bps, n=412); keep me on a short leash in calm-down (-160). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-124). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+263 bps, n=417); keep me on a short leash in calm-down (-109). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+149 bps, n=583); keep me on a short leash in storm-up (-294). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- FRESH_HIGH to the desk: my weather is storm-up (+954 bps, n=10); keep me on a short leash in calm-down (-191). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is storm-down (+615 bps, n=9); keep me on a short leash in calm-up (+17). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+165 bps, n=16); keep me on a short leash in calm-up (-579). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-90 bps, n=92); keep me on a short leash in calm-up (-221). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-18 bps, n=46); keep me on a short leash in calm-up (-281). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+365 bps, n=343); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+106 bps, n=49); keep me on a short leash in calm-up (-395). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
