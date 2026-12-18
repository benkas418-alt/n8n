"""Ticket at betPawa odds 5-6 (D137): which shape wins most often for the same odds.

Rules fixed before the run (18/12/2026), at the owner's request ("rentable au-dessus de 5-6
cotes et assez sûr"):
- Matches, probabilities, settlement and builder: as D128 (`ticket_rules_check.py`), seasons
  2023-24 to 2026-27 (to 16/12/2026), the owner's teams only.
- betPawa prices: the margin MEASURED on the owner's real betPawa prices (page Valeur, 18/12,
  258 prices): fair price under 1.30 -> 2.4 % below fair; 1.30 to 1.59 -> 5.5 %; 1.60 to 1.99
  -> 2.9 %; 2.00 or more -> 5 % (too few prices measured, old default kept).
- Win Bonus: betPawa now computes it per slip with no fixed table. Two real slips with 12
  legs at 1.20 or more paid 26-27 %, where the D67 table says 39 %. The D67 table is scaled by
  0.68 for every size (assumption; to replace by real slips).
- Shapes, all with total odds 5 or more (target of the owner: 5 to 6):
  REF  "5 en 3-5": the D128 shape, every market;
  S1   "courts 6-8": 6 to 8 legs, each priced 1.20 to 1.30 (cheapest band, bonus counts);
  S2   "courts 5-7": 5 to 7 legs, each priced 1.20 to 1.35;
  S3   "moyens 4-5": 4 to 5 legs, each priced 1.30 to 1.60.
- Measures: tickets, share won, return of 1000 FC staked on each ticket, longest losing run.
- A shape is "better" than REF only if the paired difference of return per day has a 95 %
  interval entirely above 0 AND is positive in at least 3 of the 4 seasons; the same test on
  the share won says which wins more often. Otherwise: no proven difference.

Run from football-intel/: python scripts/ticket_odds5_check.py <folder of SSSS_DIV.csv files>
"""

import math
import sys
from collections import defaultdict
from datetime import date
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import footintel.analysis.tickets as tk
from footintel.analysis.tickets import best_ticket, evaluate, match_legs

sys.path.insert(0, str(Path(__file__).parent))
import ticket_rules_check as d128

LAST_DAY = date(2026, 12, 16)
BONUS_SCALE = 0.68
tk.BONUS = {k: v * BONUS_SCALE for k, v in tk.BONUS_D67.items()}  # read by evaluate() in workers

SHAPES = [("REF 5 en 3-5", 3, 5, 1.0, 99.0), ("S1 courts 6-8", 6, 8, 1.20, 1.30),
          ("S2 courts 5-7", 5, 7, 1.20, 1.35), ("S3 moyens 4-5", 4, 5, 1.30, 1.60)]
TARGET = 5.0


def measured_margin(fair: float) -> float:
    if fair < 1.30:
        return .024
    if fair < 1.60:
        return .055
    if fair < 2.00:
        return .029
    return .05


def priced(x: dict) -> dict:
    fair = 1 / x["prob"]
    price = round(fair * (1 - measured_margin(fair)), 2)
    return x | {"price": price, "ev": x["prob"] * price - 1}


def run_day(args):
    day, matches = args
    pool = [priced({"match_id": m["id"], "kickoff_utc": None} | x) for m in matches for x in match_legs(m, {})]
    by_id = {m["id"]: m for m in matches}
    out = []
    for name, lo, hi, pmin, pmax in SHAPES:
        sub = [x for x in pool if pmin <= x["price"] <= pmax]
        if len({x["match_id"] for x in sub}) < lo:
            continue
        t = best_ticket(sub, lo, hi, min_odds=TARGET)
        if not t or t["odds"] < TARGET:
            continue
        chance = math.prod(d128.leg_chance(x["key"], by_id[x["match_id"]]) for x in t["legs"])
        ev, prob, odds = evaluate(t["legs"])
        payout = 1 + (ev + 1 - prob) / prob if prob else 0
        out.append({"day": day, "season": matches[0]["season"], "shape": name, "legs": len(t["legs"]),
                    "odds": odds, "announced": prob, "chance": chance, "payout": payout})
    return out


def main(folder: str) -> None:
    rows = [m for m in d128.load(Path(folder)) if d128.mine(m) and m["day"] <= LAST_DAY]
    days = defaultdict(list)
    for m in rows:
        days[m["day"]].append(m)
    print(f"{len(rows)} matches of the owner's teams on {len(days)} match days")
    with Pool() as p:
        results = [r for d in p.imap_unordered(run_day, sorted(days.items()), chunksize=4) for r in d]
    table = defaultdict(dict)
    for r in results:
        table[r["shape"]][r["day"]] = r
    print("\nshape | tickets | legs | odds | announced % | won % | return of 1000 FC [95 %] | longest losing run")
    for name, *_ in SHAPES:
        rs = list(table[name].values())
        ch = np.array([r["chance"] for r in rs])
        ret = np.array([r["chance"] * r["payout"] for r in rs])
        lo_, hi_ = d128.boot_ci(ret)
        print(f"{name:14s} | {len(rs):3d} | {np.mean([r['legs'] for r in rs]):.1f} | "
              f"{np.median([r['odds'] for r in rs]):.2f} | {np.mean([r['announced'] for r in rs])*100:5.1f} | "
              f"{ch.mean()*100:5.1f} | {ret.mean()*1000:5.0f} [{lo_*1000:.0f}-{hi_*1000:.0f}] | {d128.streak(ch):.0f}")
    base = table[SHAPES[0][0]]
    print("\nAgainst REF, paired by day:")
    for name, *_ in SHAPES[1:]:
        rs = table[name]
        common = sorted(set(rs) & set(base))
        for what, f in (("return", lambda r: r["chance"] * r["payout"]), ("won", lambda r: r["chance"])):
            d = np.array([f(rs[k]) - f(base[k]) for k in common])
            lo_, hi_ = d128.boot_ci(d)
            seasons = defaultdict(list)
            for k, v in zip(common, d, strict=True):
                seasons[rs[k]["season"]].append(v)
            plus = sum(np.mean(v) > 0 for v in seasons.values())
            verdict = "BETTER" if lo_ > 0 and plus >= 3 else "WORSE" if hi_ < 0 and plus <= 1 else "no proven difference"
            scale = 1000 if what == "return" else 100
            print(f"{name:14s} {what:6s}: {d.mean()*scale:+6.1f} [{lo_*scale:+.1f}, {hi_*scale:+.1f}] "
                  f"{plus}/{len(seasons)} seasons up, {len(common)} days -> {verdict}")


if __name__ == "__main__":
    main(sys.argv[1])
