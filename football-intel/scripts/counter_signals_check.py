"""Counter-signals check (D129): does a reversal signal really move matches away from what the
prices expect? Writes reference/counter_signals.json, the record shown next to each signal.

Rules fixed before the run (5/12/2026):
- Matches: Premier League, Bundesliga, Serie A, Liga, Ligue 1, seasons 2016-17 to 2026-27 (to
  4/12/2026), football-data.co.uk files. Expectation: pre-closing average prices, margin removed
  with the power method (D114), goal rates fitted to the 1X2 and over 2.5 (as the tickets do),
  first-half goals = the measured first-half share of all goals.
- Signals: `analysis/counter.SIGNALS`, thresholds in `counter.active` (fixed before the run).
  Each signal is tested only on its own listed outcomes. "Mène à la pause" stands in for "marque
  en premier" and "1UP": the files have no goal minutes.
- Effect: the signal's matches against the other eligible matches (same favourite threshold, same
  kind of team), residual = result - expectation, compared inside 5 bins of the expectation.
  95 % interval by bootstrap (2000 draws). Halves: 2016-17 to 2020-21 and 2021-22 to 2026-27.
- Status: "confirmé" if the interval excludes 0 and both halves go the same way; "piste" if both
  halves go the same way and the effect is at least 2 points (0.05 points per match for team
  points) but the interval includes 0; otherwise "bruit". Fewer than 150 matches: "bruit".
  About 25 signal-outcome pairs are tested: one "confirmé" by chance is possible; the halves
  rule is there to limit it.

Run from football-intel/: python scripts/counter_signals_check.py <folder of SSSS_DIV.csv files>
"""

import csv
import json
import sys
from datetime import date, datetime
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

from footintel.analysis import counter as C
from footintel.analysis.demargin import fair_probs

LEAGUES = {"E0": "ENG-PL", "D1": "GER-BL", "I1": "ITA-SA", "SP1": "ESP-LL", "F1": "FRA-L1"}
LAST_DAY = date(2026, 12, 4)
FIRST_HALF_SEASONS = {"1617", "1718", "1819", "1920", "2021"}


def _f(r, *names):
    for n in names:
        v = r.get(n)
        if v not in (None, ""):
            try:
                return float(v)
            except ValueError:
                pass
    return None


def load(folder: Path) -> pd.DataFrame:
    rows = []
    for path in sorted(folder.glob("*_*.csv")):
        season, div = path.stem.split("_")
        with path.open(encoding="utf-8-sig", errors="replace") as fh:
            for r in csv.DictReader(fh):
                if not r.get("Date") or not r.get("FTHG"):
                    continue
                prices = [_f(r, "AvgH", "BbAvH"), _f(r, "AvgD", "BbAvD"), _f(r, "AvgA", "BbAvA")]
                ou = [_f(r, "Avg>2.5", "BbAv>2.5"), _f(r, "Avg<2.5", "BbAv<2.5")]
                f = fair_probs(prices) if None not in prices else None
                fo = fair_probs(ou) if None not in ou else None
                day = datetime.strptime(r["Date"], "%d/%m/%Y" if len(r["Date"]) == 10 else "%d/%m/%y").date()
                if day > LAST_DAY:
                    continue
                rows.append({"match_id": len(rows), "kickoff_date": day, "season": season, "competition": LEAGUES[div],
                             "home": r["HomeTeam"], "away": r["AwayTeam"], "home_goals": _f(r, "FTHG"),
                             "away_goals": _f(r, "FTAG"), "ht_home_goals": _f(r, "HTHG"), "ht_away_goals": _f(r, "HTAG"),
                             "home_sot": _f(r, "HST"), "away_sot": _f(r, "AST"),
                             "p1": f[0] if f else np.nan, "px": f[1] if f else np.nan, "p2": f[2] if f else np.nan,
                             "p_over": fo[0] if fo else np.nan})
    return pd.DataFrame(rows)


def _rates(args):
    p1, p2, po = args
    if np.isnan(p1):
        return (np.nan, np.nan)
    return C.rates(p1, p2, None if np.isnan(po) else po)


def residual_rows(df: pd.DataFrame, f1: float) -> pd.DataFrame:
    """One row per (signal or base population, outcome, match side) with expectation and result."""
    out = []
    for r in df.to_dict("records"):
        if np.isnan(r["p1"]):
            continue
        sig = C.active(r)
        codes = {c for c, _ in sig}
        pf = max(r["p1"], r["p2"])
        fav = "h" if r["p1"] >= r["p2"] else "a"
        exp_m, obs_m = C.expected(r, "", f1), C.observed(r, "")
        # Favourite-based signals and their base population.
        for code, (who, _t, outcomes) in C.SIGNALS.items():
            if who in ("fav", "dog") and code != "bl_outsider_vs_top":
                if pf < C.FAVOURITE_MIN:
                    continue
                for o in outcomes:
                    if o in obs_m:
                        out.append((code, o, code in codes, r["season"], exp_m[o], obs_m[o]))
            elif code == "bl_outsider_vs_top":
                if r["competition"] != "GER-BL" or pf < C.FAVOURITE_MIN or np.isnan(r[f"rank_{fav}"]):
                    continue
                for o in outcomes:
                    if o in obs_m:
                        out.append((code, o, code in codes, r["season"], exp_m[o], obs_m[o]))
            elif code == "close_odds":
                for o in outcomes:
                    if o in obs_m:
                        out.append((code, o, code in codes, r["season"], exp_m[o], obs_m[o]))
        # Team-based owner signals: each side of each match is one case.
        for s in ("h", "a"):
            mine = {c for c, side in sig if side == s}
            exp_t, obs_t = C.expected(r, s, f1), C.observed(r, s)
            for code in ("fast_attack_vs_leaky", "fast_attack_wasteful_vs_leaky", "flat_track_bully"):
                if code == "flat_track_bully" and np.isnan(r[f"vs_top_{s}"]):
                    continue
                if code == "fast_attack_wasteful_vs_leaky" and "fast_attack_vs_leaky" not in mine:
                    continue  # compared with the other fast attacks against leaky defences
                for o in C.SIGNALS[code][2]:
                    src_e, src_o = (exp_t, obs_t) if o.startswith("team") else (exp_m, obs_m)
                    if o in src_o:
                        out.append((code, o, code in mine, r["season"], src_e[o], src_o[o]))
    return pd.DataFrame(out, columns=["signal", "outcome", "on", "season", "expected", "observed"])


