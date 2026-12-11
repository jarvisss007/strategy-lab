"""ARENA-017 (ruled by Anupam 2026-12-08, "Ratify, retire all 8"): PRE_REGISTRATION §1-§2 are ratified.

A family whose forward book reaches 60 distinct entry days with a NEGATIVE day-clustered mean excess vs SPY is RETIRED
from forward entry. Applied on the day of the ruling to the eight families that met it; the other four are judged by the
same rule when each reaches 60 entry days.

What these pin:
  * the rule itself: 60 days and a mean below zero retire; 59 days, or a mean at or above zero, do not; rows with no
    SPY leg carry no reading; one vote per entry day, however many rows the day opened;
  * the list only grows: a retired family is never returned again and nothing un-retires it;
  * a retired family opens nothing in the forward book; the others still open, under the old held / MAX_OPEN limits;
  * the retired list on disk holds the eight he ruled on, each meeting the rule on the book as it stood 2026-12-08;
  * the backtest replay is untouched: every family still has its rule (the control the pre-registration keeps);
  * an unreadable list stops every forward entry (it is never read as "nobody retired"); a lost list keeps the eight;
  * main() reads the list before the entry loop and every entry goes through may_open(retired);
  * a full main() run on a copy of the books opens nothing for a retired family (skipped inside the intraday window,
    where main() opens nothing at all, or without the Mac's radar.json).
ARENA-020 (2026-12-10): retire_due now takes a REQUIRED looks table; these one-off readings pass a fresh {}.
Run: /opt/anaconda3/bin/python -m pytest -q tests/test_arena017_retirement.py
"""
import ast
import csv
import inspect
import json
import os
import shutil
import sys
import textwrap

import pytest

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, LAB)
import arena

RULED = {"TREND_RIDER", "PANIC_LITE", "DOUBLE_DIP", "PULLBACK_50", "BOLL_SNAP", "RSI2_DIP", "REVERSAL_3", "PANIC_BOUNCE"}


def book(strategy, days, excess, per_day=1, first="2026-01-01"):
    import datetime as d
    d0 = d.date.fromisoformat(first)
    return [{"strategy": strategy, "entry_date": (d0 + d.timedelta(days=i)).isoformat(), "excess": excess}
            for i in range(days) for _ in range(per_day)]


def test_01_sixty_days_below_zero_retires_and_fifty_nine_does_not():
    assert arena.RETIRE_MIN_DAYS == 60
    due = arena.retire_due(book("RSI2_DIP", 60, "-0.001"), {}, "2026-12-08", looks={})
    assert set(due) == {"RSI2_DIP"} and due["RSI2_DIP"]["entry_days"] == 60 and due["RSI2_DIP"]["mean_excess_bps"] == -10.0
    assert arena.retire_due(book("RSI2_DIP", 59, "-0.001"), {}, "2026-12-08", looks={}) == {}


def test_02_a_mean_at_or_above_zero_is_not_retired():
    assert arena.retire_due(book("RSI2_DIP", 80, "0.0"), {}, "2026-12-08", looks={}) == {}
    assert arena.retire_due(book("RSI2_DIP", 80, "0.002"), {}, "2026-12-08", looks={}) == {}


def test_03_one_vote_per_entry_day_and_rows_without_a_spy_leg_carry_no_reading():
    rows = book("BOLL_SNAP", 60, "0.001")                                  # 60 days at +10 bps
    rows += [{"strategy": "BOLL_SNAP", "entry_date": "2026-01-01", "excess": "-0.05"}] * 30   # one bad day, 30 rows
    k, m, _ = arena.day_clustered_excess(rows)
    assert k == 60 and m > 0, "30 rows on one day are one vote, not 30"
    assert arena.retire_due(rows, {}, "x", looks={}) == {}
    blank = book("BOLL_SNAP", 70, "")                                      # no SPY leg anywhere: no reading, no days
    assert arena.day_clustered_excess(blank) == (0, None, None) and arena.retire_due(blank, {}, "x", looks={}) == {}


def test_04_the_list_only_grows():
    rows = book("RSI2_DIP", 90, "-0.001") + book("DEEP_DIP", 90, "-0.001")
    already = {"RSI2_DIP": {"retired_on": "2026-12-08"}}
    due = arena.retire_due(rows, already, "2027-01-04", looks={})
    assert set(due) == {"DEEP_DIP"}, "a retired family is never returned again"
    assert arena.retire_due(book("RSI2_DIP", 90, "0.01"), already, "2027-01-04", looks={}) == {}
    assert "RSI2_DIP" in already, "nothing in retire_due removes a family"


def test_05_a_retired_family_opens_nothing_and_the_others_keep_their_old_limits():
    retired = {"RSI2_DIP": {}}
    assert not arena.may_open("RSI2_DIP", "AAPL", set(), {}, retired)
    assert arena.may_open("DEEP_DIP", "AAPL", set(), {}, retired)
    assert not arena.may_open("DEEP_DIP", "AAPL", {("DEEP_DIP", "AAPL")}, {}, retired)
    assert not arena.may_open("DEEP_DIP", "MSFT", set(), {"DEEP_DIP": arena.MAX_OPEN}, retired)
    assert arena.may_open("DEEP_DIP", "MSFT", set(), {"DEEP_DIP": arena.MAX_OPEN - 1}, {})


