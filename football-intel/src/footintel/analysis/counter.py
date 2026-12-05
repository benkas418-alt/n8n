"""Scenario and counter-scenario (D129): what the prices expect, what could prove them wrong,
and how often that kind of reversal really happened.

One frame of league matches in, one row of pre-match team facts per match out (only matches of
earlier days are used). Signals are fixed rules on those facts. Each signal is tested on past
seasons against the market's expectation (scripts/counter_signals_check.py); its record is
stored in reference/counter_signals.json and shown next to the signal, so a story never comes
without its track record.

Input columns: match_id, kickoff_date, season, competition, home, away (team keys),
home_goals, away_goals, ht_home_goals, ht_away_goals, home_sot, away_sot (NaN when missing),
p1, px, p2 (bookmakers' 1X2, margin removed) and optionally p_over (over 2.5).
"""

import json
import math
from collections import defaultdict, deque
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import poisson

RECORDS = Path(__file__).resolve().parents[3] / "reference" / "counter_signals.json"
# Share of goals scored before half-time, measured by the check (about 0.45).
FIRST_HALF_SHARE = 0.45
FAVOURITE_MIN = 0.45  # a side is "the favourite" from this market win chance
TOP = 6

# Signal -> (who it is about, sentence for the owner, outcomes it is tested on). Thresholds fixed
# on 5/12/2026 before any result was looked at.
SIGNALS = {
    "fav_cold": ("fav", "{fav} est en méforme (1 point par match ou moins sur 5 matchs)", ("fav_win", "fav_ht_lead")),
    "dog_hot": ("dog", "{dog} est en forme (2 points par match ou plus sur 5 matchs)",
                ("fav_win", "dog_ht_lead", "dog_scores")),
    "fav_lucky": ("fav", "{fav} gagne plus qu'il ne joue (bons résultats, mais moins de tirs cadrés que ses adversaires)",
                  ("fav_win",)),
    "dog_unlucky": ("dog", "{dog} joue mieux que ses résultats (plus de tirs cadrés que ses adversaires, peu de points)",
                    ("fav_win", "dog_scores")),
    "fav_leaky": ("fav", "{fav} encaisse beaucoup (2 buts par match ou plus sur 5 matchs)", ("dog_scores", "fav_win")),
    "dog_fast_start": ("dog", "{dog} marque souvent en première mi-temps (5 de ses 8 derniers matchs ou plus)",
                       ("dog_ht_lead", "dog_scores")),
    "fav_slow_start": ("fav", "{fav} marque rarement en première mi-temps (2 de ses 8 derniers matchs ou moins)",
                       ("fav_ht_lead",)),
    "fav_concedes_early": ("fav", "{fav} encaisse souvent avant la pause (5 de ses 8 derniers matchs ou plus)",
                           ("dog_ht_lead", "dog_scores")),
    # The owner's scenarios (5/12/2026).
    "fast_attack_vs_leaky": ("team", "{team} attaque vite et beaucoup face à une défense qui craque ({opp})",
                             ("team_ht_lead", "team_scores", "over25")),
    "fast_attack_wasteful_vs_leaky": ("team", "{team} attaque vite face à une défense qui craque, mais rate beaucoup",
                                      ("over25",)),
    "flat_track_bully": ("team", "{team} brille contre les petits mais peine contre les équipes du haut ({opp} en fait partie)",
                         ("team_points", "team_scores")),
    "bl_outsider_vs_top": ("dog", "Bundesliga : {dog} (hors du top 6) reçoit ou affronte {fav} (top 6)",
                           ("dog_ht_lead", "btts", "fav_scores")),
    "close_odds": ("both", "Cotes assez proches : {fav} n'est favori que de peu (le scénario du 2-0 rapide)",
                   ("ht_two_up", "ft_two_up")),
}
OWNER = {"fast_attack_vs_leaky", "fast_attack_wasteful_vs_leaky", "flat_track_bully", "bl_outsider_vs_top", "close_odds"}
OUTCOME_FR = {
    "fav_win": "victoire du favori", "fav_ht_lead": "le favori mène à la pause",
    "dog_ht_lead": "l'outsider mène à la pause", "dog_scores": "l'outsider marque",
    "fav_scores": "le favori marque", "team_ht_lead": "cette équipe mène à la pause",
    "team_scores": "cette équipe marque", "team_points": "points de cette équipe",
    "over25": "plus de 2,5 buts", "btts": "les deux marquent",
    "ht_two_up": "une équipe mène de 2 buts à la pause", "ft_two_up": "le match finit avec 2 buts d'écart ou plus",
}


