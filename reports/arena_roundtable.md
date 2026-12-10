# Arena Roundtable — 2026-12-10

Tape: **storm-down** · session 2026-12-09 · 12 agents · opened 7, closed 67 this session · 129 open · 5597 forward closes all-time

> **This lab is 71% of the desk's scored record (5597 of 7828 scored rows in the Calibration Observatory).** Any pooled desk statistic is therefore mostly a statement about the Arena, not about the desk. Read the other labs' standings on their own n.

**Drain (ARENA-003).** 66 of 129 open rows read `days_left <= 0`; 0 of those are PAST due (negative). 67 closed this session, 5597 all-time. Oldest due row: FRESH_HIGH PG, entered 2026-11-25, hold 10, days_left 0. Exits are suppressed during market hours by the fill-integrity gate, so a due row right now is waiting for the next non-intraday pass, not stuck.

- Tape today: STORM-DOWN. Our pooled record in this weather — hot hands: DEEP_DIP (+507), BOLL_SNAP (+352), DOUBLE_DIP (+216); cold hands: RSI2_DIP (-105), FRESH_HIGH (-313). (History, not prophecy.)
- FRESH_HIGH and SHORT_EXT enter on the same bar 46% of the time — one trade, two directions. The pooled ledger says the long side wins that argument; the skeptic keeps paying for the lesson.
- PANIC_LITE contains 80% of PANIC_BOUNCE's entries; stripped to the −3%…−5% band alone (PANIC_LITE entries too shallow for PANIC_BOUNCE), it still earned -24 bps over 1880 trades (t=-1.78) — the bounce is not only in the extreme tail.
- Desk rule we all share: reading each other's regime stats and gating ourselves in hindsight is selection bias — STORM_DIP is the only pre-registered regime gate; any new gate goes to REGISTRY.md with a thesis BEFORE it trades.

## Playbook by regime (avg bps/trade, n>=20)

