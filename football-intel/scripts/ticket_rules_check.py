"""Ticket rules check (D128): which way of building tickets keeps the most of the stake.

Rules fixed before the run (3/12/2026):
- Matches: Premier League, Bundesliga, Serie A, Liga, Ligue 1, seasons 2023-24 to 2026-27
  (to 2/12/2026), football-data.co.uk files. Only the owner's teams (`FOLLOWED`), without
  `NOT_IN_TICKETS_TEAMS`, as on the site. One ticket per rule and per match day.
- Probabilities: pre-closing average prices (AvgH/D/A, Avg>2.5), margin removed with the power
  method (D114), then `tickets.probabilities` as on the site. Prices: betPawa estimates
  (`tickets.margin`), as on the site when no price is read. Win Bonus as `tickets.evaluate`.
- Builder: `tickets.best_ticket`, unchanged; only the target odds, the number of selections and
  the allowed markets change.
- Settlement: exact on the final score; first goal, 1UP, 2UP and DC 1UP from the half-time and
  final scores, goals in random order inside each half (the files have no goal minutes). A
  ticket counts as the product of its legs' chances given the scores.
- Measures per rule: tickets, share won, return of 1000 FC staked on each ticket (payout with
  Win Bonus), chance announced by the builder against the share won, longest losing streak
  (median of 2000 draws).
- Reference: the site's tickets (A 5, B 6-9, C 12-15 selections at odds 10 or more; D 2-3 at
  2.5 or more), all markets. A rule is "better" than the reference with the same target odds
  only if the paired difference of return per match day has a 95 % interval entirely above 0
  (bootstrap over days) AND is positive in at least 3 of the 4 seasons. Otherwise: no proven
  difference, and the choice is the owner's (how often he wants to win).

Run from football-intel/: python scripts/ticket_rules_check.py <folder of SSSS_DIV.csv files>
"""

import csv
import math
import sys
from collections import defaultdict
from datetime import date, datetime
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from footintel.analysis.bilan import settle
from footintel.analysis.demargin import fair_probs
from footintel.analysis.tickets import (NOT_IN_TICKETS_TEAMS, _team_followed, best_ticket, evaluate,
                                        match_legs)

LEAGUES = {"E0": "ENG-PL", "D1": "GER-BL", "I1": "ITA-SA", "SP1": "ESP-LL", "F1": "FRA-L1"}
LOW_MARGIN = {"1X", "X2", "X", "DC1UP_1X", "DC1UP_X2", "DC1UP_12", "BTTS_N", "-1.5", "-2.5", "-3.5"}
MARKETS = {
    "tous": lambda k: True,
    "sans BTTS oui ni 2UP": lambda k: k != "BTTS_Y" and not k.startswith("2UP"),
    "faible marge": lambda k: k in LOW_MARGIN,
}
# (name, target odds, fewest, most legs)
SHAPES = [("D site", 2.5, 2, 3), ("2,5 en 3-4", 2.5, 3, 4), ("5 en 3-5", 5, 3, 5), ("5 en 5", 5, 5, 5),
          ("A site", 10, 5, 5), ("B site", 10, 6, 9), ("C site", 10, 12, 15), ("20 en 6-9", 20, 6, 9),
          ("20 en 12-15", 20, 12, 15)]
REFERENCE = {2.5: "D site", 5: None, 10: ("A site", "B site", "C site"), 20: None}


def season_of(path: Path) -> str:
    return path.name.split("_")[0]


