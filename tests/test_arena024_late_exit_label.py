"""ARENA-024 (ruled by Anupam 2026-12-31): the 170 US arena rows that closed past their registered hold are kept and labelled."""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arena as A  # noqa: E402
import test_arena023_exit_at_due_bar as T  # noqa: E402

ROWS = list(csv.DictReader(open(os.path.join(ROOT, "reports", "arena_trades.csv"), newline="")))
LATE = [r for r in ROWS if A.has_arena024_label(r)]


def test_exactly_the_170_measured_rows_carry_it():
    by_day = {}
    for r in LATE:
        by_day[r["exit_date"]] = by_day.get(r["exit_date"], 0) + 1
    assert by_day == {"2026-08-13": 64, "2026-08-14": 2, "2026-08-18": 1, "2026-08-20": 1, "2026-08-26": 77, "2026-09-24": 21, "2026-12-03": 4}
    assert not any(A.is_void(r) for r in LATE) and not any(r["ticker"].endswith("=F") for r in LATE)


def test_the_label_is_not_a_void_and_is_read_as_its_own_token():
    assert A.has_arena024_label({"tags": "tech,ARENA-024-late-exit"}) and not A.is_void({"tags": "tech,ARENA-024-late-exit"})
    assert not A.has_arena024_label({"tags": "tech"}) and not A.has_arena024_label({"tags": None}) and not A.has_arena024_label({"tags": "tech,void"})


def test_a_run_keeps_the_label_and_gives_it_to_no_new_row(tmp_path, monkeypatch):
    (tmp_path / "reports").mkdir()
    old = dict(LATE[0])
    real = os.mkdir

    def seeded(*a, **k):                                   # _run() makes reports/ itself; seed the book the moment it exists
        return None if str(a[0]).endswith("reports") else real(*a, **k)
    monkeypatch.setattr(os, "mkdir", seeded)
    with open(tmp_path / "reports" / "arena_trades.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(old))
        w.writeheader()
        w.writerow(old)
    rows, _, _, _ = T._run(tmp_path, monkeypatch, [T._pos(T.N - 5, 3)])
    assert [A.has_arena024_label(r) for r in rows] == [True, False]
    assert {k: rows[0][k] for k in ("exit_date", "exit_px", "net", "excess")} == {k: old[k] for k in ("exit_date", "exit_px", "net", "excess")}
