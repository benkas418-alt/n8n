"""Tickets du jour (D69): three betPawa combos per match day, every market considered.

For each match, every selection the owner plays on betPawa gets a probability from the
bookmakers' 1X2 and over 2.5 (margin removed), through independent Poisson goal rates with
goals in random order (D58, D66): 1X2, double chance, 1UP, 2UP, double chance 1UP and 2UP
(early payout at a one- or two-goal lead, else the final result), first goal, BTTS, over and
under 1.5, 2.5 and 3.5.

The betPawa price is the one read on the owner's screenshots (reference/betpawa_prices.csv)
when known, else an estimate: the fair price less the margin measured for that market
(docs/RESULTS.md: 403 matches against Pinnacle; 1UP and double chance 1UP from RDC prices).
A ticket is the combination with the best chance of winning among those with total odds of
10 or more and an expected value, Win Bonus included (D67), above a floor. Not a forecast of
profit: the model has no proven edge, and estimated prices must be checked on betPawa.
"""

import csv
import math
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

# Phase 1 (D131): the selection probabilities live in derived.py, the only formula.
from footintel.analysis.derived import dc_up  # noqa: F401
from footintel.analysis.derived import selections as probabilities

JOURNAL = Path(__file__).resolve().parents[3] / "reference" / "betpawa_prices.csv"
# Lubumbashi time (UTC+2): a match belongs to the owner's local day.
LOCAL_OFFSET = timedelta(hours=2)
MIN_ODDS = 10.0
# (tag, name, fewest legs, most legs, lowest total odds). D80: each leg loses betPawa's margin,
# so a short ticket keeps more of the stake on average than a long one, even with the Win Bonus.
SIZES_V1 = (("A", "Restreint", 5, 5, MIN_ODDS), ("B", "Large", 6, 9, MIN_ODDS), ("C", "Très large", 12, 15, MIN_ODDS),
            ("D", "Court", 2, 3, 2.5))
# D137: the owner wants odds 5 to 6 that win often enough. Odds 5 in 3 to 5 legs won about one
# ticket in five on 2023-2026 and kept the stake (scripts/ticket_odds5_check.py); shown first.
SIZES = (("E", "Cote 5", 3, 5, 5.0),) + SIZES_V1
# The owner's followed teams; the site reads them through /settings (owner_settings).
FOLLOWED = {"ENG-PL": "*", "GER-BL": "*", "ITA-SA": {"Lazio", "Inter", "Milan", "Como", "Bologna"},
            "ESP-LL": {"Barcelona", "Ath Madrid", "Real Madrid", "Villarreal", "Betis"}, "FRA-L1": {"Paris SG"}}
# D96: teams the owner finds too unstable. Their matches stay in Matchs and "my teams", but no
# ticket takes a selection from a match they play, whoever the opponent is.
NOT_IN_TICKETS_TEAMS = {"Man City", "Chelsea", "Aston Villa"}
# Win Bonus of betPawa RDC by number of selections priced 1.20 or more (D67).
BONUS_D67 = {3: .04, 4: .07, 5: .12, 6: .17, 7: .21, 8: .25, 9: .27, 10: .32, 11: .34, 12: .39, 13: .44,
             14: .49, 15: .53, 16: .58}
# D137: betPawa now computes the bonus per slip, with no table. Two real slips with 12 legs at
# 1.20 or more paid 26-27 %, not 39 %: the D67 table scaled by 0.68 until more slips are read.
BONUS = {k: round(v * 0.68, 3) for k, v in BONUS_D67.items()}
BONUS_MIN_ODDS = 1.2
# Share of the fair price that betPawa keeps, by market (docs/RESULTS.md, 2026-10-30).
MARGIN = {"1": .065, "2": .07, "X": .019, "1X": .038, "X2": .045, "12": .066, "BTTS_Y": .095,
          "BTTS_N": .044, "1UP": .053, "FG": .051, "DC1UP": .035, "DC2UP": .035, "over": .066, "under": .031}