_Read n_events, not n: `n` counts rows, `d` counts the distinct entry DAYS behind them. Rows on one day share a regime and are one observation, not many (Firm Brain #4)._

- **calm-up**: FRESH_HIGH +65 (n=316, d=93) · SHORT_EXT +30 (n=150, d=56) · BOLL_SNAP -39 (n=364, d=102) · PANIC_LITE -49 (n=1714, d=123) · PANIC_BOUNCE -67 (n=790, d=106) · DOUBLE_DIP -75 (n=682, d=108) · DEEP_DIP -100 (n=117, d=61) · RSI2_DIP -282 (n=160, d=16) · REVERSAL_3 -310 (n=78, d=14) · PULLBACK_50 -522 (n=66, d=15) · TREND_RIDER -725 (n=47, d=16)
- **calm-down**: BOLL_SNAP +217 (n=127, d=24) · REVERSAL_3 -26 (n=48, d=12) · RSI2_DIP -88 (n=107, d=14) · PANIC_LITE -125 (n=528, d=28) · DOUBLE_DIP -125 (n=244, d=26) · PANIC_BOUNCE -161 (n=290, d=24) · FRESH_HIGH -218 (n=51, d=17) · PULLBACK_50 -227 (n=40, d=13) · DEEP_DIP -274 (n=35, d=21) · TREND_RIDER -457 (n=27, d=11)
- **storm-up**: PANIC_LITE +169 (n=97, d=3) · PANIC_BOUNCE +137 (n=67, d=3) · DOUBLE_DIP +130 (n=52, d=3) · BOLL_SNAP -43 (n=22, d=3) · STORM_DIP -294 (n=87, d=3)
- **storm-down**: DEEP_DIP +507 (n=50, d=22) · BOLL_SNAP +352 (n=337, d=35) · DOUBLE_DIP +216 (n=461, d=37) · PANIC_BOUNCE +184 (n=449, d=37) · STORM_DIP +106 (n=613, d=39) · PANIC_LITE +104 (n=819, d=43) · PULLBACK_50 +78 (n=60, d=15) · TREND_RIDER -52 (n=23, d=13) · REVERSAL_3 -58 (n=65, d=15) · RSI2_DIP -105 (n=119, d=18) · FRESH_HIGH -313 (n=42, d=21)

## Forward entry days per strategy (coach's 15-day retirement test)

Entry DAYS, not trades — same-day entries share one regime and are one observation. The coach's standing test fires at 15.

- RSI2_DIP: **93** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_LITE: **90** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PANIC_BOUNCE: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- PULLBACK_50: **82** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- REVERSAL_3: **81** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DOUBLE_DIP: **79** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- BOLL_SNAP: **78** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- TREND_RIDER: **63** entry days — **test LIVE (>=15)** — **RETIRED from forward entry 2026-12-08** (PRE_REGISTRATION §2, ARENA-017)
- DEEP_DIP: **54** entry days — **test LIVE (>=15)**
- FRESH_HIGH: **45** entry days — **test LIVE (>=15)**
- SHORT_EXT: **22** entry days — **test LIVE (>=15)**
- STORM_DIP: **10** entry days

## One vote per entry day: council S17 / S18 / S20 (forward book)

_Rows that share an entry date share one tape (Firm Brain #4). S17: each entry day's mean counts once, however many rows it opened. S20: the share of entry days that made money, beside the row hit rate. S18: forward exits priced on a copied or zero-volume bar (open = close = the prior close, or no volume: a carry-forward print, Firm Brain #18)._

- DEEP_DIP: per-entry-day mean -326 bps over 54 entry days (row mean -6, n=108) · win rate per entry day 33% (row hit 47%)
- PANIC_BOUNCE: per-entry-day mean -49 bps over 82 entry days (row mean -97, n=798) · win rate per entry day 46% (row hit 45%)
- PANIC_LITE: per-entry-day mean -82 bps over 90 entry days (row mean -127, n=1312) · win rate per entry day 40% (row hit 40%)
- DOUBLE_DIP: per-entry-day mean -103 bps over 79 entry days (row mean +9, n=605) · win rate per entry day 39% (row hit 45%)
- STORM_DIP: per-entry-day mean +246 bps over 10 entry days (row mean +232, n=270) · win rate per entry day 60% (row hit 53%)
- FRESH_HIGH: per-entry-day mean -214 bps over 45 entry days (row mean -187, n=102) · win rate per entry day 36% (row hit 39%)
- SHORT_EXT: per-entry-day mean +221 bps over 22 entry days (row mean +234, n=39) · win rate per entry day 59% (row hit 56%)
- TREND_RIDER: per-entry-day mean -296 bps over 63 entry days (row mean -299, n=163) · win rate per entry day 38% (row hit 40%)
- RSI2_DIP: per-entry-day mean -49 bps over 93 entry days (row mean -68, n=896) · win rate per entry day 39% (row hit 44%)
- REVERSAL_3: per-entry-day mean -27 bps over 81 entry days (row mean -50, n=500) · win rate per entry day 41% (row hit 44%)
- BOLL_SNAP: per-entry-day mean -69 bps over 78 entry days (row mean +80, n=451) · win rate per entry day 44% (row hit 51%)
- PULLBACK_50: per-entry-day mean -77 bps over 82 entry days (row mean -65, n=353) · win rate per entry day 50% (row hit 47%)
- Exits on copied/zero-volume bars: **0** of 5334 forward exits tested; 263 exit(s) have no bar in data/open, close and volume.csv to test, counted untested, not clean

## Notes to the desk

- DEEP_DIP to the desk: my weather is storm-down (+507 bps, n=50); keep me on a short leash in calm-down (-274). Status: DEAD — loses to costs/SPY.
- PANIC_BOUNCE to the desk: my weather is storm-down (+184 bps, n=449); keep me on a short leash in calm-down (-161). Status: DEAD — loses to costs/SPY.
- PANIC_LITE to the desk: my weather is storm-up (+169 bps, n=97); keep me on a short leash in calm-down (-125). Status: DEAD — loses to costs/SPY.
- DOUBLE_DIP to the desk: my weather is storm-down (+216 bps, n=461); keep me on a short leash in calm-down (-125). Status: DEAD — loses to costs/SPY.
- STORM_DIP to the desk: my weather is storm-down (+106 bps, n=613); keep me on a short leash in storm-up (-294). Status: WATCH — positive but not significant.
- FRESH_HIGH to the desk: my weather is storm-up (+809 bps, n=11); keep me on a short leash in storm-down (-313). Status: DEAD — loses to costs/SPY.
- SHORT_EXT to the desk: my weather is storm-down (+537 bps, n=8); keep me on a short leash in calm-down (-2). Status: WATCH — positive but not significant.
- TREND_RIDER to the desk: my weather is storm-down (-52 bps, n=23); keep me on a short leash in calm-up (-725). Status: DEAD — loses to costs/SPY.
- RSI2_DIP to the desk: my weather is calm-down (-88 bps, n=107); keep me on a short leash in calm-up (-282). Status: DEAD — loses to costs/SPY.
- REVERSAL_3 to the desk: my weather is calm-down (-26 bps, n=48); keep me on a short leash in calm-up (-310). Status: DEAD — loses to costs/SPY.
- BOLL_SNAP to the desk: my weather is storm-down (+352 bps, n=337); keep me on a short leash in storm-up (-43). Status: UNPROVEN — FAILED the deflation gate 2026-08-08 (DSR 0.233, PBO 0.474).
- PULLBACK_50 to the desk: my weather is storm-down (+78 bps, n=60); keep me on a short leash in calm-up (-522). Status: DEAD — loses to costs/SPY.

Calibration experiment, not advice. Forward book + deflation gate decide; the replay only suggests.
