#!/usr/bin/env python3
"""Assemble every dataset into ONE file (hub_data.js) so the Trading Terminal shows
everything in one place — and loads via <script src> so it works from a plain
file:// double-click (no server, no CORS). Pulls together:
  Stock Radar monitor · Returns Matrix · Day-Type Radar · Strategy Lab survey.
Run: /opt/anaconda3/bin/python build_hub.py
"""
import json, os

HOME = os.path.expanduser("~")
LAB = os.path.join(HOME, "strategy-lab")
RADAR = os.path.join(HOME, "stock-radar")


def load(path, default=None):
    try:
        return json.load(open(path))
    except Exception:
        return default if default is not None else {}


def _csv(path):
    import csv
    try:
        with open(path) as f:
            return list(csv.DictReader(f))
    except Exception:
        return []


def _recorder_live(path):
    """Live out-of-sample tracker: the recorder logs per-day returns for the intraday
    strategies; this is their running forward-test (backtest said 'no edge')."""
    rows = _csv(path)
    if not rows:
        return None
    def stat(col):
        vals = [float(r[col]) for r in rows if r.get(col) not in (None, "", "nan")]
        if not vals:
            return None
        m = sum(vals) / len(vals)
        return {"n": len(vals), "avg_pct": round(m, 3),
                "hit_pct": round(100 * sum(1 for v in vals if v > 0) / len(vals), 1)}
    return {"sessions": len({r["date"] for r in rows}), "namedays": len(rows),
            "or_breakout": stat("or_breakout_ret"), "open_fade": stat("open_fade_ret")}


GATE_NOW = "dsr_pbo_holdout"   # lab.py GATE_HOLDOUT: the survey's gate since SLAB-001 (ruled 2026-10-31)


def strategies_view(survey, kb_rows):
    """The Strategy Lab survey as the Terminal shows it (SLAB-001 display follow-up, audit 12-29). Display only.

    reports/data.json is one survey run (2026-07-07 today) and its `verdict` is the Deflated Sharpe + PBO label ONLY.
    knowledge_base.csv records, per run and family, which gate judged the row (`gate`) and the label after every gate
    (`survey_verdict`). Each result keeps every field it had and gains:
      verdict_dsr_pbo  the run's own `verdict` (DSR >= 0.95 and PBO < 0.5), unchanged
      gate, survey_verdict, holdout   as knowledge_base.csv recorded them for this run and family ('' if absent)
      verdict_now      the label under the lab's current gate (dsr_pbo + the holdout, SLAB-001):
                       - row judged by that gate: its recorded survey_verdict;
                       - row judged before it: the holdout was never applied, so 'survives' cannot stand - a missing
                         out-of-sample result fails the gate closed (lab.py) - and shows as 'suspect'; 'suspect' and
                         'OVERFIT' stand (one more gate cannot raise a label). The 2026-10-31 replay of the holdout on
                         the July slice failed all three July survivors (README), the same answer.
      verdict_now_why  one line saying which of those applied
    Nothing recorded is read back into or rewritten in knowledge_base.csv or data.json (BENCH-002)."""
    survey = dict(survey or {})
    run = str(survey.get("built", ""))[:10]
    # this run's rows only: another run's row says nothing about this run's numbers
    kb = {k["family"]: k for k in kb_rows or [] if k.get("family") and (k.get("run_date") or "") == run}
    out = []
    for r in survey.get("results") or []:
        r = dict(r)
        k = kb.get(r.get("family"), {})
        dsr_pbo = (r.get("verdict") or "").split(":")[0].strip()
        gate = (k.get("gate") or "").strip()
        recorded = (k.get("survey_verdict") or "").strip()
        r.update(verdict_dsr_pbo=dsr_pbo, gate=gate, survey_verdict=recorded, holdout=(k.get("holdout") or "").strip())
        if gate == GATE_NOW and recorded:
            r["verdict_now"] = recorded
            r["verdict_now_why"] = f"judged by the current gate ({GATE_NOW}); holdout {r['holdout'] or '?'}"
        elif dsr_pbo == "survives":
            r["verdict_now"] = "suspect"
            r["verdict_now_why"] = (f"passed Deflated Sharpe + PBO only (gate {gate or 'not recorded'}); the holdout gate (SLAB-001) "
                                    f"was not applied to this run, so it fails closed - the 2026-10-31 replay failed it too (README)")
        else:
            r["verdict_now"] = dsr_pbo or "?"
            r["verdict_now_why"] = f"already {dsr_pbo or '?'} on Deflated Sharpe + PBO; the holdout gate cannot raise it"
        out.append(r)
    survey["results"] = out
    survey["gate_now"] = GATE_NOW
    return survey