LABELS = {"1": "Victoire {h}", "X": "Match nul", "2": "Victoire {a}", "1X": "Double chance {h} ou nul",
          "X2": "Double chance {a} ou nul", "12": "Double chance {h} ou {a} (pas de nul)", "1UP_1": "1UP {h}",
          "1UP_2": "1UP {a}", "2UP_1": "2UP {h}", "2UP_2": "2UP {a}", "DC1UP_1X": "DC 1UP {h} ou nul",
          "DC1UP_X2": "DC 1UP {a} ou nul", "DC1UP_12": "DC 1UP {h} ou {a} (pas de nul)", "DC2UP_1X": "DC 2UP {h} ou nul",
          "DC2UP_X2": "DC 2UP {a} ou nul", "DC2UP_12": "DC 2UP {h} ou {a} (pas de nul)", "FG_1": "{h} marque en premier",
          "FG_2": "{a} marque en premier", "BTTS_Y": "Les deux marquent", "BTTS_N": "Les deux ne marquent pas"}
# D139: "Les deux ne marquent pas" read as "no goal at all". Builders before 3 keep the old words.
LABELS_V1 = LABELS
LABELS = LABELS_V1 | {"BTTS_Y": "Les deux équipes marquent", "BTTS_N": "Au moins une équipe ne marque pas"}
# Builder versions: saved ticket inputs name theirs, so a past day is rebuilt exactly (D130).
# D140: the reasoned ticket R takes only selections that pass the four checks (analysis/checks.py).
SIZES_R = (("R", "Raisonné", 3, 6, 5.0),) + SIZES
# Version 4 adds the four checks and a reason to every selection (D140).
# (sizes, bonus, labels, checks, corrected BTTS): version 5 corrects "both teams score" (D141).
BUILDERS = {"1": (SIZES_V1, BONUS_D67, LABELS_V1, False, False), "2": (SIZES, BONUS, LABELS_V1, False, False),
            "3": (SIZES, BONUS, LABELS, False, False), "4": (SIZES_R, BONUS, LABELS, True, False),
            "5": (SIZES_R, BONUS, LABELS, True, True)}
BUILDER = "5"
# Journal market and selection -> key of this module.
JOURNAL_KEYS = {("1X2", "H"): "1", ("1X2", "D"): "X", ("1X2", "A"): "2", ("DC", "1X"): "1X", ("DC", "X2"): "X2",
                ("DC", "12"): "12", ("1UP", "1"): "1UP_1", ("1UP", "2"): "1UP_2", ("2UP", "1"): "2UP_1",
                ("2UP", "2"): "2UP_2", ("DC1UP", "1X"): "DC1UP_1X", ("DC1UP", "X2"): "DC1UP_X2",
                ("DC1UP", "12"): "DC1UP_12", ("FG", "1"): "FG_1", ("FG", "2"): "FG_2", ("BTTS", "Y"): "BTTS_Y",
                ("BTTS", "N"): "BTTS_N", ("OU2.5", "O"): "+2.5", ("OU2.5", "U"): "-2.5",
                ("OU1.5", "O"): "+1.5", ("OU1.5", "U"): "-1.5", ("OU3.5", "O"): "+3.5", ("OU3.5", "U"): "-3.5"}


def margin(key: str, prob: float) -> float:
    if key.startswith("2UP"):
        # Moderate favourites' 2UP is priced near fair; heavy favourites' is not (RESULTS.md).
        return .06 if prob > .65 else .012
    if key[0] in "+-":
        return MARGIN["over" if key[0] == "+" else "under"]
    return MARGIN.get(key, MARGIN.get(key.split("_")[0], .05))