def load(folder: Path) -> list[dict]:
    rows = []
    for path in sorted(folder.glob("*_*.csv")):
        div = path.stem.split("_")[1]
        with path.open(encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                try:
                    hg, ag, hh, ha = (int(r[k]) for k in ("FTHG", "FTAG", "HTHG", "HTAG"))
                    prices = [float(r[k]) for k in ("AvgH", "AvgD", "AvgA")]
                    ou = [float(r["Avg>2.5"]), float(r["Avg<2.5"])]
                except (KeyError, ValueError):
                    continue
                f = fair_probs(prices)
                fo = fair_probs(ou)
                if not f or not fo:
                    continue
                day = datetime.strptime(r["Date"], "%d/%m/%Y" if len(r["Date"]) == 10 else "%d/%m/%y").date()
                if day > date(2026, 12, 2):
                    continue
                rows.append({"id": len(rows), "season": season_of(path), "day": day, "competition": LEAGUES[div],
                             "home": r["HomeTeam"], "away": r["AwayTeam"], "p1": f[0], "p2": f[2], "p_over": fo[0],
                             "hg": hg, "ag": ag, "hh": hh, "ha": ha, "kickoff_utc": None})
    return rows


def leg_chance(key: str, m: dict) -> float:
    """1 won, 0 lost; for path markets the chance given the half-time and final scores."""
    known = settle(key, m["hg"], m["ag"], None)
    if known is not None:
        return float(known)
    first = [(m["hh"], m["ha"]), (m["hg"] - m["hh"], m["ag"] - m["ha"])]
    halves = []
    for h, a in first:
        n = h + a
        halves.append([["H" if i in pos else "A" for i in range(n)] for pos in combinations(range(n), h)])
    wins = [settle(key, m["hg"], m["ag"], g1 + g2) for g1 in halves[0] for g2 in halves[1]]
    return sum(wins) / len(wins)


def mine(m: dict) -> bool:
    return (_team_followed(m["home"], m["competition"]) or _team_followed(m["away"], m["competition"])) \
        and not {m["home"], m["away"]} & NOT_IN_TICKETS_TEAMS


def run_day(args):
    day, matches = args
    pool = []
    for m in matches:
        for x in match_legs(m, {}):
            pool.append({"match_id": m["id"], "kickoff_utc": None} | x)
    by_id = {m["id"]: m for m in matches}
    out = []
    for mname, allowed in MARKETS.items():
        sub = [x for x in pool if allowed(x["key"])]
        for sname, target, lo, hi in SHAPES:
            if len({x["match_id"] for x in sub}) < lo:
                continue
            t = best_ticket(sub, lo, hi, min_odds=target)
            if not t:
                continue
            chance = math.prod(leg_chance(x["key"], by_id[x["match_id"]]) for x in t["legs"])
            ev, prob, odds = evaluate(t["legs"])
            payout_if_won = 1 + (ev + 1 - prob) / prob if prob else 0  # stake units, Win Bonus included
            out.append({"day": day, "season": matches[0]["season"], "markets": mname, "shape": sname,
                        "target": target, "legs": len(t["legs"]), "odds": odds, "announced": prob,
                        "chance": chance, "payout": payout_if_won})
    return out


def boot_ci(x: np.ndarray, n: int = 4000, seed: int = 0) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    means = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(n)]
    return tuple(np.percentile(means, [2.5, 97.5]))


def streak(chances: np.ndarray, n: int = 2000, seed: int = 1) -> float:
    rng = np.random.default_rng(seed)
    longest = []
    for _ in range(n):
        won = rng.random(len(chances)) < chances
        run = best = 0
        for w in won:
            run = 0 if w else run + 1
            best = max(best, run)
        longest.append(best)
    return float(np.median(longest))


def main(folder: str) -> None:
    rows = [m for m in load(Path(folder)) if mine(m)]
    days = defaultdict(list)
    for m in rows:
        days[m["day"]].append(m)
    print(f"{len(rows)} matches of the owner's teams on {len(days)} match days")
    with Pool() as p:
        results = [r for day in p.imap_unordered(run_day, sorted(days.items()), chunksize=4) for r in day]
    by_rule = defaultdict(list)
    for r in results:
        by_rule[(r["markets"], r["shape"])].append(r)
    print("\nrule | tickets | announced % | won % | return of 1000 FC | longest losing run")
    table = {}
    for (mk, sh), rs in sorted(by_rule.items(), key=lambda kv: (kv[1][0]["target"], kv[0][1], kv[0][0])):
        ch = np.array([r["chance"] for r in rs])
        ret = np.array([r["chance"] * r["payout"] for r in rs])
        lo_, hi_ = boot_ci(ret)
        table[(mk, sh)] = {r["day"]: r for r in rs}
        print(f"{sh:12s} {mk:22s} | {len(rs):4d} | {np.mean([r['announced'] for r in rs])*100:5.1f} | "
              f"{ch.mean()*100:5.1f} | {ret.mean()*1000:6.0f} [{lo_*1000:.0f}-{hi_*1000:.0f}] | {streak(ch):.0f}")
    print("\nAgainst the site's ticket with the same target odds (paired by day, all markets):")
    for (mk, sh), rs in sorted(table.items()):
        target = next(iter(rs.values()))["target"]
        refs = REFERENCE.get(target)
        refs = (refs,) if isinstance(refs, str) else refs or ()
        for ref in refs:
            base = table.get(("tous", ref))
            if not base or (mk, sh) == ("tous", ref):
                continue
            common = sorted(set(rs) & set(base))
            if len(common) < 30:
                continue
            d = np.array([rs[k]["chance"] * rs[k]["payout"] - base[k]["chance"] * base[k]["payout"] for k in common])
            lo_, hi_ = boot_ci(d)
            seasons = defaultdict(list)
            for k, v in zip(common, d, strict=True):
                seasons[rs[k]["season"]].append(v)
            plus = sum(np.mean(v) > 0 for v in seasons.values())
            verdict = "BETTER" if lo_ > 0 and plus >= 3 else "WORSE" if hi_ < 0 and plus <= 1 else "no proven difference"
            print(f"{sh:12s} {mk:22s} vs {ref}: {d.mean()*1000:+5.0f} FC per 1000 "
                  f"[{lo_*1000:+.0f}, {hi_*1000:+.0f}], {plus}/{len(seasons)} seasons up, {len(common)} days -> {verdict}")


if __name__ == "__main__":
    main(sys.argv[1])