def _latest_md(briefs_dir, kind="morning"):
    """Newest brief file. kind: 'morning' (plain YYYY-MM-DD.md), 'earnings'
    (earnings-*.md), or 'coach' (coach-*.md)."""
    try:
        allmd = [f for f in os.listdir(briefs_dir) if f.endswith(".md")]
        if kind == "morning":
            names = [f for f in allmd if not f.startswith(("earnings-", "coach-"))]
        else:
            names = [f for f in allmd if f.startswith(kind + "-")]
        if not names:
            return None
        latest = sorted(names)[-1]
        return {"file": latest, "text": open(os.path.join(briefs_dir, latest)).read()}
    except Exception:
        return None


def main():
    radar = load(os.path.join(RADAR, "data", "radar.json"))
    hub = {
        "built": radar.get("updated", ""),
        "monitor": {
            "strip": radar.get("strip", []),
            "equities": radar.get("equities", []),
        },
        "returns": load(os.path.join(LAB, "reports", "returns_matrix.json")),
        "daytype": load(os.path.join(LAB, "reports", "universe_daytype.json")),
        "strategies": strategies_view(load(os.path.join(LAB, "reports", "data.json")),
                                      _csv(os.path.join(LAB, "knowledge_base.csv"))),   # SLAB-001: verdict_now
        "intraday_study": load(os.path.join(LAB, "reports", "intraday_study.json")),
        "intraday_discover": load(os.path.join(LAB, "reports", "intraday_discover.json")),
        "earnings": load(os.path.join(LAB, "reports", "earnings_radar.json")),
        "plans": _csv(os.path.join(RADAR, "agent", "plans.csv")),
        "ledger": radar.get("ledger", []),
        "brief": _latest_md(os.path.join(RADAR, "agent", "briefs"), "morning"),
        "earnings_note": _latest_md(os.path.join(RADAR, "agent", "briefs"), "earnings"),
        "coach_note": _latest_md(os.path.join(RADAR, "agent", "briefs"), "coach"),
        "coach_report": load(os.path.join(RADAR, "agent", "coach_report.json")),
        "coach_log": _csv(os.path.join(RADAR, "agent", "coach_log.csv")),
        "progress": _csv(os.path.join(LAB, "progress.csv")),
        "recorder_live": _recorder_live(os.path.join(LAB, "daytype_log.csv")),
        # Graham Quality Gate (stock-radar/graham_gate.py, weekly task) — per-ticker
        # value screen for the terminal's ticker drawer
        "graham": load(os.path.join(RADAR, "data", "graham.json"), {}),
        # Position Agent's paper book (stock-radar/agent/positions.csv, weekly task)
        "positions": _csv(os.path.join(RADAR, "agent", "positions.csv")),
        # Paper Arena (arena.py, daily): rule strategies that actually take
        # paper trades — 1y backtest + live forward book, benchmarked vs SPY
        "arena": load(os.path.join(LAB, "reports", "arena.json"), {}),
        "position_report": load(os.path.join(RADAR, "agent", "position_report.json"), {}),
    }
    out = os.path.join(LAB, "hub_data.js")
    with open(out, "w") as f:
        f.write("window.HUB = " + json.dumps(hub) + ";")
    print(f"hub_data.js built: monitor {len(hub['monitor']['equities'])} names · "
          f"returns {hub['returns'].get('n_tickers','?')} · "
          f"daytype {hub['daytype'].get('n','?')} · "
          f"strategies {len(hub['strategies'].get('results',[]))} families · "
          f"intraday {len(hub['intraday_study'].get('time_of_day',[]))} slots")


if __name__ == "__main__":
    main()
