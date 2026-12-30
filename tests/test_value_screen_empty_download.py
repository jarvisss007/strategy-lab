"""Audit 12-29: value_screen.py crashed on an empty download (RangeIndex has no tz_localize) with a traceback.

An empty download is now a clean "no data" exit: one BROKEN line, return code 1, and nothing written (value.html and
reports/value_screen.json stay as they were). Offline: yfinance is a stub module, the download and both writers are replaced,
so no network is touched and no file is written.

Run:  /opt/anaconda3/bin/python -m pytest -q ~/strategy-lab/tests/test_value_screen_empty_download.py
"""
import importlib.util
import os
import sys
import types

import numpy as np
import pandas as pd
import pytest

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, LAB)


@pytest.fixture
def vs(monkeypatch):
    monkeypatch.setitem(sys.modules, "yfinance", types.ModuleType("yfinance"))
    spec = importlib.util.spec_from_file_location("value_screen_empty_test", os.path.join(LAB, "value_screen.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    writes = []
    monkeypatch.setattr(m, "atomic_json", lambda path, *a, **k: writes.append(path))
    monkeypatch.setattr(m, "atomic_write_text", lambda path, *a, **k: writes.append(path))
    monkeypatch.setattr(m, "load_panel", lambda: {"AAA": [], "BBB": []})
    m._writes = writes
    return m


@pytest.mark.parametrize("frame", [
    pd.DataFrame(),                                                                        # nothing came back at all
    pd.DataFrame({"AAA": [np.nan] * 3, "BBB": [np.nan] * 3},
                 index=pd.date_range("2026-12-01", periods=3, tz="America/New_York")),     # columns, but every close NaN
])
def test_empty_download_is_a_clean_no_data_exit(vs, monkeypatch, capsys, frame):
    monkeypatch.setattr(vs, "download_closes", lambda yf, names, label="": (frame, list(names)))
    assert vs.main() == 1                                                                   # no traceback
    out = capsys.readouterr().out
    assert out.startswith("BROKEN: value_screen: no data") and "2 names" in out
    assert vs._writes == []                                                                 # the last good page is kept


def test_no_prices_is_false_when_any_close_exists():
    from value_screen import no_prices
    assert no_prices(None) and no_prices(pd.DataFrame())
    assert not no_prices(pd.DataFrame({"AAA": [np.nan, 10.0]}))
