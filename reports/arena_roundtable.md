# Arena Roundtable — 2026-12-09

Tape: **storm-down** · session 2026-12-08 · 12 agents · opened 28, closed 91 this session · 189 open · 5530 forward closes all-time

> **This lab is 72% of the desk's scored record (5530 of 7729 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 67 of 189 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 91 closed this session, 5530 all-time. Oldest due row: DEEP_DIP SPCX, entered 2026-11-24, hold 10, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+545), BOLL_SNAP (+354), DOUBLE_DIP (+244); cold hands: RSI2_DIP (-66), FRESH_HIGH (-248). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -23 bps over 1880 trades (t=-1.7) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +107 (n=302, d=92) · SHORT_EXT +23 (n=149, d=56) · BOLL_SNAP -39 (n=364, d=102) · PANIC_LITE -49 (n=1714, d=123) · PANIC_BOUNCE -67 (n=790, d=106) · DOUBLE_DIP -75 (n=682, d=108) · DEEP_DIP -91 (n=117, d=59) · RSI2_DIP -280 (n=165, d=18) · REVERSAL_3 -309 (n=80, d=15) · PULLBACK_50 -483 (n=69, d=16) · TREND_RIDER -736 (n=48, d=17)
- **calm-down**: BOLL_SNAP +221 (n=130, d=25) · REVERSAL_3 -26 (n=48, d=12) · RSI2_DIP -88 (n=107, d=14) · DOUBLE_DIP -113 (n=248, d=27) · PANIC_LITE -120 (n=534, d=29) · PANIC_BOUNCE -161 (n=291, d=25) · PULLBACK_50 -206 (n=39, d=13) · DEEP_DIP -256 (n=34, d=21) · FRESH_HIGH -287 (n=70, d=18) · TREND_RIDER -359 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +545 (n=50, d=23) · BOLL_SNAP +354 (n=337, d=35) · DOUBLE_DIP +244 (n=461, d=37) · PANIC_BOUNCE +187 (n=448, d=36) · TREND_RIDER +137 (n=20, d=12) · PULLBACK_50 +109 (n=59, d=14) · STORM_DIP +106 (n=612, d=38) · PANIC_LITE +105 (n=813, d=42) · REVERSAL_3 -44 (n=60, d=14) · RSI2_DIP -66 (n=115, d=17) · FRESH_HIGH -248 (n=40, d=21)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **92** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **89** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **78** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **77** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **63** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **53** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **45** entry days — **test LIVE (>=15)**
- SHORT_EXT: **22** entry days — **test LIVE (>=15)**
- STORM_DIP: **9** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -350 bps over 53 entry days (row mean -15, n=107) · win rate per entry day 32% (row hit 47%)
- PANIC_BOUNCE: per-entry-day mean -47 bps over 81 entry days (row mean -96, n=796) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -84 bps over 89 entry days (row mean -128, n=1308) · win rate per entry day 39% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -103 bps over 78 entry days (row mean +10, n=601) · win rate per entry day 40% (row hit 45%)
- STORM_DIP: per-entry-day mean +273 bps over 9 entry days (row mean +271, n=230) · win rate per entry day 56% (row hit 57%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 22 entry days (row mean +234, n=39) · win rate per entry day 59% (row hit 56%)
- TREND_RIDER: per-entry-day mean -296 bps over 63 entry days (row mean -299, n=163) · win rate per entry day 38% (row hit 40%)
- RSI2_DIP: per-entry-day mean -48 bps over 92 entry days (row mean -68, n=889) · win rate per entry day 39% (row hit 44%)
- REVERSAL_3: per-entry-day mean -29 bps over 80 entry days (row mean -52, n=497) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -75 bps over 77 entry days (row mean +78, n=448) · win rate per entry day 43% (row hit 51%)
- PULLBACK_50: per-entry-day mean -79 bps over 81 entry days (row mean -66, n=350) · win rate per entry day 49% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5334 forward exits tested; 196 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+545 bps, n=50); keep me on a short leash in calm-down (-256). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+187 bps, n=448); keep me on a short leash in calm-down (-161). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-120). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+244 bps, n=461); keep me on a short leash in calm-down (-113). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+106 bps, n=612); keep me on a short leash in storm-up (-294). Status: WATCH — positive but not significant.
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in calm-down (-287). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is calm-up (+23 bps, n=149); keep me on a short leash in calm-down (-89). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+137 bps, n=20); keep me on a short leash in calm-up (-736). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is storm-down (-66 bps, n=115); keep me on a short leash in calm-up (-280). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-26 bps, n=48); keep me on a short leash in calm-up (-309). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+354 bps, n=337); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+109 bps, n=59); keep me on a short leash in calm-up (-483). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