def _mean(xs):
    xs = [x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x))]
    return sum(xs) / len(xs) if xs else np.nan


def team_facts(m: pd.DataFrame) -> pd.DataFrame:
    """Pre-match facts of both teams for every match, from earlier days only."""
    m = m.sort_values(["kickoff_date", "match_id"]).reset_index(drop=True)
    recent: dict = defaultdict(lambda: deque(maxlen=8))
    long: dict = defaultdict(lambda: deque(maxlen=38))  # (opponent was top, points residual)
    table: dict = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))  # (comp, season) -> team -> pts, gd, gf, n
    rows = []
    for _day, day in m.groupby("kickoff_date", sort=True):
        facts = []
        for r in day.itertuples(index=False):
            key = (r.competition, r.season)
            t = table[key]
            order = sorted(t, key=lambda k: (-t[k][0], -t[k][1], -t[k][2]))
            rank = {k: i + 1 for i, k in enumerate(order)}
            f = {"match_id": r.match_id}
            for side, team in (("h", r.home), ("a", r.away)):
                hist = list(recent[team])
                last5 = hist[-5:]
                f[f"form5_{side}"] = _mean([x[0] for x in last5]) if len(last5) == 5 else np.nan
                f[f"gf5_{side}"] = _mean([x[1] for x in last5]) if len(last5) == 5 else np.nan
                f[f"ga5_{side}"] = _mean([x[2] for x in last5]) if len(last5) == 5 else np.nan
                f[f"sotdiff5_{side}"] = (_mean([x[5] for x in last5]) - _mean([x[6] for x in last5])) if len(last5) == 5 else np.nan
                full = len(hist) == 8 and all(x[3] is not None for x in hist)
                f[f"fh_scored8_{side}"] = sum(x[3] >= 1 for x in hist) if full else np.nan
                f[f"fh_conceded8_{side}"] = sum(x[4] >= 1 for x in hist) if full else np.nan
                f[f"ga8_{side}"] = _mean([x[2] for x in hist]) if len(hist) == 8 else np.nan
                sot = [x[5] for x in hist]
                f[f"sot8_{side}"] = _mean(sot) if len(hist) == 8 else np.nan
                tot_sot = np.nansum([s for s in sot if s is not None]) if len(hist) == 8 else np.nan
                f[f"conv8_{side}"] = (sum(x[1] for x in hist) / tot_sot) if len(hist) == 8 and tot_sot else np.nan
                f[f"rank_{side}"] = rank.get(team, np.nan) if t.get(team, [0, 0, 0, 0])[3] >= 5 else np.nan
                past = list(long[team])
                top = [x[1] for x in past if x[0]]
                rest = [x[1] for x in past if not x[0]]
                f[f"vs_top_{side}"] = _mean(top) if len(top) >= 6 else np.nan
                f[f"vs_rest_{side}"] = _mean(rest) if len(rest) >= 10 else np.nan
            facts.append(f)
        rows.extend(facts)
        # Update after the whole day: a match never sees its own day.
        for r, f in zip(day.itertuples(index=False), facts, strict=True):
            if pd.isna(r.home_goals) or pd.isna(r.away_goals):
                continue
            hg, ag = int(r.home_goals), int(r.away_goals)
            hh = None if pd.isna(r.ht_home_goals) else int(r.ht_home_goals)
            ha = None if pd.isna(r.ht_away_goals) else int(r.ht_away_goals)
            hs = None if pd.isna(r.home_sot) else float(r.home_sot)
            as_ = None if pd.isna(r.away_sot) else float(r.away_sot)
            ph = 3.0 if hg > ag else 1.0 if hg == ag else 0.0
            pa = 3.0 if ag > hg else 1.0 if hg == ag else 0.0
            recent[r.home].append((ph, hg, ag, hh, ha, hs, as_))
            recent[r.away].append((pa, ag, hg, ha, hh, as_, hs))
            if not pd.isna(r.p1):
                exp_h, exp_a = 3 * r.p1 + r.px, 3 * r.p2 + r.px
                long[r.home].append((f["rank_a"] <= TOP if not pd.isna(f["rank_a"]) else False, ph - exp_h))
                long[r.away].append((f["rank_h"] <= TOP if not pd.isna(f["rank_h"]) else False, pa - exp_a))
            t = table[(r.competition, r.season)]
            for team, pts, gd, gf in ((r.home, ph, hg - ag, hg), (r.away, pa, ag - hg, ag)):
                t[team][0] += pts
                t[team][1] += gd
                t[team][2] += gf
                t[team][3] += 1
    return m.merge(pd.DataFrame(rows), on="match_id")


