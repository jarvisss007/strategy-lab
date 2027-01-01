"""EARN-020: the earnings-week calendar lists a name only where Yahoo and TradingView agree, and says so when it could not look."""
import datetime as dt
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import earnings_radar as E  # noqa: E402
from zoneinfo import ZoneInfo  # noqa: E402

NY = ZoneInfo("America/New_York")
NOW = dt.datetime(2027, 1, 11, 9, 0, tzinfo=NY)
CAL = [{"date": "2027-01-14", "ticker": "JPM", "when": "time-pre-market"}, {"date": "2027-01-14", "ticker": "TSM", "when": "time-not-supplied"},
       {"date": "2027-01-15", "ticker": "BAC", "when": "time-pre-market"}, {"date": "2027-01-15", "ticker": "NOTOURS", "when": "time-pre-market"},
       {"date": "2027-01-16", "ticker": "SAT", "when": "time-pre-market"},                       # a Saturday: not a session, never listed
       {"date": "2027-02-10", "ticker": "LATE", "when": "time-after-hours"}]                     # TradingView dates it past the window


def _yahoo(day):
    return lambda tk: ([dt.datetime.fromisoformat(f"{day[tk]}T07:00").replace(tzinfo=NY)], [day[tk]])


def test_only_agreed_dates_are_listed_and_the_rest_are_named_with_a_reason():
    ours, un, n, status, ok, failed = E.upcoming({"JPM", "TSM", "BAC"}, between=lambda a, b: CAL, now=NOW,
                                                 yahoo=_yahoo({"JPM": "2027-01-14", "TSM": "2027-01-14", "BAC": "2027-01-18"}))
    assert [r["ticker"] for r in ours] == ["JPM"] and set(ours[0]) == {"date", "ticker", "when"}
    assert {r["ticker"]: r["why"][:30] for r in un} == {"TSM": "tradingview gives no report ti", "BAC": "vendors disagree on the date ("}
    assert (n, status, failed) == (4, "ok", []) and ok == 9                                     # 01-18 is a market holiday


def test_a_name_yahoo_could_not_answer_makes_the_read_partial():
    def y(tk):
        if tk == "BAC":
            raise TimeoutError
        return _yahoo({"JPM": "2027-01-14"})(tk)
    ours, un, _, status, ok, failed = E.upcoming({"JPM", "BAC"}, between=lambda a, b: CAL, yahoo=y, now=NOW)
    assert [r["ticker"] for r in ours] == ["JPM"] and un[0]["why"] == "yahoo unavailable (TimeoutError)"
    assert status == "partial" and failed == ["2027-01-15"] and ok == 8


def test_a_calendar_that_does_not_answer_is_failed_after_three_tries(monkeypatch):
    monkeypatch.setattr(E._time, "sleep", lambda s: None)
    tries = []

    def dead(a, b):
        tries.append(1)
        raise TimeoutError
    ours, un, n, status, ok, failed = E.upcoming({"JPM"}, between=dead, now=NOW)
    assert (ours, un, n, status, ok, len(failed), len(tries)) == ([], [], 0, "failed", 0, 9, 3)


def test_a_name_only_yahoo_dates_inside_the_window_is_named_not_lost():
    ours, un, n, status, _, _ = E.upcoming({"JPM", "LATE"}, between=lambda a, b: CAL, now=NOW, yahoo=_yahoo({"JPM": "2027-01-14", "LATE": "2027-01-13"}))
    assert [r["ticker"] for r in ours] == ["JPM"] and [(r["ticker"], r["date"], r["yahoo_date"]) for r in un] == [("LATE", "2027-02-10", "2027-01-13")]
    assert (n, status) == (4, "ok")
    _, un, _, _, _, _ = E.upcoming({"LATE"}, between=lambda a, b: CAL, now=NOW, yahoo=_yahoo({"LATE": "2027-02-10"}))
    assert un == []                                                                             # both outside the window: not this report's business


def test_the_calendar_is_read_past_the_window():
    seen = []
    E.upcoming({"JPM"}, between=lambda a, b: seen.append((b - a).days) or CAL, now=NOW, yahoo=_yahoo({"JPM": "2027-01-14"}))
    assert seen == [E.SPAN - 1] and E.SPAN == 35


def test_an_empty_yahoo_reply_is_unread_never_an_answer():
    full = _yahoo({"JPM": "2027-01-14"})("JPM")
    for reply in (([], []), (full[0], []), ([], full[1])):
        ours, un, _, status, _, failed = E.upcoming({"JPM"}, between=lambda a, b: CAL, now=NOW, yahoo=lambda tk: reply)
        assert ours == [] and un[0]["why"] == "yahoo unavailable (empty reply)" and (status, failed) == ("partial", ["2027-01-14"])


def test_the_built_report_carries_the_unconfirmed_list():
    """PP-005 extended by EARN-020: a report with no such key was built by the old code, and its readers cannot say what was left out."""
    import json
    import pytest
    p = os.path.join(ROOT, "reports", "earnings_radar.json")
    if not os.path.exists(p):
        pytest.skip("no built report here")
    j = json.load(open(p))
    if j["built"] < "2026-12-31 21":
        pytest.skip("built before EARN-020 landed")
    assert isinstance(j.get("upcoming_unconfirmed"), list)
    assert not (j["calendar_status"] == "ok" and (j["calendar_days_err"] or any(r["why"].startswith("yahoo unavailable") for r in j["upcoming_unconfirmed"])))
