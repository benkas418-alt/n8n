"""Leg calibration (D140): does each kind of bet win as often as the site announces?

Rules fixed before the run (19/12/2026), for check 2 of the reasoned ticket ("le passé confirme"):
- Matches: Premier League, Bundesliga, Serie A, Liga, Ligue 1, seasons 2016-17 to 2026-27 (to
  17/12/2026), football-data.co.uk files, every match (the formulas are the same for every team).
- Probabilities: average prices before kick-off (Avg..., else BbAv... in older files), margin
  removed with the power method (D114), then `tickets.match_legs` exactly as on the site.
- Settlement: exact on the final score; first goal, 1UP, 2UP and DC 1UP from the half-time and
  final scores, goals in random order inside each half (as D128).
- Cells: kind of bet (seen from the favourite: "1UP favori", "1UP outsider", ...) x band of
  announced chance (10 points). Per cell: legs, mean announced, share won, difference and its
  95 % interval (bootstrap over legs, one leg per match and key).
- Verdict per cell: "surestimé" if the interval is entirely below 0, "sous-estimé" if entirely
  above 0, "conforme" otherwise; "trop peu" under 200 legs. Check 2 passes for "conforme" and
  "sous-estimé" only.

Run from football-intel/: python scripts/leg_calibration_check.py <folder of SSSS_DIV.csv files>
Writes reference/leg_calibration.json.
"""

import csv
import json
import sys
from collections import defaultdict
from datetime import date, datetime
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from footintel.analysis.demargin import fair_probs
from footintel.analysis.tickets import cell_of, match_legs

sys.path.insert(0, str(Path(__file__).parent))
import ticket_rules_check as d128

LAST_DAY = date(2026, 12, 17)
OUT = Path(__file__).resolve().parents[1] / "reference" / "leg_calibration.json"


def load(folder: Path) -> list[dict]:
    rows = []
    for path in sorted(folder.glob("*_*.csv")):
        div = path.stem.split("_")[1]
        if div not in d128.LEAGUES:
            continue
        with path.open(encoding="utf-8-sig", errors="replace") as fh:
            for r in csv.DictReader(fh):
                try:
                    hg, ag, hh, ha = (int(r[k]) for k in ("FTHG", "FTAG", "HTHG", "HTAG"))
                    pre = "Avg" if r.get("AvgH") else "BbAv"
                    prices = [float(r[f"{pre}{k}"]) for k in ("H", "D", "A")]
                    ou = [float(r[f"{pre}>2.5"]), float(r[f"{pre}<2.5"])]
                    day = datetime.strptime(r["Date"], "%d/%m/%Y" if len(r["Date"]) == 10 else "%d/%m/%y").date()
                except (KeyError, ValueError, TypeError):
                    continue
                f, fo = fair_probs(prices), fair_probs(ou)
                if not f or not fo or day > LAST_DAY:
                    continue
                rows.append({"season": path.name.split("_")[0], "home": r["HomeTeam"], "away": r["AwayTeam"], "p1": f[0], "p2": f[2], "p_over": fo[0],
                             "hg": hg, "ag": ag, "hh": hh, "ha": ha})
    return rows


def run(m: dict) -> list[tuple]:
    out = []
    for x in match_legs(m, {}):
        out.append((cell_of(x["key"], x["prob"], m["p1"], m["p2"]), x["prob"], d128.leg_chance(x["key"], m)))
    return out


def main(folder: str) -> None:
    rows = load(Path(folder))
    print(f"{len(rows)} matches")
    with Pool() as p:
        legs = [x for r in p.imap_unordered(run, rows, chunksize=64) for x in r]
    cells = defaultdict(list)
    for cell, prob, won in legs:
        cells[cell].append((prob, won))
    rng = np.random.default_rng(0)
    table = {}
    for cell in sorted(cells):
        a = np.array(cells[cell])
        diff = a[:, 1] - a[:, 0]
        n = len(a)
        if n < 200:
            verdict, ci = "trop peu", None
        else:
            means = [diff[rng.integers(0, n, n)].mean() for _ in range(2000)]
            ci = [float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))]
            verdict = "surestimé" if ci[1] < 0 else "sous-estimé" if ci[0] > 0 else "conforme"
        table[cell] = {"n": n, "announced": round(float(a[:, 0].mean()), 4), "won": round(float(a[:, 1].mean()), 4),
                       "ci": [round(c, 4) for c in ci] if ci else None, "verdict": verdict}
        print(f"{cell:28s} {n:6d} announced {a[:, 0].mean()*100:5.1f} won {a[:, 1].mean()*100:5.1f} -> {verdict}")
    OUT.write_text(json.dumps({"made": "2026-12-19", "matches": len(rows), "cells": table}, ensure_ascii=False, indent=1))
    print(f"written {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