def cell_of(key: str, prob: float, p1: float, p2: float) -> str:
    """D140: the kind of bet seen from the favourite, and its 10-point band of chance, e.g.
    "1UP favori 70-80" (key of reference/leg_calibration.json)."""
    fav = "1" if p1 >= p2 else "2"
    side = {"1": "1", "2": "2", "1X": "1", "X2": "2"}.get(key) or (key[-1] if key[-2:] in ("_1", "_2") else None)
    who = None if side is None else ("favori" if side == fav else "outsider")
    if key in ("1", "2"):
        kind = f"victoire {who}"
    elif key in ("1X", "X2"):
        kind = f"double chance {who} ou nul"
    elif key.startswith("DC1UP_") and key != "DC1UP_12":
        kind = f"DC 1UP {'favori' if key == ('DC1UP_1X' if fav == '1' else 'DC1UP_X2') else 'outsider'} ou nul"
    elif who:
        kind = f"{key.split('_')[0]} {who}"
    else:
        kind = {"X": "nul", "12": "pas de nul", "DC1UP_12": "DC 1UP pas de nul"}.get(key, key)
    lo = min(int(prob * 10), 9) * 10
    return f"{kind} {lo}-{lo + 10}"


def label(key: str, home: str, away: str, labels: dict | None = None) -> str:
    if key[0] in "+-":
        return f"{'Plus' if key[0] == '+' else 'Moins'} de {key[1:].replace('.', ',')} buts"
    return (LABELS if labels is None else labels)[key].format(h=home, a=away)


def load_journal(path: Path = JOURNAL, pasted: list[dict] | None = None) -> dict[tuple[str, str, str], float]:
    """Latest betPawa price per (home, away, key) from the owner's screenshots and, since D135,
    the pages he pasted on the site (linked to matches each morning)."""
    if pasted is None:
        from footintel.analysis.betpawa_paste import pasted_rows

        pasted = pasted_rows()
    rows: list[dict] = []
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
    latest: dict[tuple[str, str, str], tuple[str, float]] = {}
    for r in rows + pasted:
        key = JOURNAL_KEYS.get((r["market"].upper(), r["selection"].upper()))
        if key is None:
            continue
        k = (r["home"], r["away"], key)
        if k not in latest or r["captured_at"] >= latest[k][0]:
            latest[k] = (r["captured_at"], float(r["price"]))
    return {k: v for k, (_, v) in latest.items()}


def _team_followed(team: str, league: str | None) -> bool:
    teams = FOLLOWED.get(league)
    return teams == "*" or bool(teams and team in teams)


# National teams (D83, D84): every match with bookmaker prices, and every match of these teams,
# priced or not. Names as in the results file (connectors/international.py).
NATIONAL_ALWAYS = {
    "DR Congo", "France", "Spain", "Netherlands", "Italy", "Germany", "England", "Portugal",
    "Argentina", "Uruguay", "United States", "Brazil", "Norway", "Denmark", "Switzerland",
    "Morocco", "Egypt", "Senegal", "Nigeria", "Ivory Coast", "Algeria", "Japan", "Mexico",
    "Chile", "Greece",
}


# The market the owner plays most in each league (betting habits, 2026-10-30), for the site.
OWNER_MARKETS = {"ENG-PL": "fg", "GER-BL": "btts", "ITA-SA": "fg", "ESP-LL": "fg", "FRA-L1": "fg"}


def owner_settings() -> dict:
    """The one list of the owner's teams, read by the site too (no copy in the JavaScript)."""
    return {"followed": {k: v if v == "*" else sorted(v) for k, v in FOLLOWED.items()},
            "markets": OWNER_MARKETS, "national_always": sorted(NATIONAL_ALWAYS)}


def national_followed(m: dict) -> bool:
    """A national-team match the owner follows: priced by the bookmakers (Nations League, World
    Cup, Euro, AFCON...), or played by one of his teams. Other friendlies without prices stay
    out: nothing checks the young national model against them."""
    return m.get("source") == "marché" or bool({m["home"], m["away"]} & NATIONAL_ALWAYS)


def is_followed(m: dict) -> bool:
    """A followed team plays, in any competition: its domestic league (home_league,
    away_league) decides, so Dortmund counts in the Champions League too. National teams
    follow their own rule (national_followed)."""
    if str(m.get("competition", "")).startswith("INT-"):
        return national_followed(m)
    return (_team_followed(m["home"], m.get("home_league") or m["competition"])
            or _team_followed(m["away"], m.get("away_league") or m["competition"]))


