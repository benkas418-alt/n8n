"""D138: « Scénarios du week-end » — the owner's first idea: scenarios, how often they happen and when.

For each match of the owner's teams on the coming weekend, a few plain scenes: the favourite
leads at half-time, wins, wins by two or more; the counter-scenario (the outsider leads at
half-time); the turn-around (the favourite trails at half-time but does not lose); a closed
first half (0-0 at the break). Each scene gives two figures:
- what the prices of this match say (the market, else the site's model), and
- how often it really happened in past league matches with the same favourite strength, in the
  same competition when it has enough matches (football-data half-time scores, odds before kick-off).
Timing comes from half-time scores only: the history has no goal minutes.
"""

from __future__ import annotations

import math
from datetime import date, timedelta

import numpy as np
import pandas as pd

# Favourite strength bands (market win chance of the favourite).
BANDS = ((0.0, 0.40, "match ouvert"), (0.40, 0.50, "léger favori"), (0.50, 0.60, "favori"),
         (0.60, 0.70, "net favori"), (0.70, 1.01, "grand favori"))
MIN_SAME_COMP = 150  # below this, the band of all five leagues is used
OUTCOMES = ("fav_win", "fav_ht_lead", "dog_ht_lead", "ht_00", "fav_two_up", "comeback", "lead_lost")


def band_of(p_fav: float) -> int:
    return next(i for i, (lo, hi, _) in enumerate(BANDS) if lo <= p_fav < hi)


def history(df: pd.DataFrame) -> dict:
    """Counts of each outcome by (competition, band) and (None, band). `df` needs p1, p2 (fair
    market chances), home/away goals and half-time goals of finished league matches."""
    d = df.dropna(subset=["p1", "p2", "home_goals", "away_goals", "ht_home_goals", "ht_away_goals"]).copy()
    fav_home = d["p1"] >= d["p2"]
    fg = np.where(fav_home, d["home_goals"], d["away_goals"])
    dg = np.where(fav_home, d["away_goals"], d["home_goals"])
    fh = np.where(fav_home, d["ht_home_goals"], d["ht_away_goals"])
    dh = np.where(fav_home, d["ht_away_goals"], d["ht_home_goals"])
    d["band"] = [band_of(max(a, b)) for a, b in zip(d["p1"], d["p2"], strict=True)]
    d["fav_win"] = fg > dg
    d["fav_ht_lead"] = fh > dh
    d["dog_ht_lead"] = dh > fh
    d["ht_00"] = (fh == 0) & (dh == 0)
    d["fav_two_up"] = fg - dg >= 2
    d["comeback"] = (dh > fh) & (fg >= dg)  # trails at the break, does not lose
    d["lead_lost"] = (fh > dh) & (fg <= dg)  # leads at the break, does not win
    out: dict = {}
    for keys, grp in list(d.groupby(["competition", "band"])) + [((None, b), g) for b, g in d.groupby("band")]:
        comp, band = keys
        row = {"n": len(grp)} | {o: int(grp[o].sum()) for o in OUTCOMES}
        # Conditional rates the scenes need.
        row["dog_ht_lead_n"] = int(grp["dog_ht_lead"].sum())
        row["fav_ht_lead_n"] = int(grp["fav_ht_lead"].sum())
        out[(comp, int(band))] = row
    return out


def _rate(h: dict, k: str, of: str = "n") -> dict | None:
    n = h.get(of, 0)
    return {"rate": h[k] / n, "n": n} if n else None


def _first_half_lead(l_for: float, l_against: float, share: float = 0.45) -> float:
    from scipy.stats import poisson

    g = np.arange(11)
    grid = np.outer(poisson.pmf(g, l_for * share), poisson.pmf(g, l_against * share))
    return float(grid[(g[:, None] - g[None, :]) >= 1].sum())


def scenes(p1: float, p2: float, p_over: float | None, comp: str, names: dict, hist: dict) -> dict:
    """The scenes of one match, from its prices and the past matches of the same strength."""
    from footintel.analysis.counter import rates

    lh, la = rates(p1, p2, p_over)
    fav, dog = ("h", "a") if p1 >= p2 else ("a", "h")
    lam = {"h": lh, "a": la}
    p_fav = max(p1, p2)
    band = band_of(p_fav)
    same = hist.get((comp, band))
    h = same if same and same["n"] >= MIN_SAME_COMP else hist.get((None, band)) or {"n": 0}
    where = "dans ce championnat" if h is same else "dans les 5 grands championnats"
    F, D = names[fav], names[dog]
    fav_lead = _first_half_lead(lam[fav], lam[dog])
    dog_lead = _first_half_lead(lam[dog], lam[fav])
    ht00 = math.exp(-(lh + la) * 0.45)
    open_match = p_fav < BANDS[1][0]
    main = [
        {"code": "fav_ht_lead", "text": f"{F} mène à la pause", "now": fav_lead, "past": _rate(h, "fav_ht_lead")},
        {"code": "fav_win", "text": f"{F} gagne le match", "now": p_fav, "past": _rate(h, "fav_win")},
        {"code": "fav_two_up", "text": f"{F} gagne avec 2 buts d'écart ou plus", "now": None,
         "past": _rate(h, "fav_two_up")},
    ]
    counter = [
        {"code": "dog_ht_lead", "text": f"{D} mène à la pause", "now": dog_lead, "past": _rate(h, "dog_ht_lead")},
        {"code": "ht_00", "text": "0-0 à la pause", "now": ht00, "past": _rate(h, "ht_00")},
    ]
    turns = [
        {"code": "comeback", "text": f"{F} est mené à la pause mais ne perd pas", "now": None,
         "past": _rate(h, "comeback", "dog_ht_lead_n"), "given": f"quand {D} mène à la pause"},
        {"code": "lead_lost", "text": f"{F} mène à la pause mais ne gagne pas", "now": None,
         "past": _rate(h, "lead_lost", "fav_ht_lead_n"), "given": f"quand {F} mène à la pause"},
    ]
    return {"fav": fav, "band": BANDS[band][2], "open": open_match, "where": where, "past_n": h["n"],
            "main": main, "counter": counter, "turns": turns}


def timing(facts: dict | None, names: dict) -> list[str]:
    """When the two teams usually score and concede: half-time records of their last 8 matches."""
    if not facts:
        return []
    out = []
    for side in ("h", "a"):
        s, c = facts.get(f"fh_scored8_{side}"), facts.get(f"fh_conceded8_{side}")
        if s is None or c is None or (isinstance(s, float) and math.isnan(s)):
            continue
        out.append(f"{names[side]} a marqué avant la pause dans {int(s)} de ses 8 derniers matchs "
                   f"et a encaissé avant la pause dans {int(c)}.")
    return out


def weekend_days(today: date) -> tuple[date, date]:
    """Friday to Sunday: this weekend from Friday on, else the next one."""
    wd = today.weekday()  # Monday 0
    start = today if wd >= 4 else today + timedelta(days=4 - wd)
    return start, start + timedelta(days=6 - start.weekday())
