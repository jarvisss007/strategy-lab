"""SCHED-039 (Anupam 2026-12-29, "All recommended", item 38 (a)): a weekly launchd job that fails its one slot retries once the
next day, and any row it writes keeps its own SLOT's date (the PACK-018 lesson). ~/bin/value-forward.sh passes
`--asof <slot date>` on the Tuesday retry of the Monday 13:50 slot; value_forward.py then reads prices only through that date.

Offline, the same stubs as tests/test_value_forward_val002.py (yfinance and the signal function stubbed, scratch book/state):
 1 a retry run with --asof Monday on Tuesday's tape forms rows dated and priced at Monday's close - byte-identical to the
   on-time Monday run on the same data
 2 without --asof (every on-time run) nothing changes: the Tuesday run dates its fills Tuesday, as before
 3 the flag parses only as written
Run: /opt/anaconda3/bin/python -m pytest -q ~/strategy-lab/tests/test_sched039_value_forward_asof.py
"""
import csv
import datetime as dt
import importlib.util
import json
import os
import sys
import types

import numpy as np
import pandas as pd
import pytest

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, LAB)
_spec = importlib.util.spec_from_file_location("value_forward_sched039", os.path.join(LAB, "value_forward.py"))
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)

MON, TUE = dt.date(2027, 1, 4), dt.date(2027, 1, 5)       # the first Monday after the 2026-12-31 quarter-end, and its retry day
SIG = {"AAA": (1.0, 10.0, 7)}                              # qualifies: own-history pctile <= 20, F >= 6


def prices(last_day):
    """ONE tape through Tuesday; the Monday tape is the same closes cut at Monday (what the on-time run saw)."""
    idx = pd.bdate_range(end=pd.Timestamp(TUE), periods=60)
    df = pd.DataFrame({"AAA": np.linspace(50, 60, len(idx))}, index=idx)
    df["SPY"] = np.linspace(700, 720, len(idx))
    return df[df.index <= pd.Timestamp(last_day)]


def run(tmp_path, monkeypatch, today, tape, argv=()):
    (tmp_path / "reports").mkdir(exist_ok=True)
    book, state = tmp_path / "reports" / "value_book.csv", tmp_path / "reports" / "value_state.json"
    json.dump({"processed_quarters": ["2026-09-30"]}, open(state, "w"))
    if book.exists():
        book.unlink()
    monkeypatch.setattr(V, "BOOK", str(book))
    monkeypatch.setattr(V, "STATE", str(state))
    monkeypatch.setattr(V, "load_panel", lambda: {"AAA": []})
    monkeypatch.setattr(V, "ratios_and_f", lambda panel, nm, when, mraw: SIG)
    monkeypatch.setitem(sys.modules, "yfinance", types.SimpleNamespace(download=lambda *a, **k: {"Close": tape.copy()}))
    monkeypatch.setattr(sys, "argv", ["value_forward.py"] + list(argv))
    V.main(today=today)
    return open(book, "rb").read(), list(csv.DictReader(open(book)))


def test_01_a_retry_as_of_the_slot_writes_what_the_on_time_slot_run_writes(tmp_path, monkeypatch):
    on_time_bytes, on_time = run(tmp_path, monkeypatch, MON, prices(MON))
    retry_bytes, retry = run(tmp_path, monkeypatch, None, prices(TUE), ["--asof", MON.isoformat()])   # Tuesday's tape, slot = Monday
    assert [r["opened"] for r in retry] == [MON.isoformat()] and "filled 2027-01-04" in retry[0]["note"]
    assert retry_bytes == on_time_bytes                                     # dated AND priced at the slot's close
    mon_close = f"{prices(MON).loc[pd.Timestamp(MON), 'AAA']:.2f}"
    assert retry[0]["entry_px"] == mon_close


def test_02_without_the_flag_nothing_changes(tmp_path, monkeypatch):
    _, rows = run(tmp_path, monkeypatch, TUE, prices(TUE))
    assert [r["opened"] for r in rows] == [TUE.isoformat()]
    assert V.asof_arg(["value_forward.py"]) is None and V.asof_arg(["value_forward.py", "--dry"]) is None


def test_03_the_flag_parses_only_as_written():
    assert V.asof_arg(["value_forward.py", "--asof", "2027-01-04"]) == MON
    with pytest.raises(ValueError):
        V.asof_arg(["value_forward.py", "--asof", "Monday"])
