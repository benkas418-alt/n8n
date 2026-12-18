"""D140: the four checks of a ticket selection, and the reason written under it.

1. The chance comes from the bookmakers (not from the site alone).
2. The past confirms it: this kind of bet, announced at this chance, won at least as often as
   announced in 2016-2026 (reference/leg_calibration.json, scripts/leg_calibration_check.py).
3. No counter-signal with a record (D129, "confirmé" or "piste") goes against it.
4. betPawa keeps little on it: a price read on betPawa at or above the fair odds, else a margin
   of 3 % or less (measured on the owner's real prices when there are 30 or more, else estimated).
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

CALIBRATION = Path(__file__).resolve().parents[3] / "reference" / "leg_calibration.json"
# Share of the fair price betPawa kept on the owner's real prices (page Valeur, 18/12/2026,
# markets with 30 prices or more). Other markets use the estimate of tickets.margin.
MEASURED_MARGIN = {"1UP": 0.025, "2UP": 0.0, "1X2": 0.031}
MAX_MARGIN = 0.03
PASS = ("conforme", "sous-estimé")
NAMES = ("bookmakers", "passé", "signaux", "betPawa")


@lru_cache(maxsize=1)
def calibration() -> dict:
    return json.loads(CALIBRATION.read_text(encoding="utf-8"))["cells"] if CALIBRATION.exists() else {}


def _backs(side: str) -> set[str]:
    """Keys that need this side ('h' or 'a') to do well."""
    n = "1" if side == "h" else "2"
    return {n, "1X" if side == "h" else "X2", f"1UP_{n}", f"2UP_{n}", f"FG_{n}", "DC1UP_1X" if side == "h" else "DC1UP_X2"}


def against(signals: list[dict], fav: str) -> dict[str, str]:
    """Keys each recorded signal goes against, with the signal's sentence. `signals` items:
    {"text", "side", "outcome", "effect", "status"} (status "confirmé" or "piste")."""
    out: dict[str, str] = {}
    for s in signals:
        o, e = s["outcome"], s["effect"]
        keys: set[str] = set()
        if o in ("fav_win", "fav_ht_lead", "fav_scores") and e < 0:
            keys = _backs(fav)
        elif o in ("dog_ht_lead", "dog_scores") and e > 0:
            keys = _backs(fav) | ({"BTTS_N"} if o == "dog_scores" else set())
        elif o in ("team_ht_lead", "team_scores", "team_points") and e < 0 and s.get("side") in ("h", "a"):
            keys = _backs(s["side"])
        elif o == "over25":
            keys = {"+2.5", "+3.5", "BTTS_Y"} if e < 0 else {"-1.5", "-2.5", "BTTS_N"}
        elif o == "btts":
            keys = {"BTTS_Y"} if e < 0 else {"BTTS_N"}
        elif o in ("ht_two_up", "ft_two_up") and e < 0:
            keys = {"2UP_1", "2UP_2"}
        for k in keys:
            out.setdefault(k, s["text"])
    return out


def market_family(key: str) -> str:
    return "1X2" if key in ("1", "2", "X") else key.split("_")[0]


def check(leg: dict, m: dict, cell: str, counter: dict[str, str], estimated_margin: float) -> dict:
    """The four checks of one selection and its reason, in plain French."""
    pct = lambda x: f"{round(x * 100)} %"
    c1 = m.get("source", "marché") == "marché"
    cal = calibration().get(cell)
    c2 = bool(cal and cal["verdict"] in PASS)
    c3 = leg["key"] not in counter
    known_ok = leg.get("known") and leg["price"] >= leg["fair"]
    mg = MEASURED_MARGIN.get(market_family(leg["key"]), estimated_margin)
    c4 = bool(known_ok or mg <= MAX_MARGIN)
    parts = [f"{pct(leg['prob'])} selon {'les bookmakers' if c1 else 'le site seul (pas encore de cotes)'}."]
    if cal:
        band = cell.rsplit(" ", 1)[1].replace("-", " et ")
        way = {"conforme": "comme annoncé", "sous-estimé": "un peu plus souvent qu'annoncé",
               "surestimé": "moins souvent qu'annoncé", "trop peu": "sur trop peu de matchs pour conclure"}[cal["verdict"]]
        n = f"{cal['n']:,}".replace(",", " ")
        parts.append(f"Dans le passé, ce type de pari annoncé entre {band} % a gagné {pct(cal['won'])} des fois "
                     f"({n} matchs) : {way}.")
    else:
        parts.append("Pas d'historique pour ce type de pari.")
    parts.append("Aucun signal contre." if c3 else f"Signal contre : {counter[leg['key']]}.")
    odds = lambda x: f"{x:.2f}".replace(".", ",")
    if known_ok:
        parts.append(f"betPawa paie {odds(leg['price'])}, au moins la cote juste ({odds(leg['fair'])}).")
    else:
        kept = "presque rien" if mg < 0.005 else f"environ {mg * 100:.1f} %".replace(".", ",")
        parts.append(f"betPawa garde {kept} sur ce pari : à prendre seulement à {odds(leg['fair'])} ou plus.")
    return {"checks": [c1, c2, c3, c4], "ok": c1 and c2 and c3 and c4, "reason": " ".join(parts)}
