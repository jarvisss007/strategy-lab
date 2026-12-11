"""ARENA-020 (ruled by Anupam 2026-12-10, "Fixed looks: 60, 120, 180"): an arena family is judged at FIXED LOOKS only -
the first run at which its closed-row entry days reach 60, then 120, 180, ... - and is retired at any look where its
day-clustered mean excess is below zero. Between looks it is not re-judged. Kept at a look is not a pass.

What these pin:
  * kept at 60, it is not judged again before 120, even if its mean turns negative in between; at 120 below zero it
    retires, and the record says which look retired it;
  * a family below zero at 60 retires at the 60 look (the ARENA-017 behaviour, unchanged);
  * a family that jumps past two looks in one go is judged once, at the highest; a second run at the same count
    records nothing; kept twice gives two records and nothing is ever removed;
  * below 60, or already retired: never judged, nothing recorded;
  * looks is required: there is no default, so no caller can fall back to every-run judging without saying so;
  * load_looks: no file or no key -> nothing taken; a damaged table or a damaged record raises (never read as look 0);
  * both arenas' main() read the looks inside the same try as the retired list (damage stops entries) and pass them
    to the one retire_due call;
  * nothing is judged retroactively: on the books as they stood at the ruling, no unretired family in either arena
    had reached 60 entry days;
  * a full main() run on a copy of the US books, with the look size lowered so the copy reaches looks, writes exactly
    the retirements and KEPT looks the rule computes, mirrors them into arena.json, and a second run adds nothing.
Run: /opt/anaconda3/bin/python -m pytest -q tests/test_arena020_fixed_looks.py
"""
import ast
import csv
import datetime as dt
import inspect
import json
import os
import sys
import textwrap

import pytest

HOME = os.path.expanduser("~")
LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, LAB)
import arena


def book(strategy, days, excess, first="2026-01-01"):
    d0 = dt.date.fromisoformat(first)
    return [{"strategy": strategy, "entry_date": (d0 + dt.timedelta(days=i)).isoformat(), "excess": excess}
            for i in range(days)]


def mixed(strategy, pos_days, neg_days, pos, neg):
    rows = book(strategy, pos_days + neg_days, pos)
    for r in rows[pos_days:]:
        r["excess"] = neg
    return rows


def test_01_kept_at_60_is_not_judged_again_before_120_and_retires_at_120_if_below_zero():
    looks = {}
    assert arena.retire_due(book("SHORT_EXT", 60, "0.002"), {}, "d60", looks=looks) == {}
    assert [(x["look"], x["result"], x["judged_on"]) for x in looks["SHORT_EXT"]] == [(60, "KEPT", "d60")]
    b119 = mixed("SHORT_EXT", 60, 59, "0.002", "-0.01")
    assert arena.day_clustered_excess(b119)[1] < 0, "the mean has turned negative between looks"
    assert arena.retire_due(b119, {}, "d119", looks=looks) == {}, "between looks it is not re-judged"
    assert len(looks["SHORT_EXT"]) == 1
    due = arena.retire_due(mixed("SHORT_EXT", 60, 60, "0.002", "-0.01"), {}, "d120", looks=looks)
    assert set(due) == {"SHORT_EXT"} and due["SHORT_EXT"]["look"] == 120 and due["SHORT_EXT"]["retired_on"] == "d120"
    assert len(looks["SHORT_EXT"]) == 1, "a retirement is recorded in the retired list, not as a look"


def test_02_below_zero_at_60_retires_at_the_60_look():
    looks = {}
    due = arena.retire_due(book("DEEP_DIP", 60, "-0.001"), {}, "x", looks=looks)
    assert set(due) == {"DEEP_DIP"} and due["DEEP_DIP"]["look"] == 60 and looks == {}


def test_03_a_jump_past_two_looks_is_judged_once_at_the_highest_and_a_rerun_records_nothing():
    looks = {}
    arena.retire_due(book("STORM_DIP", 125, "0.001"), {}, "a", looks=looks)
    assert [x["look"] for x in looks["STORM_DIP"]] == [120]
    arena.retire_due(book("STORM_DIP", 125, "0.001"), {}, "b", looks=looks)
    assert [x["look"] for x in looks["STORM_DIP"]] == [120]


def test_04_kept_twice_gives_two_records_and_nothing_is_removed():
    looks = {}
    arena.retire_due(book("SHORT_EXT", 60, "0.001"), {}, "a", looks=looks)
    arena.retire_due(book("SHORT_EXT", 120, "0.001"), {}, "b", looks=looks)
    assert [(x["look"], x["judged_on"]) for x in looks["SHORT_EXT"]] == [(60, "a"), (120, "b")]


def test_05_below_60_or_already_retired_is_never_judged():
    looks = {}
    assert arena.retire_due(book("SHORT_EXT", 59, "-0.01"), {}, "x", looks=looks) == {} and looks == {}
    assert arena.retire_due(book("RSI2_DIP", 80, "-0.01"), {"RSI2_DIP": {}}, "x", looks=looks) == {} and looks == {}


def test_06_looks_is_required():
    with pytest.raises(TypeError):
        arena.retire_due(book("DEEP_DIP", 60, "-0.001"), {}, "x")
    assert set(arena.retire_due(book("DEEP_DIP", 60, "-0.001"), {}, "x", looks={})) == {"DEEP_DIP"}