def _side(r, side: str, name: str):
    return r[f"{name}_{side}"]


def active(r) -> list[tuple[str, str]]:
    """(signal, side of the team it is about: 'h', 'a' or '') for one row of team_facts."""
    out = []
    fav = "h" if r["p1"] >= r["p2"] else "a"
    dog = "a" if fav == "h" else "h"
    pf = max(r["p1"], r["p2"])
    if pf >= FAVOURITE_MIN:
        g = lambda s, n: _side(r, s, n)
        if g(fav, "form5") <= 1.0:
            out.append(("fav_cold", fav))
        if g(dog, "form5") >= 2.0:
            out.append(("dog_hot", dog))
        if g(fav, "form5") >= 2.0 and g(fav, "sotdiff5") <= -0.5:
            out.append(("fav_lucky", fav))
        if g(dog, "sotdiff5") >= 1.5 and g(dog, "form5") <= 1.2:
            out.append(("dog_unlucky", dog))
        if g(fav, "ga5") >= 2.0:
            out.append(("fav_leaky", fav))
        if g(dog, "fh_scored8") >= 5:
            out.append(("dog_fast_start", dog))
        if g(fav, "fh_scored8") <= 2:
            out.append(("fav_slow_start", fav))
        if g(fav, "fh_conceded8") >= 5:
            out.append(("fav_concedes_early", fav))
        if r["competition"] == "GER-BL" and g(fav, "rank") <= TOP and g(dog, "rank") > TOP:
            out.append(("bl_outsider_vs_top", dog))
    for s, o in (("h", "a"), ("a", "h")):
        fast = _side(r, s, "fh_scored8") >= 5 and _side(r, s, "sot8") >= 4.5 and _side(r, o, "ga8") >= 1.8
        if fast:
            out.append(("fast_attack_vs_leaky", s))
            if _side(r, s, "conv8") <= 0.30:
                out.append(("fast_attack_wasteful_vs_leaky", s))
        if _side(r, s, "vs_top") <= -0.3 and _side(r, s, "vs_rest") >= 0.1 and _side(r, o, "rank") <= TOP:
            out.append(("flat_track_bully", s))
    if 0.38 <= pf < 0.50:
        out.append(("close_odds", ""))
    return out


def rates(p1: float, p2: float, p_over: float | None, f1: float = FIRST_HALF_SHARE) -> tuple[float, float]:
    from footintel.analysis.value import _fit_lambdas

    return _fit_lambdas(p1, p2, (1.4, 1.1), p_over if p_over is not None and not pd.isna(p_over) else None)


