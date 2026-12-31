"""ARENA-023 (the IND-014 rule for the US arena): a due row closes at the bar it fell due on, not at the newest bar.
Measured 2026-12-31: 170 of 5,781 closed rows had been held 1 to 5 sessions past their registered hold. No recorded row is
changed by this (BENCH-002); it is forward only."""
import csv
import datetime
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import arena as A  # noqa: E402

DAYS = [10, 11, 12, 13, 14, 17]


def test_due_on_the_hold_th_bar_after_entry_whatever_came_later():
    assert A.due_day(DAYS, 10, 2) == 12
    assert A.due_day(DAYS, 10, 5) == 17
    assert A.due_day(DAYS[:3], 10, 2) == 12              # on time: the due bar is the newest bar, exactly as before


def test_not_due_is_none():
    assert A.due_day(DAYS, 10, 6) is None and A.due_day(DAYS, 17, 1) is None and A.due_day([], 10, 1) is None


def test_an_entry_day_missing_from_the_series_still_counts_only_later_bars():
    assert A.due_day([11, 12, 13], 10, 2) == 12


T0 = 20400                                    # epoch days, the feed's own unit; one bar a day keeps the arithmetic plain
N = 90


def _run(tmp_path, monkeypatch, positions, fut_settled=None):
    """main() on a synthetic radar.json, after the close; no signal fires, so only the exit loop acts."""
    rep = tmp_path / "reports"
    rep.mkdir()
    t = list(range(T0, T0 + N))

    def e(tk, base, **k):
        return dict(ticker=tk, flag="", notes="", series_t=t, series_c=[round(base * (1 + i / 1000), 4) for i in range(N)], **k)
    fut = e("ES=F", 5000.0, settled_bar=A.d2iso(t[fut_settled if fut_settled is not None else -1]))
    radar = tmp_path / "radar.json"
    radar.write_text(json.dumps({"equities": [e("AAA", 100.0), fut], "strip": [e("SPY", 500.0), e("VIX", 15.0)]}))
    monkeypatch.setattr(A, "RADAR", str(radar))
    for name, f in (("REPORTS", ""), ("STATE_F", "arena_state.json"), ("TRADES_F", "arena_trades.csv"), ("VOIDS_F", "arena_voids.csv"),
                    ("RETIRED_F", "arena_retired.json")):
        monkeypatch.setattr(A, name, str(rep / f) if f else str(rep))
    monkeypatch.setattr(A, "signals_at", lambda c, i, storm: [])

    class Evening(datetime.datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 30, 20, 0, tzinfo=tz)          # outside 06:30-13:05 PT, so exits are allowed whenever the test runs
    monkeypatch.setattr(datetime, "datetime", Evening)
    (rep / "arena_state.json").write_text(json.dumps({"open": positions}))
    A.main()
    rows = list(csv.DictReader(open(rep / "arena_trades.csv")))
    return rows, json.load(open(rep / "arena_state.json"))["open"], json.load(open(rep / "arena.json")), (rep / "arena_roundtable.md").read_text()


def _pos(entry_i, hold, tk="AAA", base=100.0):
    return dict(strategy="RSI2_DIP", ticker=tk, side=1, hold=hold, entry_t=T0 + entry_i, entry_date=A.d2iso(T0 + entry_i),
                entry_px=round(base * (1 + entry_i / 1000), 4), mtm=0.0, days_left=hold, regime="calm-up")


def _tempo(out):
    return out["roundtable"]["tempo"]


def test_a_missed_closing_pass_closes_the_row_at_the_bar_it_fell_due_on(tmp_path, monkeypatch, capsys):
    late, on_time, open_ = _pos(N - 5, 3), _pos(N - 4, 3), _pos(N - 2, 3)
    rows, still, out, md = _run(tmp_path, monkeypatch, [late, on_time, open_])
    assert [r["exit_date"] for r in rows] == [A.d2iso(T0 + N - 2), A.d2iso(T0 + N - 1)]
    px = round(100.0 * (1 + (N - 2) / 1000), 4)
    assert float(rows[0]["exit_px"]) == pytest.approx(px)
    net = A.net_ret(late["entry_px"], px, 1)
    spy = round(500.0 * (1 + (N - 2) / 1000), 4) / round(500.0 * (1 + (N - 5) / 1000), 4) - 1       # SPY over the same dates
    assert float(rows[0]["net"]) == round(net, 5) and float(rows[0]["excess"]) == round(net - spy, 5)
    assert [p["entry_t"] for p in still] == [T0 + N - 2] and still[0]["days_left"] == 2
    said = [x for x in capsys.readouterr().out.splitlines() if "ARENA-023" in x]
    assert said == ["arena: 1 row(s) closed at their due bar, before the newest bar (no closing pass ran on the due bar; ARENA-023)"]
    assert _tempo(out)["closed_today"] == 1 and _tempo(out)["closed_at_earlier_due_bar"] == 1        # neither row goes missing from the count
    assert "1 more closed on this run at an earlier due bar (ARENA-023)" in md


def test_an_on_time_row_closes_exactly_as_before_and_nothing_is_said(tmp_path, monkeypatch, capsys):
    rows, still, out, md = _run(tmp_path, monkeypatch, [_pos(N - 4, 3)])
    assert len(rows) == 1 and rows[0]["exit_date"] == A.d2iso(T0 + N - 1) and still == []
    assert float(rows[0]["exit_px"]) == pytest.approx(round(100.0 * (1 + (N - 1) / 1000), 4))
    assert "ARENA-023" not in capsys.readouterr().out + md and _tempo(out)["closed_at_earlier_due_bar"] == 0


def test_a_future_never_closes_on_an_unsettled_newest_bar(tmp_path, monkeypatch):
    due_on_unsettled, due_on_settled = _pos(N - 4, 3, "ES=F", 5000.0), _pos(N - 5, 3, "ES=F", 5000.0)
    rows, still, _, _ = _run(tmp_path, monkeypatch, [due_on_unsettled, due_on_settled], fut_settled=N - 2)
    assert [(r["entry_date"], r["exit_date"]) for r in rows] == [(A.d2iso(T0 + N - 5), A.d2iso(T0 + N - 2))]
    assert [p["entry_t"] for p in still] == [T0 + N - 4]
