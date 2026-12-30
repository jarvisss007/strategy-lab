"""SLAB-001 display follow-up (audit 12-29): the Trading Terminal showed the 2026-07-07 run's DSR + PBO `verdict`, so three families
read "survives" that the lab moved to "suspect" under the holdout gate on 2026-10-31. build_hub.strategies_view adds `verdict_now`, the
label under the lab's current gate, from knowledge_base.csv's `gate` / `survey_verdict`; terminal.html shows it. Display only: nothing
recorded changes. Reads the real data.json and knowledge_base.csv; writes nothing."""
import csv, json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
import build_hub as bh

JULY_PASSERS = {"Moving-average trend", "Turn-of-month seasonality", "Volatility-managed SPY"}


def _real():
    survey = json.load(open(os.path.join(BASE, "reports", "data.json")))
    with open(os.path.join(BASE, "knowledge_base.csv"), newline="") as f:
        kb = list(csv.DictReader(f))
    return survey, kb


def test_the_three_july_dsr_pbo_passers_show_suspect_and_nothing_shows_survives():
    survey, kb = _real()
    view = bh.strategies_view(survey, kb)
    by = {r["family"]: r for r in view["results"]}
    assert set(by) == {r["family"] for r in survey["results"]}                      # every family is still there
    for fam in JULY_PASSERS:
        assert by[fam]["verdict_dsr_pbo"] == "survives"                             # what the July run's gate said ...
        assert by[fam]["verdict_now"] == "suspect"                                  # ... and what the lab says today (SLAB-001)
        assert by[fam]["gate"] == "dsr_pbo" and "holdout gate (SLAB-001)" in by[fam]["verdict_now_why"]
    assert not [r["family"] for r in view["results"] if r["verdict_now"] == "survives"]
    assert by["Day-of-week (control)"]["verdict_now"] == "OVERFIT"
    assert view["gate_now"] == "dsr_pbo_holdout"


def test_recorded_fields_keep_their_meaning():
    survey, kb = _real()
    view = bh.strategies_view(survey, kb)
    for before, after in zip(survey["results"], view["results"]):
        for k, v in before.items():
            assert after[k] == v                                                    # `verdict` is still the DSR + PBO label (BENCH-002)
    assert {k: v for k, v in view.items() if k not in ("results", "gate_now")} == {k: v for k, v in survey.items() if k != "results"}


def _survey(verdict="survives: significant after deflation and low overfitting probability", built="2026-11-02 08:00 PST"):
    return {"built": built, "results": [{"family": "F", "verdict": verdict}]}


def _kb(gate, sv, run="2026-11-02", holdout="pass"):
    return [{"run_date": run, "family": "F", "gate": gate, "survey_verdict": sv, "holdout": holdout}]


def test_a_run_judged_by_the_holdout_gate_shows_its_recorded_label():
    assert bh.strategies_view(_survey(), _kb("dsr_pbo_holdout", "survives"))["results"][0]["verdict_now"] == "survives"
    r = bh.strategies_view(_survey(), _kb("dsr_pbo_holdout", "suspect", holdout="fail"))["results"][0]
    assert r["verdict_now"] == "suspect" and r["verdict_dsr_pbo"] == "survives" and r["holdout"] == "fail"


def test_no_row_for_this_run_fails_closed():
    assert bh.strategies_view(_survey(), [])["results"][0]["verdict_now"] == "suspect"
    other_run = _kb("dsr_pbo_holdout", "survives", run="2026-07-07")              # another run's row says nothing about this one
    r = bh.strategies_view(_survey(), other_run)["results"][0]
    assert r["verdict_now"] == "suspect" and r["gate"] == ""


def test_another_gate_never_raises_a_label():
    r = bh.strategies_view(_survey("OVERFIT: not significant"), _kb("dsr_pbo", "OVERFIT"))["results"][0]
    assert r["verdict_now"] == "OVERFIT"
    assert bh.strategies_view({}, [])["results"] == []


def test_terminal_reads_verdict_now_and_the_legend_states_the_gate():
    html = open(os.path.join(BASE, "terminal.html"), encoding="utf-8").read()
    fn = html[html.index("function strategies(){"):html.index("// ---- INTRADAY ----")]
    assert "r.verdict_now" in fn and "(the bar to beat)" not in fn
    lab_card = html[html.index("The lab — every test on record"):html.index("intraday strategies (realistic entries, net)")]
    assert "s.verdict_now" in lab_card
    legend = re.search(r'<div class="legend"><b>Verdict</b>(.*?)</div>', html, re.S).group(1)
    for token in ("Deflated Sharpe ≥ 0.95", "PBO &lt; 0.5", "holdout gate", "SLAB-001", "it is not a gate"):
        assert token in legend
    assert "OOS Sharpe that survives the untouched holdout" not in html               # the old legend's claim, which the verdict never met