# Markets kept out of the tickets at the owner's request (D95). Bilan still settles old tickets.
NOT_IN_TICKETS = ("DC2UP",)


def match_legs(m: dict, journal: dict, labels: dict | None = None, btts_fix: bool = True) -> list[dict]:
    """Every selection of one match with its probability, fair odds and betPawa price,
    best first (probability net of the betPawa margin)."""
    probs = probabilities(m["p1"], m["p2"], m.get("p_over"), btts_fix)
    legs = []
    for key, p in probs.items():
        if p <= 0.02 or key.split("_")[0] in NOT_IN_TICKETS:
            continue
        known = journal.get((m["home"], m["away"], key))
        price = known or round(1 / p * (1 - margin(key, p)), 2)
        legs.append({"key": key, "label": label(key, m["home"], m["away"], labels), "prob": round(p, 4),
                     "fair": round(1 / p, 2), "price": price, "known": known is not None,
                     "ev": round(price * p - 1, 4)})
    return sorted(legs, key=lambda x: -x["prob"] * (1 + min(x["ev"], 0)))


def _family(key: str) -> str:
    return key[0] if key[0] in "+-" else key.split("_")[0] if "_" in key else ("DC" if len(key) == 2 else "1X2")


def evaluate(legs: list[dict], table: dict | None = None) -> tuple[float, float, float]:
    """Expected value with the Win Bonus, probability and total odds of a combo."""
    table = BONUS if table is None else table
    prob = math.prod(x["prob"] for x in legs)
    odds = math.prod(x["price"] for x in legs)
    eligible = sum(x["price"] >= BONUS_MIN_ODDS for x in legs)
    bonus = table.get(min(eligible, 16), 0) if eligible >= 3 else 0
    return prob * (1 + (odds - 1) * (1 + bonus)) - 1, prob, odds


def best_ticket(pool: list[dict], n_min: int, n_max: int, beam: int = 200,
                min_odds: float = MIN_ODDS, bonus: dict | None = None) -> dict | None:
    """Beam search over one selection per match: the most likely combo with total odds of
    `min_odds` or more, no market family repeated more than about a third of the legs, and
    an expected value above -6 % (else the best expected value found)."""
    legs = [x for x in pool if x["ev"] > -0.05 and 1.2 <= x["price"] <= 4.0 and x["prob"] >= 0.3]
    best = fallback = None
    states: list[list[dict]] = [[]]
    for n in range(1, n_max + 1):
        pace = math.log(min_odds) * n / n_min
        cand = []
        for st in states:
            used = {x["match_id"] for x in st}
            fam = Counter(_family(x["key"]) for x in st)
            for x in legs:
                if x["match_id"] in used or fam[_family(x["key"])] >= max(2, math.ceil(n_max / 3)):
                    continue
                ns = st + [x]
                ev, prob, odds = evaluate(ns, bonus)
                # Most likely first, but a combo behind the pace towards min_odds is penalised.
                cand.append((math.log(prob) - 6 * max(0.0, pace - math.log(odds)) + 0.5 * ev, ns))
        cand.sort(key=lambda c: -c[0])
        seen: set = set()
        states = []
        for _, st in cand:
            sig = frozenset((x["match_id"], x["key"]) for x in st)
            if sig not in seen:
                seen.add(sig)
                states.append(st)
            if len(states) >= beam:
                break
        if n >= n_min:
            for st in states:
                ev, prob, odds = evaluate(st, bonus)
                if odds < min_odds:
                    continue
                if ev > -0.06 and (best is None or prob > best[1]):
                    best = (ev, prob, odds, st)
                if fallback is None or ev > fallback[0]:
                    fallback = (ev, prob, odds, st)
    pick = best or fallback
    if pick is None:
        return None
    ev, prob, odds, st = pick
    return {"ev": round(ev, 4), "prob": round(prob, 5), "odds": round(odds, 2),
            "legs": sorted(st, key=lambda x: x["kickoff_utc"] or "")}