def expected(r, side_team: str, f1: float = FIRST_HALF_SHARE) -> dict[str, float]:
    """Market expectation of every outcome for one match, seen from the favourite (fav/dog)
    and from `side_team` ('h' or 'a') for team outcomes."""
    if "lh" in r and not pd.isna(r["lh"]):
        lh, la = r["lh"], r["la"]  # computed once per match by the check
    else:
        lh, la = rates(r["p1"], r["p2"], r.get("p_over"))
    fav = "h" if r["p1"] >= r["p2"] else "a"
    g = np.arange(11)

    def lead(l_for, l_against, need=1, half=True):
        k = f1 if half else 1.0
        a, b = poisson.pmf(g, l_for * k), poisson.pmf(g, l_against * k)
        grid = np.outer(a, b)
        diff = g[:, None] - g[None, :]
        return float(grid[diff >= need].sum())

    lam = {"h": lh, "a": la}
    other = lambda s: "a" if s == "h" else "h"
    dog = other(fav)
    p_win = {"h": r["p1"], "a": r["p2"]}
    out = {"fav_win": p_win[fav], "fav_ht_lead": lead(lam[fav], lam[dog]), "dog_ht_lead": lead(lam[dog], lam[fav]),
           "dog_scores": 1 - math.exp(-lam[dog]), "fav_scores": 1 - math.exp(-lam[fav]),
           "btts": (1 - math.exp(-lh)) * (1 - math.exp(-la)),
           "ht_two_up": lead(lh, la, 2) + lead(la, lh, 2), "ft_two_up": lead(lh, la, 2, False) + lead(la, lh, 2, False)}
    po = r.get("p_over")
    out["over25"] = float(po) if po is not None and not pd.isna(po) else float(
        1 - sum(poisson.pmf(k, lh + la) for k in range(3)))
    if side_team:
        s, o = side_team, other(side_team)
        out["team_ht_lead"] = lead(lam[s], lam[o])
        out["team_scores"] = 1 - math.exp(-lam[s])
        out["team_points"] = 3 * p_win[s] + r["px"]
    return out


def observed(r, side_team: str) -> dict[str, float]:
    hg, ag = r["home_goals"], r["away_goals"]
    hh, ha = r["ht_home_goals"], r["ht_away_goals"]
    fav = "h" if r["p1"] >= r["p2"] else "a"
    goals = {"h": hg, "a": ag}
    ht = {"h": hh, "a": ha}
    other = lambda s: "a" if s == "h" else "h"
    dog = other(fav)
    ht_known = not (pd.isna(hh) or pd.isna(ha))
    out = {"fav_win": float(goals[fav] > goals[dog]), "dog_scores": float(goals[dog] > 0),
           "fav_scores": float(goals[fav] > 0), "btts": float(hg > 0 and ag > 0), "over25": float(hg + ag > 2),
           "ft_two_up": float(abs(hg - ag) >= 2)}
    if ht_known:
        out |= {"fav_ht_lead": float(ht[fav] > ht[dog]), "dog_ht_lead": float(ht[dog] > ht[fav]),
                "ht_two_up": float(abs(hh - ha) >= 2)}
    if side_team:
        s, o = side_team, other(side_team)
        out["team_scores"] = float(goals[s] > 0)
        out["team_points"] = 3.0 if goals[s] > goals[o] else 1.0 if goals[s] == goals[o] else 0.0
        if ht_known:
            out["team_ht_lead"] = float(ht[s] > ht[o])
    return out


def load_records(path: Path = RECORDS) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _pts(x: float) -> str:
    return f"{abs(x) * 100:.0f} point{'s' if round(abs(x) * 100) > 1 else ''}"


def verdict_sentence(signal: str, outcome: str, rec: dict) -> str:
    """Plain record of one signal on one outcome, e.g. 'victoire du favori : 4 points de moins
    que prévu (1 230 matchs) — confirmé'."""
    eff = rec["effect"]
    unit = " par match" if outcome == "team_points" else ""
    if rec["status"] == "bruit":
        return f"{OUTCOME_FR[outcome]} : ne change rien de mesurable ({rec['n']} matchs)"
    way = "de plus" if eff > 0 else "de moins"
    size = f"{abs(eff):.2f} point{unit}" if outcome == "team_points" else _pts(eff)
    label = "confirmé" if rec["status"] == "confirmé" else "piste, pas encore prouvé"
    return f"{OUTCOME_FR[outcome]} : {size} {way} que prévu par les cotes ({rec['n']} matchs) — {label}"


