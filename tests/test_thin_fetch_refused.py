"""A fetch that came back empty or thin must not replace a good panel (sentinel finding, 2026-12-26).

On Mon 2026-12-21 the refresh ran during a network outage: fetch_ohlc.py and fetch_volume.py fetched 0 tickers, wrote header-only
open.csv / close.csv / volume.csv and then crashed. Pinned here, with no network and no live file: each fetcher's real main() runs
against a scratch BASE with a stubbed fetch(); a dead or thin fetch exits non-zero and leaves the panel's bytes alone; a full fetch writes.
Run: /opt/anaconda3/bin/python -m pytest -q tests/test_thin_fetch_refused.py
"""
import importlib
import os
import sys

import pytest

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, LAB)
GOOD = "date,SPY\n2026-12-18,1\n"
UNIVERSE = ["SPY"] + [f"T{i}" for i in range(9)]


def days(n=260):
    return [f"2025-{1 + i // 28:02d}-{1 + i % 28:02d}" for i in range(n)]


def setup(mod_name, tmp_path, monkeypatch, alive):
    m = importlib.import_module(mod_name)
    (tmp_path / "data").mkdir()
    names = ["open.csv", "close.csv"] if mod_name == "fetch_ohlc" else ["volume.csv"]
    for n in names:
        (tmp_path / "data" / n).write_text(GOOD)
    monkeypatch.setattr(m, "BASE", str(tmp_path))
    monkeypatch.setattr(m, "universe", lambda: list(UNIVERSE))
    monkeypatch.setattr(m.time, "sleep", lambda s: None)
    val = (1.0, 1.0) if mod_name == "fetch_ohlc" else 100
    monkeypatch.setattr(m, "fetch", lambda s, retries=3: {d: val for d in days()} if s in alive else None)
    return m, [tmp_path / "data" / n for n in names]


@pytest.mark.parametrize("mod_name", ["fetch_ohlc", "fetch_volume"])
@pytest.mark.parametrize("alive", [[], UNIVERSE[:7]], ids=["outage", "thin"])
def test_a_dead_or_thin_fetch_writes_nothing(mod_name, alive, tmp_path, monkeypatch, capsys):
    m, files = setup(mod_name, tmp_path, monkeypatch, alive)
    with pytest.raises(SystemExit) as e:
        m.main()
    assert e.value.code == 1
    assert all(f.read_text() == GOOD for f in files)
    assert "REFUSED" in capsys.readouterr().out


@pytest.mark.parametrize("mod_name", ["fetch_ohlc", "fetch_volume"])
def test_a_full_fetch_still_writes(mod_name, tmp_path, monkeypatch, capsys):
    m, files = setup(mod_name, tmp_path, monkeypatch, UNIVERSE[:8])   # 8 of 10 = the 80% line, inclusive
    m.main()
    for f in files:
        lines = f.read_text().splitlines()
        assert lines[0] == "date," + ",".join(UNIVERSE[:8]) and len(lines) == 261
    assert "OK 8 tickers" in capsys.readouterr().out