def effect(g: pd.DataFrame, rng: np.random.Generator, n_boot: int = 2000) -> dict:
    g = g.assign(res=g["observed"] - g["expected"])
    edges = np.unique(np.quantile(g["expected"], [0, .2, .4, .6, .8, 1]))
    g = g.assign(bin=np.clip(np.searchsorted(edges, g["expected"], side="right") - 1, 0, max(len(edges) - 2, 0)))
    on, off = g[g["on"]], g[~g["on"]]

    def est(a: pd.DataFrame, b: pd.DataFrame) -> float:
        w = a["bin"].value_counts(normalize=True)
        mb = b.groupby("bin")["res"].mean()
        ma = a.groupby("bin")["res"].mean()
        return float(sum(w[k] * (ma[k] - mb.get(k, 0.0)) for k in w.index))

    eff = est(on, off)
    a_res, a_bin = on["res"].to_numpy(), on["bin"].to_numpy()
    b_res, b_bin = off["res"].to_numpy(), off["bin"].to_numpy()
    boots = []
    for _ in range(n_boot):
        ia = rng.integers(0, len(a_res), len(a_res))
        ib = rng.integers(0, len(b_res), len(b_res))
        boots.append(est(pd.DataFrame({"res": a_res[ia], "bin": a_bin[ia]}), pd.DataFrame({"res": b_res[ib], "bin": b_bin[ib]})))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    halves = [est(on[on["season"].isin(FIRST_HALF_SEASONS) == first], off[off["season"].isin(FIRST_HALF_SEASONS) == first])
              if len(on[on["season"].isin(FIRST_HALF_SEASONS) == first]) else float("nan") for first in (True, False)]
    return {"effect": round(eff, 4), "lo": round(float(lo), 4), "hi": round(float(hi), 4), "n": len(on),
            "halves": [round(h, 4) for h in halves], "expected": round(float(on["expected"].mean()), 4),
            "observed": round(float(on["observed"].mean()), 4)}


def status(rec: dict, outcome: str) -> str:
    same = all(np.sign(h) == np.sign(rec["effect"]) and not np.isnan(h) for h in rec["halves"])
    if rec["n"] < 150 or not same:
        return "bruit"
    if rec["lo"] > 0 or rec["hi"] < 0:
        return "confirmé"
    return "piste" if abs(rec["effect"]) >= (0.05 if outcome == "team_points" else 0.02) else "bruit"


def main(folder: str) -> None:
    df = load(Path(folder))
    played = df.dropna(subset=["ht_home_goals", "ht_away_goals"])
    f1 = float((played["ht_home_goals"] + played["ht_away_goals"]).sum() / (played["home_goals"] + played["away_goals"]).sum())
    print(f"{len(df)} matches, {df['p1'].notna().sum()} with prices; first-half share of goals {f1:.3f}")
    facts = C.team_facts(df)
    with Pool() as p:
        lam = p.map(_rates, list(zip(facts["p1"], facts["p2"], facts["p_over"], strict=True)), chunksize=200)
    facts["lh"], facts["la"] = [x[0] for x in lam], [x[1] for x in lam]
    rows = residual_rows(facts, f1)
    rng = np.random.default_rng(0)
    records: dict = {"_meta": {"first_half_share": round(f1, 4), "seasons": "2016-17 to 2026-27", "matches": len(df),
                               "made": "2026-12-05", "script": "scripts/counter_signals_check.py"}}
    print("\nsignal | outcome | matches | expected % | seen % | effect (pts) [95 %] | halves | status")
    for (code, outcome), g in rows.groupby(["signal", "outcome"], sort=False):
        if g["on"].sum() == 0:
            continue
        rec = effect(g, rng)
        rec["status"] = status(rec, outcome)
        records.setdefault(code, {})[outcome] = rec
        k = 1 if outcome == "team_points" else 100
        print(f"{code:30s} {outcome:13s} {rec['n']:6d} | {rec['expected']*k:6.1f} | {rec['observed']*k:6.1f} | "
              f"{rec['effect']*k:+6.2f} [{rec['lo']*k:+.2f}, {rec['hi']*k:+.2f}] | "
              f"{rec['halves'][0]*k:+.2f} / {rec['halves'][1]*k:+.2f} | {rec['status']}")
    C.RECORDS.write_text(json.dumps(records, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nwritten {C.RECORDS}")


if __name__ == "__main__":
    main(sys.argv[1])
