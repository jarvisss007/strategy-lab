#!/usr/bin/env python3
"""Earnings Radar — pre-earnings research with historical evidence, for the whole
universe. Three parts:

  1. EVENT STUDY (15y, per ticker): find past "event days" (overnight gap >= 4%
     with volume >= 2x its 20-day average — a free-data proxy for earnings and
     other binary events), then measure what actually happened next: the same-day
     open->close move (can you buy the gap?), and 5d / 21d post-event drift
     (the documented PEAD effect). Split by gap direction. These are the BASE
     RATES that back any pre-earnings thesis.
  2. PEER SPILLOVER: each name's top-5 return-correlated peers, and how those
     peers historically move on the name's event days — "what correlated stocks
     get affected."
  3. UPCOMING CALENDAR: next 14 days of earnings (TradingView, confirmed against Yahoo; EARN-020) filtered to
     the universe, joined with each name's base rates -> a pre-earnings sheet.

Output: reports/earnings_radar.json + printed pre-earnings notes.
Honest caveats: event days are a proxy (earnings + other shocks); base rates are
averages with big variance; the universe is survivorship-biased; none of this is
advice — it is evidence to attach to falsifiable paper calls in the agent ledger.
Run: /opt/anaconda3/bin/python earnings_radar.py"""
# SESSION-001 (2026-09-05): the estate's one NYSE calendar lives in stock-radar/sessions.py;
# loaded by path (this repo runs alone), weekday-only fallback if it is unavailable.
try:
    import importlib.util as _iu
    _sp = _iu.spec_from_file_location("_sessions", "/Users/anupampatil/stock-radar/sessions.py")
    _SESS = _iu.module_from_spec(_sp); _sp.loader.exec_module(_SESS)
except Exception:
    _SESS = None
def _is_session(d):
    return _SESS.is_session(d) if _SESS else d.weekday() < 5
import json, os, sys
import time as _time   # PP-005: retry backoff
import datetime as dt
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
GAP, VOLX = 0.04, 2.0
SPAN = 35      # calendar days of TradingView read to fill a 14-day window (EARN-020)


def load():
    rd = lambda n: pd.read_csv(os.path.join(BASE, "data", n), parse_dates=["date"]).set_index("date").sort_index()
    o, c, v = rd("open.csv"), rd("close.csv"), rd("volume.csv")
    common = o.columns.intersection(c.columns).intersection(v.columns)
    return o[common], c[common], v[common]


def _nanmean(xs):
    """Mean in pct, ignoring missing bars; None if nothing usable."""
    a = np.asarray(xs, float)
    a = a[np.isfinite(a)]
    return round(float(a.mean() * 100), 2) if a.size else None


def event_study(o, c, v):
    gap = o / c.shift(1) - 1
    relvol = v / v.rolling(20).mean()
    rets = c.pct_change()
    out = {}
    for t in c.columns:
        ev = gap[t][(gap[t].abs() >= GAP) & (relvol[t] >= VOLX)].dropna()
        if len(ev) < 8:
            continue
        rec = {"n_events": len(ev), "avg_abs_gap": round(float(ev.abs().mean() * 100), 2),
               "pct_gap_up": round(float((ev > 0).mean() * 100), 1)}
        for lbl, mask in (("up", ev > 0), ("down", ev < 0)):
            days = ev[mask].index
            if len(days) < 4:
                rec[lbl] = None
                continue
            oc = (c[t].loc[days] / o[t].loc[days] - 1)          # buyable same-day open->close
            d5, d21 = [], []
            for d in days:
                i = c.index.get_loc(d)
                if i + 5 < len(c):
                    d5.append(c[t].iloc[i + 5] / c[t].iloc[i] - 1)
                if i + 21 < len(c):
                    d21.append(c[t].iloc[i + 21] / c[t].iloc[i] - 1)
            rec[lbl] = {"n": len(days), "avg_gap": round(float(ev[mask].mean() * 100), 2),
                        "same_day_oc": round(float(oc.mean() * 100), 2),
                        "oc_hit": round(float((oc > 0).mean() * 100), 1),
                        # nanmean: a single missing bar in the price series used to poison the
                        # whole leg (and then the universe average) with NaN — 14 legs on the
                        # 2026-08-09 build, incl. the printed headline. Skip the gap, keep the leg.
                        "drift_5d": _nanmean(d5), "drift_21d": _nanmean(d21)}
        # peer spillover
        corr = rets.corrwith(rets[t]).drop(t).dropna().sort_values(ascending=False)
        peers = list(corr.head(5).index)
        spill = {}
        for lbl, mask in (("up", ev > 0), ("down", ev < 0)):
            days = ev[mask].index
            if len(days) >= 4 and peers:
                same = rets.loc[days, peers].mean(axis=1)
                nxt = rets.shift(-1).loc[days, peers].mean(axis=1)
                spill[lbl] = {"same_day": round(float(same.mean() * 100), 2),
                              "next_day": round(float(nxt.mean() * 100), 2)}
        rec["peers"] = [(p, round(float(corr[p]), 2)) for p in peers]
        rec["peer_spillover"] = spill
        out[t] = rec
    return out