def reading(r, names: dict[str, str], records: dict) -> dict | None:
    """The match in two readings for the site and the e-mail: the scenario the prices expect,
    the counter-signals present, each with its record, and a verdict. None without prices."""
    if pd.isna(r.get("p1")) or pd.isna(r.get("p2")):
        return None
    fav = "h" if r["p1"] >= r["p2"] else "a"
    dog = "a" if fav == "h" else "h"
    pf = max(r["p1"], r["p2"])
    exp = expected(r, "")
    if pf >= FAVOURITE_MIN:
        main = (f"{names[fav]} est favori : victoire {pf * 100:.0f} %, mène à la pause {exp['fav_ht_lead'] * 100:.0f} % des fois ; "
                f"{names[dog]} marque au moins un but {exp['dog_scores'] * 100:.0f} % des fois.")
    else:
        main = (f"Match ouvert : {names['h']} {r['p1'] * 100:.0f} %, nul {r['px'] * 100:.0f} %, {names['a']} {r['p2'] * 100:.0f} %.")
    items = []
    strongest = None
    for code, side in active(r):
        _who, text, outcomes = SIGNALS[code]
        opp = "a" if side == "h" else "h"
        sentence = text.format(fav=names[fav], dog=names[dog], team=names.get(side, ""), opp=names.get(opp, ""))
        recs = []
        for out in outcomes:
            rec = records.get(code, {}).get(out)
            if rec:
                recs.append({"outcome": out, "status": rec["status"], "effect": rec["effect"], "n": rec["n"],
                             "text": verdict_sentence(code, out, rec)})
                rank = {"confirmé": 2, "piste": 1}.get(rec["status"], 0)
                if rank and (strongest is None or rank > strongest[0]):
                    strongest = (rank, code, out, rec)
        best = max((r["status"] for r in recs), key=lambda st: {"confirmé": 2, "piste": 1}.get(st, 0), default="bruit")
        items.append({"code": code, "side": side, "owner": code in OWNER, "text": sentence, "records": recs,
                      "best": best})
    # Signals that moved matches in the past first; the ones that never did come last.
    items.sort(key=lambda x: -{"confirmé": 2, "piste": 1}.get(x["best"], 0))
    if not items:
        verdict = "Aucun signal de retournement : le scénario attendu tient."
    elif strongest is None:
        verdict = "Des signaux existent, mais aucun n'a jamais rien changé de mesurable : le scénario attendu tient."
    elif strongest[0] == 2:
        verdict = "Au moins un signal présent a vraiment déplacé ce genre de match dans le passé."
    else:
        verdict = "Un signal va dans ce sens, sans preuve solide."
    po = r.get("p_over")
    prices = {"p1": float(r["p1"]), "px": float(r["px"]), "p2": float(r["p2"]),
              "p_over": None if po is None or pd.isna(po) else float(po)}
    return {"main": main, "signals": items, "verdict": verdict, "prices": prices,
            "level": "sérieux" if strongest and strongest[0] == 2 else "possible" if strongest else "aucun"}


def email_lines(rd: dict | None) -> list[str]:
    """Lines of the tickets e-mail: the verdict, then each signal that moved matches in the past."""
    if not rd or not rd["signals"]:
        return []
    head = {"sérieux": "Contre-scénario sérieux", "possible": "Contre-scénario possible"}.get(rd["level"], "Scénario attendu")
    out = [f"   {head} : {rd['verdict']}"]
    for it in rd["signals"]:
        for r in it["records"]:
            if r["status"] in ("confirmé", "piste"):
                out.append(f"     – {it['text']} → {r['text']}.")
    quiet = [it["text"] for it in rd["signals"] if it["best"] == "bruit"]
    if quiet:
        out.append(f"     Aussi présents, sans effet mesuré dans le passé : {'; '.join(quiet)}.")
    return out


