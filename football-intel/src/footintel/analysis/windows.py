"""Results over the last 30, 60 and 90 days, always with the number of matches (D134, 2.3).

Hermès, LightGBM and the bookmakers are compared only on the matches all three predicted before
kick-off, so the counts can be read side by side. Tickets come from ticket_store.window.
"""

from datetime import date

from sqlalchemy import text
from sqlalchemy.engine import Engine

WINDOWS = (30, 60, 90)
# predictor_kind -> name the owner reads. "market" is the bookmakers' average price in the
# prediction's inputs (football-data.co.uk), the price Hermès was compared with since D16.
WHO = {"model": "Hermès", "side": "LightGBM", "market": "les bookmakers"}


def model_windows(engine: Engine, today: date) -> list[dict]:
    """One row per window: matches compared, and right favourites for each predictor."""
    sql = text("""
        WITH last AS (
            SELECT DISTINCT ON (e.match_id, e.predictor_kind) e.match_id, e.predictor_kind, e.correct, e.log_loss
            FROM prediction_evaluations e JOIN matches m ON m.id = e.match_id
            WHERE e.market = '1X2' AND e.predictor_kind = ANY(:kinds)
              AND m.kickoff_date > CAST(:t AS date) - CAST(:d AS int) AND m.kickoff_date <= :t
            ORDER BY e.match_id, e.predictor_kind, e.predictor_ref DESC),
        common AS (SELECT match_id FROM last GROUP BY match_id HAVING count(*) = :k)
        SELECT predictor_kind, count(*) AS n, sum(correct::int) AS right_ FROM last
        WHERE match_id IN (SELECT match_id FROM common) GROUP BY predictor_kind""")
    out = []
    with engine.connect() as c:
        for d in WINDOWS:
            rows = c.execute(sql, {"kinds": list(WHO), "t": today, "d": d, "k": len(WHO)}).mappings().all()
            by = {r["predictor_kind"]: int(r["right_"] or 0) for r in rows}
            n = int(rows[0]["n"]) if rows else 0
            out.append({"days": d, "matches": n, "right": {WHO[k]: by.get(k, 0) for k in WHO}})
    return out


def lines(engine: Engine, today: date) -> list[str]:
    """Plain lines for the weekly e-mail."""
    from footintel.analysis.ticket_store import window

    out = ["SUR LA DURÉE (30, 60 et 90 jours)", "Bon favori trouvé, sur les mêmes matchs pour les trois :"]
    for w in model_windows(engine, today):
        if not w["matches"]:
            out.append(f" • {w['days']} jours : pas encore assez de matchs notés pour les trois.")
            continue
        parts = ", ".join(f"{who} {r}" for who, r in w["right"].items())
        n = w["matches"]
        out.append(f" • {w['days']} jours, {n} match{'s' if n > 1 else ''} : {parts}.")
    out.append("Tickets (gagnés sur joués ; entre parenthèses, ce que le site annonçait en moyenne) :")
    for d in WINDOWS:
        tw = {tag: v for tag, v in window(engine, d, today).items() if v["played"]}
        if not tw:
            out.append(f" • {d} jours : aucun ticket terminé.")
            continue
        parts = "; ".join(f"{tag} {v['won']} sur {v['played']}"
                          + (f" (environ {v['announced'] * v['played']:.1f})".replace(".", ",") if v["announced"] is not None else "")
                          for tag, v in tw.items())
        out.append(f" • {d} jours : {parts}.")
    out.append("Peu de matchs = rien de sûr : un écart de quelques matchs peut venir du hasard.")
    return out