def test_07_load_looks_reads_nothing_taken_and_raises_on_damage(tmp_path):
    p = tmp_path / "arena_retired.json"
    assert arena.load_looks(str(p)) == {}
    p.write_text(json.dumps({"retired": {}}))
    assert arena.load_looks(str(p)) == {}
    good = {"X": [{"look": 60, "judged_on": "2027-01-04", "result": "KEPT"}]}
    p.write_text(json.dumps({"retired": {}, "looks": good}))
    assert arena.load_looks(str(p)) == good
    damaged_records = ([1], [{"look": "60", "judged_on": "d"}], [{"result": "KEPT", "judged_on": "d"}],
                       [{"look": 30, "judged_on": "d"}], [{"look": 90, "judged_on": "d"}], [{"look": 60}],
                       [{"look": True, "judged_on": "d"}])
    for bad in (json.dumps({"retired": {}, "looks": [1]}), json.dumps({"retired": {}, "looks": {"X": {}}}), "{bad",
                *(json.dumps({"retired": {}, "looks": {"X": r}}) for r in damaged_records)):
        p.write_text(bad)
        with pytest.raises(Exception):
            arena.load_looks(str(p))


def _india():
    ir = os.path.join(HOME, "india-radar")
    if not os.path.exists(os.path.join(ir, "india_arena.py")):
        pytest.skip("needs the Mac estate: india-radar")
    sys.path.insert(0, ir)
    import india_arena
    return india_arena


@pytest.mark.parametrize("which", ["us", "india"])
def test_08_main_reads_the_looks_with_the_list_and_passes_them_to_the_one_judgement(which):
    mod = arena if which == "us" else _india()
    tree = ast.parse(textwrap.dedent(inspect.getsource(mod.main)))
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "retire_due"]
    assert len(calls) == 1
    assert any(k.arg == "looks" and isinstance(k.value, ast.Name) and k.value.id == "looks" for k in calls[0].keywords)
    tries = [n for n in ast.walk(tree) if isinstance(n, ast.Try)
             and any(isinstance(m, ast.Call) and getattr(m.func, "id", "") == "load_retired" for b in n.body for m in ast.walk(b))]
    assert len(tries) == 1
    assert any(isinstance(m, ast.Call) and getattr(m.func, "id", "") == "load_looks" for b in tries[0].body for m in ast.walk(b))


def test_09_the_india_looks_are_indias_own():
    I = _india()
    assert I.retire_due is I.us.retire_due
    assert I.RETIRED_F != I.us.RETIRED_F and "us.load_looks(RETIRED_F)" in inspect.getsource(I.load_looks)


@pytest.mark.parametrize("which", ["us", "india"])
def test_10_nothing_is_judged_retroactively(which):
    mod = arena if which == "us" else _india()
    if not os.path.exists(mod.TRADES_F):
        pytest.skip("needs the Mac estate: the arena books")
    rows = [r for r in csv.DictReader(open(mod.TRADES_F)) if not mod.is_void(r) and r["exit_date"] <= "2026-12-10"]
    looks = {}
    due = mod.retire_due(rows, mod.load_retired(), "2026-12-10", looks=looks)
    assert due == {} and looks == {}, "at the ruling no unretired family had reached 60 entry days"


def _intraday_now():
    from zoneinfo import ZoneInfo
    n = dt.datetime.now(ZoneInfo("America/Los_Angeles"))
    return n.weekday() < 5 and (6, 30) <= (n.hour, n.minute) < (13, 5)


def test_11_a_full_run_writes_exactly_the_looks_the_rule_computes_and_a_second_run_adds_nothing(tmp_path, monkeypatch):
    import shutil
    if not os.path.exists(arena.RADAR) or not os.path.exists(arena.STATE_F):
        pytest.skip("needs the Mac estate: stock-radar/data/radar.json and the arena's own books")
    if _intraday_now():
        pytest.skip("inside 06:30-13:05 PT on a weekday main() judges nothing")
    rep = tmp_path / "reports"
    rep.mkdir()
    for f_ in ("arena_state.json", "arena_trades.csv", "arena_voids.csv", "arena.json", "arena_retired.json"):
        if os.path.exists(os.path.join(arena.REPORTS, f_)):
            shutil.copy(os.path.join(arena.REPORTS, f_), rep / f_)
    for name, f_ in (("REPORTS", ""), ("STATE_F", "arena_state.json"), ("TRADES_F", "arena_trades.csv"),
                     ("VOIDS_F", "arena_voids.csv"), ("RETIRED_F", "arena_retired.json")):
        monkeypatch.setattr(arena, name, str(rep / f_) if f_ else str(rep))
    # no family has reached 60 yet, so lower the look size ON THE COPY ONLY until the copy reaches looks both ways
    monkeypatch.setattr(arena, "RETIRE_MIN_DAYS", 20)
    monkeypatch.setattr(arena, "RETIRE_LOOK_EVERY", 20)
    on_disk = json.load(open(rep / "arena_retired.json"))
    book_ = [r for r in csv.DictReader(open(rep / "arena_trades.csv")) if not arena.is_void(r)]
    want_looks = {}
    want_retired = arena.retire_due(book_, arena.load_retired(), "t", looks=want_looks)
    if not want_retired and not want_looks:
        pytest.skip("even at 20 days no unretired family reaches a look on this copy")
    arena.main()
    doc = json.load(open(rep / "arena_retired.json"))
    assert set(doc["retired"]) == set(on_disk["retired"]) | set(want_retired), "exactly the computed retirements"
    assert {k: [x["look"] for x in v] for k, v in doc.get("looks", {}).items()} == \
           {k: [x["look"] for x in v] for k, v in want_looks.items()}, "exactly the computed KEPT looks"
    assert all(doc["retired"][k]["look"] == want_retired[k]["look"] for k in want_retired)
    assert doc["_note"] == on_disk["_note"] and "_note_looks" in doc, "the old note is kept; the new rule has its own"
    assert json.load(open(rep / "arena.json"))["looks"] == doc.get("looks", {})
    arena.main()
    assert json.load(open(rep / "arena_retired.json")) == doc, "a second run at the same counts adds nothing"