# --- Journal of reversals (D129, step 3) --------------------------------------------------
ARCHIVE = "counter_archive.json"
KEEP_DAYS = 60


def archive(artifacts_dir, entries: list[dict], today) -> int:
    """Keep each morning's readings of the owner's matches, to check after the match whether the
    counter-scenario happened. The first version written for a match wins. Returns entries added."""
    path = Path(artifacts_dir) / ARCHIVE
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    added = 0
    for e in entries:
        day = data.setdefault(e["date"], {})
        if str(e["match_id"]) not in day:
            day[str(e["match_id"])] = e
            added += 1
    cutoff = (today - pd.Timedelta(days=KEEP_DAYS)).isoformat() if hasattr(today, "isoformat") else ""
    data = {k: v for k, v in data.items() if k >= cutoff}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, default=str), encoding="utf-8")
    return added


def entry(match_id: int, day: str, home: str, away: str, rd: dict) -> dict:
    """What the journal keeps of one reading: prices, signals and their records."""
    return {"match_id": match_id, "date": day, "home": home, "away": away, "level": rd["level"], **rd["prices"],
            "signals": [{"code": s["code"], "side": s["side"], "text": s["text"],
                         "records": [{"outcome": r["outcome"], "status": r["status"], "effect": r["effect"]}
                                     for r in s["records"]]} for s in rd["signals"]]}


def settle(e: dict, score: dict) -> list[dict]:
    """For each signal record that moved matches in the past (confirmé or piste): what the prices
    expected, which way the signal pointed, and whether the match went that way."""
    r = {**e, **score}
    out = []
    for sig in e["signals"]:
        side = sig["side"] if sig["side"] in ("h", "a") else ""
        exp, obs = expected(r, side), observed(r, side)
        for rec in sig["records"]:
            o = rec["outcome"]
            if rec["status"] not in ("confirmé", "piste") or o not in obs or o == "team_points":
                continue
            towards = rec["effect"] > 0  # the signal says "more often than the prices think"
            happened = obs[o] == (1.0 if towards else 0.0)
            chance = exp[o] if towards else 1 - exp[o]
            out.append({"match": f"{e['home']} – {e['away']}", "score": f"{score['home_goals']}-{score['away_goals']}",
                        "signal": sig["text"], "outcome": o, "towards": towards, "happened": bool(happened),
                        "chance": round(float(chance), 3), "status": rec["status"]})
    return out


def week_lines(artifacts_dir, scores: dict[int, dict], start: str, end: str) -> list[str]:
    """Section of the weekly e-mail: the counter-scenarios of the week and what happened."""
    path = Path(artifacts_dir) / ARCHIVE
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    cases = []
    for day, entries in data.items():
        if not start <= day <= end:
            continue
        for mid, e in entries.items():
            sc = scores.get(int(mid))
            if sc and sc.get("home_goals") is not None:
                cases += settle(e, sc)
    lines = ["LES RETOURNEMENTS DE LA SEMAINE (scénario et contre-scénario)"]
    if not cases:
        return lines + [" • Aucun match de tes équipes n'avait cette semaine un signal de retournement mesuré.", ""]
    done = sum(c["happened"] for c in cases)
    expect = sum(c["chance"] for c in cases)
    lines.append(f" • {len(cases)} contre-scénario(s) mesuré(s) sur tes matchs : {done} réalisé(s). "
                 f"Les cotes en attendaient {f'{expect:.1f}'.replace('.', ',')}.")
    for c in cases[:12]:
        way = "plus souvent" if c["towards"] else "moins souvent"
        lines.append(f"   - {c['match']} ({c['score']}) : {c['signal']}. Signal : {OUTCOME_FR[c['outcome']]} {way} "
                     f"que prévu ({c['status']}). {'Réalisé' if c['happened'] else 'Pas réalisé'}.")
    lines.append(" • Une semaine ne prouve rien : c'est le cumul des semaines qui dira quels signaux marchent.")
    return lines + [""]
