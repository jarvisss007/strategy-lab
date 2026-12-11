# Forward-Book Pre-Registration — what would prove us wrong

**Drafted 2026-08-19 by the teacher, under Anupam's standing instruction to build
what is necessary. STATUS: DRAFT — the thresholds below bind once Anupam ratifies
them (one line in this file, dated). Until then they are the desk's stated
intent, written while the answers are unknowable — which is the only time a
falsification contract is honest.**

**STATUS 2026-12-08: §1 and §2 are RATIFIED for the US forward book
(reports/arena_trades.csv), with the 60 entry days counted per family (ARENA-017;
see Ratification at the end). Extended the same night to the India branch's book
against NIFTY (ARENA-019), with its own list. §3 and §4 are still DRAFT. Not one word of §1-§4 was changed.**

## Why this file exists

The forward book will, in a few months, show numbers. Whatever they are, a
motivated reader (including us) will be able to tell a story about them. This
file removes that freedom now: it says in advance what counts as a pass, a fail,
and a non-answer, so October's verdict is read against August's words.

## 1 · When the forward book earns the right to speak

Not before **60 distinct entry days** in a branch's book. Below that, every
statistic is weather. (Today: US 25, India 3.) Rows never count; days do.

## 2 · The pass bar, per family or arm

A family/arm PASSES its forward test only if, at ≥60 entry days:
- day-clustered mean excess vs its benchmark (SPY / NIFTY) is **> 2 × its
  day-clustered standard error**, and
- it survives the carried deflation budget (the US registry's ~35-trial count
  carries over; India extends the sample, never resets the clock), and
- the same number remains positive after 2×COST per round trip.

Anything less at 60+ days → **UNPROVEN stands**. A negative day-clustered mean
at 60+ days → the family is **RETIRED from forward entry** (it keeps trading in
replay as a control, never in the forward book).

## 3 · Overlay verdicts (rotation · regime-exit · stop-only)

Each is judged at its registered **40 sessions** on overlay-NAV minus base-NAV:
- gap > +2 × day-clustered SE → ADOPTED (the base book changes — the only
  mechanism by which any live rule of this desk may ever change);
- gap within ±2 SE → the overlay is DROPPED as unproven complexity;
- gap < −2 SE → dropped, and its registered prediction is marked CONFIRMED.
One down-week favoring stop-only (as 2026-08-19 does) is weather, not verdict.

## 4 · The desk-level expected outcome, stated before the data

The backtest's own verdict predicts the forward book: **excess decays toward
zero as the entry window diversifies beyond the July 2026 dip-recovery tape.**
If the pooled day-clustered excess at 60+ days is indistinguishable from zero,
that is the expected result and will be reported as CONFIRMATION of the
deflation gate — not as failure. If a family passes §2 instead, the desk says
so with equal volume.

## 5 · What no result can do

No forward result, however good, reopens Rule 7 by itself. The Constitution's
live-capital gate (40 journaled sim trades with stops, targets, and sizes) is a
statement about the OPERATOR, not the strategies, and this file cannot touch it.

## Ratification

- [ ] Anupam — date and initial to freeze §1–§4 thresholds: ____________

**2026-12-08 — §1–§2 ratified in chat (not initialled):** Anupam, Tue 2026-12-08
~21:50 PT, his words "Ratify, retire all 8" (council register ARENA-017), answering
"ratify the arena's 60-day rule as written, or retire RSI2_DIP alone?" after the
US forward book showed eight families at 60+ entry days below zero. Recorded by
Claude. What it covers, and only this:
- the US forward book (reports/arena_trades.csv, vs SPY). India's book (vs NIFTY)
  is not covered until he rules on it (asked separately, ARENA-019);
- the 60 entry days are counted PER FAMILY, as the question put it to him and as
  he applied it ("all 8"); §1's "a branch's book" is read as the gate for the
  branch to speak at all, not as a count that would retire a family below 60;
- a family at 60+ entry days with a negative day-clustered mean excess vs SPY is
  RETIRED from forward entry: arena.py opens nothing for it, its open positions run
  to their registered exits, and the backtest replay keeps it as a control. The
  retired list (reports/arena_retired.json) only grows; a family returns only by a
  ruling. Applied on the day to TREND_RIDER, DOUBLE_DIP, PULLBACK_50, PANIC_LITE,
  BOLL_SNAP, RSI2_DIP, PANIC_BOUNCE, REVERSAL_3; the other four are judged when each
  reaches 60.
- NOT covered: §2's second bullet (the carried deflation budget) bears only on a
  PASS, which changes no book, and stays open as README says; §3 and §4 were not
  asked and are not ratified.

**2026-12-08 ~22:15 PT — extended to India (ARENA-019):** Anupam, "Apply to India".
§1–§2 as ratified above now also judge the India branch's forward book against
NIFTY (india-radar/reports/arena_trades.csv), 60 entry days per family, with India's
own retired list (india-radar/reports/arena_retired.json). Retired there on the day:
RSI2_DIP (66 entry days, -37.4 bps per entry day vs NIFTY).

**2026-12-10 — when a family is judged (ARENA-020):** Anupam, "Fixed looks: 60, 120,
180". §2's "at 60+ days" is read as FIXED LOOKS: a family is judged at the first run
at which its closed-row entry days reach 60, then again at 120, 180 and each further
60, and is RETIRED at any look where its day-clustered mean is below zero. Between
looks it is not re-judged. If several entry days close at once and a family passes
more than one look between two runs (59 to 125, say), it is judged once, at the highest
look reached (120), on all its closed days at that run. A family at or above zero at a
look keeps trading; that is
NOT a pass (a pass still needs §2 in full, including the deflation budget that stays
unratified). Applies to the US and India books alike. Ruled out: judging on every run
(the reading as built on 12-08) and a single look at 60. No family was affected
retroactively: on 12-10 no unretired family in either book had reached 60.
