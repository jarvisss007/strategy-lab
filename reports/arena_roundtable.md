# Arena Roundtable — 2026-12-30

Tape: **calm-down** · session 2026-12-29 · 12 agents · opened 7, closed 4 this session · 18 open · 5780 forward closes all-time

> **This lab is 69% of the desk's scored record (5780 of 8341 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 0 of 18 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 4 closed this session, 5780 all-time. No due rows on the book. This pass ran outside market hours, so every due row was eligible to close.

- Tape today: CALM-DOWN. Our pooled record in this weather — hot hands: BOLL_SNAP (+230), RSI2_DIP (+6), REVERSAL_3 (+6); cold hands: PULLBACK_50 (-274), DEEP_DIP (-287). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 45% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -27 bps over 1825 trades (t=-1.96) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +112 (n=309, d=93) · SHORT_EXT +32 (n=142, d=57) · BOLL_SNAP -39 (n=362, d=101) · PANIC_LITE -48 (n=1706, d=122) · PANIC_BOUNCE -66 (n=786, d=106) · DOUBLE_DIP -78 (n=677, d=106) · DEEP_DIP -138 (n=114, d=62) · RSI2_DIP -292 (n=33, d=6) · TREND_RIDER -781 (n=21, d=6)
- **calm-down**: BOLL_SNAP +230 (n=124, d=24) · RSI2_DIP +6 (n=131, d=18) · REVERSAL_3 +6 (n=52, d=13) · TREND_RIDER -69 (n=35, d=14) · DOUBLE_DIP -120 (n=258, d=28) · PANIC_LITE -126 (n=543, d=31) · PANIC_BOUNCE -156 (n=300, d=26) · FRESH_HIGH -190 (n=46, d=18) · PULLBACK_50 -274 (n=38, d=12) · DEEP_DIP -287 (n=34, d=21)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +655 (n=52, d=20) · BOLL_SNAP +399 (n=286, d=31) · TREND_RIDER +296 (n=34, d=18) · DOUBLE_DIP +212 (n=435, d=33) · PANIC_BOUNCE +138 (n=438, d=34) · STORM_DIP +109 (n=583, d=35) · PULLBACK_50 +87 (n=79, d=20) · PANIC_LITE +77 (n=753, d=39) · REVERSAL_3 -33 (n=95, d=21) · RSI2_DIP -78 (n=165, d=24) · FRESH_HIGH -129 (n=29, d=17)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **95** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **91** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **86** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **83** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **80** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **75** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **59** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **50** entry days — **test LIVE (>=15)**
- SHORT_EXT: **25** entry days — **test LIVE (>=15)**
- STORM_DIP: **16** entry days — **test LIVE (>=15)**

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -244 bps over 59 entry days (row mean +57, n=120) · win rate per entry day 37% (row hit 51%)
- PANIC_BOUNCE: per-entry-day mean -48 bps over 83 entry days (row mean -96, n=801) · win rate per entry day 47% (row hit 45%)
- PANIC_LITE: per-entry-day mean -83 bps over 91 entry days (row mean -127, n=1319) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -108 bps over 81 entry days (row mean +2, n=641) · win rate per entry day 38% (row hit 43%)
- STORM_DIP: per-entry-day mean +230 bps over 16 entry days (row mean +193, n=325) · win rate per entry day 56% (row hit 51%)
- FRESH_HIGH: per-entry-day mean -231 bps over 50 entry days (row mean -198, n=108) · win rate per entry day 36% (row hit 40%)
- SHORT_EXT: per-entry-day mean +280 bps over 25 entry days (row mean +285, n=43) · win rate per entry day 60% (row hit 58%)
- TREND_RIDER: per-entry-day mean -217 bps over 75 entry days (row mean -223, n=186) · win rate per entry day 41% (row hit 40%)
- RSI2_DIP: per-entry-day mean -52 bps over 95 entry days (row mean -70, n=915) · win rate per entry day 38% (row hit 43%)
- REVERSAL_3: per-entry-day mean -28 bps over 82 entry days (row mean -51, n=501) · win rate per entry day 40% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -57 bps over 80 entry days (row mean +82, n=453) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -88 bps over 86 entry days (row mean -77, n=368) · win rate per entry day 48% (row hit 46%)
- Exits on copied/zero-volume bars: **0** of 5688 forward exits tested; 92 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+655 bps, n=52); keep me on a short leash in calm-down (-287). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+138 bps, n=438); keep me on a short leash in calm-down (-156). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-126). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+212 bps, n=435); keep me on a short leash in calm-down (-120). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+109 bps, n=583); keep me on a short leash in storm-up (-294). Status: WATCH — positive but not significant.
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in calm-down (-190). Status: WATCH — positive but not significant.
- SHORT_EXT to the desk: my weather is calm-down (+150 bps, n=11); keep me on a short leash in calm-up (+32). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (+296 bps, n=34); keep me on a short leash in calm-up (-781). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (+6 bps, n=131); keep me on a short leash in calm-up (-292). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (+6 bps, n=52); keep me on a short leash in calm-up (-128). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+399 bps, n=286); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+87 bps, n=79); keep me on a short leash in calm-up (-830). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