def local_day(m: dict) -> date:
    k = m.get("kickoff_utc")
    if not k:
        return m["kickoff_date"] if isinstance(m["kickoff_date"], date) else date.fromisoformat(str(m["kickoff_date"]))
    t = k if isinstance(k, datetime) else datetime.fromisoformat(str(k).replace("Z", "+00:00"))
    return (t + LOCAL_OFFSET).date()


def day_tickets(matches: list[dict], journal: dict, today: date, n_days: int = 2,
                builder: str = BUILDER) -> list[dict]:
    """Tickets A, B and C for the next `n_days` local days with matches, built from the
    owner's teams only. A size with too few of their matches is listed in `missing`."""
    by_day: dict[date, list[dict]] = {}
    for m in matches:
        d = local_day(m)
        if d >= today:
            by_day.setdefault(d, []).append(m)
    out = []
    for d in sorted(by_day)[:n_days]:
        rows = []
        for m in sorted(by_day[d], key=lambda m: str(m.get("kickoff_utc") or "")):
            legs = match_legs(m, journal, BUILDERS[builder][2], BUILDERS[builder][4])
            if BUILDERS[builder][3]:
                from footintel.analysis.checks import MEASURED_MARGIN, against, check, market_family

                # D140: an estimated price uses the margin measured on the owner's real betPawa
                # prices when there is one, as check 4 does; prices read on betPawa stay as read.
                for x in legs:
                    mg = MEASURED_MARGIN.get(market_family(x["key"]))
                    if not x["known"] and mg is not None:
                        x["price"] = round(1 / x["prob"] * (1 - mg), 2)
                        x["ev"] = round(x["price"] * x["prob"] - 1, 4)
                counter = against(m.get("counter") or [], "h" if m["p1"] >= m["p2"] else "a")
                legs = [x | check(x, m, cell_of(x["key"], x["prob"], m["p1"], m["p2"]), counter,
                                  margin(x["key"], x["prob"])) for x in legs]
            base = {"match_id": m["id"], "match": f"{m['home']} – {m['away']}", "kickoff_utc": m.get("kickoff_utc"),
                    "competition": m["competition"], "followed": is_followed(m), "source": m.get("source", "marché"),
                    "scenarios": m.get("scenarios", []), "p1": m["p1"], "p2": m["p2"],
                    "ticket_ok": not {m["home"], m["away"]} & NOT_IN_TICKETS_TEAMS}
            rows.append(base | {"alternatives": legs})
        pool_all = [{k: v for k, v in r.items() if k not in ("alternatives", "scenarios")} | x for r in rows for x in r["alternatives"]]
        # Tickets use the owner's teams only; a size needs that many of their matches.
        pool_mine = [x for x in pool_all if x["followed"] and x["ticket_ok"]]
        n_mine = len({x["match_id"] for x in pool_mine})
        tickets, missing = [], []
        sizes, bonus = BUILDERS[builder][:2]
        for tag, name, lo, hi, min_odds in sizes:
            pool = [x for x in pool_mine if x.get("ok")] if tag == "R" else pool_mine
            n_pool = len({x["match_id"] for x in pool})
            t = best_ticket(pool, lo, hi, min_odds=min_odds, bonus=bonus) if n_pool >= lo else None
            if t:
                tickets.append({"tag": tag, "name": name, "size": [lo, hi]} | t)
            else:
                missing.append({"tag": tag, "name": name, "needs": lo} | ({"why": "checks"} if tag == "R" else {}))
        # Shown: the 12 best alternatives of each match, plus any selection a ticket uses.
        chosen = {(x["match_id"], x["key"]) for t in tickets for x in t["legs"]}
        for r in rows:
            r["alternatives"] = [x for i, x in enumerate(r["alternatives"])
                                 if i < 12 or (r["match_id"], x["key"]) in chosen]
        out.append({"date": d.isoformat(), "tickets": tickets, "missing": missing, "n_followed": n_mine,
                    "matches": rows})
    return out