def upcoming(uni, days=14, between=None, yahoo=None, now=None):
    """(confirmed, unconfirmed, count, status, sessions read, sessions not fully read) for the coming sessions' reporters.

    EARN-020 (ruled by Anupam 2026-12-31): TradingView's calendar (stock-radar/tv_calendar.py) replaces Nasdaq's, which stopped
    answering on 2026-12-17, under the memory desk's rule: a name in `uni` is `confirmed` only where Yahoo and TradingView give the
    same day, a report time is stated and both imply the same reaction day. Any other is listed in `unconfirmed` with the reason and
    Yahoo's day (`yahoo_date`). TradingView is read SPAN days ahead, past the window, so a name only Yahoo dates inside it is caught too;
    a name TradingView does not date within SPAN days is not seen at all.
    PP-005 (2026-09-13) stands: ok only when every session was read, partial when a name on some session could not be checked
    (those dates are listed), failed when the calendar did not answer (three tries). An unconfirmed date is an answer, not a failure; an
    EMPTY Yahoo reply is a failure, because yfinance swallows HTTP errors and returns nothing."""
    sys.path.insert(0, os.path.join(os.path.expanduser("~"), "stock-radar"))
    import options_memory as M
    import tv_calendar as T
    now = now or dt.datetime.now(T.NY)
    today = now.date()
    sess = [str(today + dt.timedelta(days=k)) for k in range(days) if _is_session(today + dt.timedelta(days=k))]
    for attempt in range(3):
        try:
            cal = (between or T.between)(today, today + dt.timedelta(days=SPAN - 1))
            break
        except Exception as e:
            print(f"earnings calendar: try {attempt + 1} of 3 failed ({type(e).__name__}: {e})")
            if attempt < 2:
                _time.sleep(3 * (attempt + 1))
    else:
        return [], [], 0, "failed", 0, sess

    def check(r):
        """(row, why not confirmed, could not be read)"""
        try:
            stamps, cdates = (yahoo or M._yahoo)(r["ticker"])
        except Exception as e:
            return r, [f"yahoo unavailable ({type(e).__name__})"], True
        if not stamps or not cdates:
            return r, ["yahoo unavailable (empty reply)"], True
        y = next((x.date().isoformat() for x in stamps if x.date() >= today), None)
        return dict(r, yahoo_date=y), T.agreement(r, stamps, cdates, now, M._reaction_day, M.reaction_from_time), False
    with ThreadPoolExecutor(4) as pool:
        got = list(pool.map(check, [r for r in cal if r["ticker"] in uni]))
    confirmed = [{k: r[k] for k in ("date", "ticker", "when")} for r, why, _ in got if not why and r["date"] in sess]
    unconfirmed = [dict(r, why="; ".join(why)) for r, why, err in got if why and (err or {r["date"], r["yahoo_date"]} & set(sess))]
    unread = sorted({r["date"] for r, _, err in got if err and r["date"] in sess})
    return (confirmed, unconfirmed, sum(r["date"] in sess for r in cal), "partial" if any(err for *_, err in got) else "ok",
            len(sess) - len(unread), unread)


def main():
    o, c, v = load()
    study = event_study(o, c, v)
    ours, unconfirmed, n_cal, cal_status, cal_ok, cal_failed = upcoming(set(c.columns))
    cal_err = len(cal_failed)
    out = {"built": dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"),
           "gap_threshold": GAP, "vol_threshold": VOLX,
           "event_study": study, "upcoming_universe": ours, "upcoming_unconfirmed": unconfirmed, "upcoming_all_count": n_cal, "calendar_status": cal_status, "calendar_days_ok": cal_ok, "calendar_days_err": cal_err, "calendar_days_failed": cal_failed}
    _rp = os.path.join(BASE, "reports", "earnings_radar.json")
    with open(_rp + ".tmp", "w") as _fh:   # write beside, then replace: the registrar never reads half a report
        json.dump(out, _fh, indent=1)
    os.replace(_rp + ".tmp", _rp)

    print(f"=== Earnings Radar — event study on {len(study)} names (15y) ===\n")
    # aggregate PEAD read
    up5 = [s["up"]["drift_5d"] for s in study.values() if s.get("up") and s["up"]["drift_5d"] is not None]
    dn5 = [s["down"]["drift_5d"] for s in study.values() if s.get("down") and s["down"]["drift_5d"] is not None]
    up_oc = [s["up"]["same_day_oc"] for s in study.values() if s.get("up")]
    dn_oc = [s["down"]["same_day_oc"] for s in study.values() if s.get("down")]
    print(f"Universe base rates (avg across names):")
    print(f"  after a BIG UP gap:   same-day open->close {np.mean(up_oc):+.2f}%   5d drift {np.mean(up5):+.2f}%")
    print(f"  after a BIG DOWN gap: same-day open->close {np.mean(dn_oc):+.2f}%   5d drift {np.mean(dn5):+.2f}%")
    print(f"\n=== Upcoming earnings in the universe (next 14 days): {len(ours)} ===")
    for r in ours:
        s = study.get(r["ticker"], {})
        line = f"  {r['date']} {r['ticker']:6s} {r['when']:18s}"
        if s:
            line += (f" | history: {s['n_events']} events, avg |gap| {s['avg_abs_gap']}%, "
                     f"{s['pct_gap_up']}% up")
            if s.get("up"):
                line += f" | up-gap 5d drift {s['up']['drift_5d']}%"
            if s.get("down"):
                line += f" | down-gap 5d drift {s['down']['drift_5d']}%"
        print(line)
        if s.get("peers"):
            print(f"           peers: {', '.join(p for p,_ in s['peers'])}")
    print(f"\n=== Report date not confirmed, so not a plan (EARN-020): {len(unconfirmed)} ===")
    for r in unconfirmed:
        print(f"  {r['ticker']:6s} tradingview {r['date']}, yahoo {r.get('yahoo_date') or 'no date'}: {r['why']}")
    print(f"  Limit: a name TradingView does not date within {SPAN} days is not seen at all.")
    print("\nBase rates, not advice. The earnings agent turns these into falsifiable paper")
    print("calls in the shared ledger — scored later, comparable against analysts/StockTrak.")


if __name__ == "__main__":
    main()