def test_06_the_list_on_disk_holds_the_eight_he_ruled_on_each_meeting_the_rule_as_of_the_ruling():
    doc = json.load(open(arena.RETIRED_F))
    assert set(doc["retired"]) >= RULED, "the eight ruled 2026-12-08 stay retired (append-only)"
    for k in RULED:
        assert doc["retired"][k]["retired_on"] == "2026-12-08" and "ARENA-017" in doc["retired"][k]["by"], k
    rows = [r for r in csv.DictReader(open(arena.TRADES_F)) if not arena.is_void(r) and r["exit_date"] <= "2026-12-08"]
    assert set(arena.retire_due(rows, {}, "2026-12-08", looks={})) == RULED, "the rule, run on the book as it stood, retires these eight"


def test_07_the_replay_keeps_every_family_as_a_control():
    assert RULED <= set(arena.STRATS), "a retired family keeps its rule; only forward entry stops"
    assert "retired" not in inspect.signature(arena.signals_at).parameters, "signals_at (replay, India, the resolver) is unchanged"


def test_08_a_lost_list_keeps_the_eight_and_a_damaged_one_raises(tmp_path, monkeypatch):
    monkeypatch.setattr(arena, "RETIRED_F", str(tmp_path / "arena_retired.json"))
    assert set(arena.load_retired()) == RULED == set(arena.RULED_RETIRED), "no file: the eight he ruled stay retired"
    (tmp_path / "arena_retired.json").write_text(json.dumps({"retired": {"DEEP_DIP": {"retired_on": "2027-01-04"}}}))
    assert set(arena.load_retired()) == RULED | {"DEEP_DIP"}
    for bad in ("{not json", json.dumps([1, 2]), json.dumps({"retired": None})):
        (tmp_path / "arena_retired.json").write_text(bad)
        with pytest.raises(Exception):
            arena.load_retired()


def test_09_main_reads_the_list_before_the_entry_loop_and_every_entry_goes_through_may_open():
    tree = ast.parse(textwrap.dedent(inspect.getsource(arena.main)))
    loads = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "load_retired"]
    loops = [n for n in ast.walk(tree) if isinstance(n, ast.For) and isinstance(n.iter, ast.Call)
             and getattr(n.iter.func, "id", "") == "signals_at" and getattr(n.target, "id", "") == "s"]
    gates = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "may_open"]
    entry_loops = [l for l in loops if any(isinstance(m, ast.Call) and getattr(m.func, "id", "") == "may_open" for m in ast.walk(l))]
    assert len(loads) == 1 and len(entry_loops) == 1 and len(gates) == 1
    assert loads[0] < entry_loops[0].lineno
    assert isinstance(gates[0].args[-1], ast.Name) and gates[0].args[-1].id == "retired"
    appends = [n for n in ast.walk(entry_loops[0]) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "append"]
    assert appends and all(a.lineno > gates[0].lineno for a in appends), "nothing is opened ahead of the gate"


def _intraday_now():
    import datetime as _dt
    from zoneinfo import ZoneInfo
    n = _dt.datetime.now(ZoneInfo("America/Los_Angeles"))
    return n.weekday() < 5 and (6, 30) <= (n.hour, n.minute) < (13, 5)


@pytest.mark.parametrize("damaged", [False, True])
def test_10_a_full_run_on_a_copy_of_the_books_opens_nothing_for_a_retired_family(tmp_path, monkeypatch, damaged):
    if not os.path.exists(arena.RADAR) or not os.path.exists(arena.STATE_F):
        pytest.skip("needs the Mac estate: stock-radar/data/radar.json and the arena's own books")
    if _intraday_now():
        pytest.skip("inside 06:30-13:05 PT on a weekday main() opens nothing at all, so the gate cannot be seen")
    rep = tmp_path / "reports"
    rep.mkdir()
    for f in ("arena_state.json", "arena_trades.csv", "arena_voids.csv", "arena.json"):
        if os.path.exists(os.path.join(arena.REPORTS, f)):
            shutil.copy(os.path.join(arena.REPORTS, f), rep / f)
    (rep / "arena_retired.json").write_text("{damaged" if damaged else open(arena.RETIRED_F).read())
    for name, f in (("REPORTS", ""), ("STATE_F", "arena_state.json"), ("TRADES_F", "arena_trades.csv"),
                    ("VOIDS_F", "arena_voids.csv"), ("RETIRED_F", "arena_retired.json")):
        monkeypatch.setattr(arena, name, str(rep / f) if f else str(rep))
    # The real run has already taken the latest bar's signals, so a re-run would open nothing either way. Take the
    # latest entry day's positions out of the COPY: the re-run then meets those signals again, unheld, and only the
    # gate decides who re-enters.
    key = lambda p: (p["strategy"], p["ticker"], p["entry_date"])
    st = json.load(open(rep / "arena_state.json"))
    last = max(p["entry_date"] for p in st["open"])
    st["open"] = [p for p in st["open"] if p["entry_date"] != last]
    (rep / "arena_state.json").write_text(json.dumps(st))
    before = {key(p) for p in st["open"]}
    n_closed = sum(1 for _ in open(rep / "arena_trades.csv"))
    arena.main()
    after = json.load(open(rep / "arena_state.json"))["open"]
    new = [p for p in after if key(p) not in before]
    if damaged:
        assert new == [], "an unreadable list opens nothing for anyone"
    else:
        assert not [p for p in new if p["strategy"] in RULED], "a retired family opened a forward position"
        survivors = [p for p in new if p["strategy"] not in RULED]
        if not survivors:
            pytest.skip(f"no family outside the eight had a signal on {last}; the run proves nothing either way")
        assert set(json.load(open(rep / "arena.json"))["retired"]) >= RULED
    assert sum(1 for _ in open(rep / "arena_trades.csv")) >= n_closed, "the closed book never shrinks"
    assert os.path.exists(os.path.join(os.path.dirname(arena.__file__), "reports", "arena_state.json"))
