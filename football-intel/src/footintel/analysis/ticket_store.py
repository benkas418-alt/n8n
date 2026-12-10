"""Tickets kept for good in the database (D134, phase 2).

`import_archive` copies the tickets of artifacts/tickets_archive.json (the file the Bilan reads)
into `tickets` and `ticket_legs`. It can run any number of times: a day already imported with
the same version is left alone; a day whose archived version changed (the version made on the
day itself replaces an earlier one, see bilan.archive) is replaced. `settle` writes each leg's
result once the match is played, with the same rules as the Bilan (bilan.settle).
"""

import json
from datetime import UTC, date, datetime
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.engine import Engine

from footintel.analysis.bilan import ARCHIVE, _results
from footintel.analysis.bilan import settle as settle_leg

GENERATOR = "probability"  # tickets A to D (D69, D80); the value generator comes in phase 5


def import_archive(engine: Engine, artifacts_dir) -> dict:
    path = Path(artifacts_dir) / ARCHIVE
    if not path.exists():
        return {"tickets": 0, "legs": 0, "unchanged": 0}
    data = json.loads(path.read_text())
    now = datetime.now(UTC)
    added = legs = unchanged = 0
    with engine.begin() as c:
        for day, entry in sorted(data.items()):
            made_on = entry.get("from", day)
            for t in entry["tickets"]:
                row = c.execute(text("""SELECT id, made_on FROM tickets
                                        WHERE match_day = :d AND generator = :g AND tag = :t"""),
                                {"d": day, "g": GENERATOR, "t": t["tag"]}).first()
                if row and row.made_on.isoformat() == made_on:
                    unchanged += 1
                    continue
                if row:
                    c.execute(text("DELETE FROM ticket_legs WHERE ticket_id = :i"), {"i": row.id})
                    c.execute(text("DELETE FROM tickets WHERE id = :i"), {"i": row.id})
                tid = c.execute(text("""
                    INSERT INTO tickets (match_day, generator, tag, name, made_on, prob, odds, ev, status, created_at)
                    VALUES (:d, :g, :t, :n, :m, :p, :o, :e, 'published', :now) RETURNING id"""),
                    {"d": day, "g": GENERATOR, "t": t["tag"], "n": t.get("name"), "m": made_on,
                     "p": t.get("prob"), "o": t.get("odds"), "e": t.get("ev"), "now": now}).scalar()
                for i, leg in enumerate(t["legs"]):
                    c.execute(text("""
                        INSERT INTO ticket_legs (ticket_id, position, match_id, key, label, prob, fair, price,
                                                 price_known, source)
                        VALUES (:t, :i, :m, :k, :l, :p, :f, :pr, :kn, :s)"""),
                        {"t": tid, "i": i, "m": leg["match_id"], "k": leg["key"], "l": leg.get("label"),
                         "p": leg.get("prob"), "f": leg.get("fair"), "pr": leg.get("price"),
                         "kn": leg.get("known"), "s": leg.get("source")})
                    legs += 1
                added += 1
    return {"tickets": added, "legs": legs, "unchanged": unchanged}


def settle(engine: Engine) -> dict:
    """Write the result of every unsettled leg whose match is played, then each ticket's state."""
    now = datetime.now(UTC)
    with engine.begin() as c:
        open_legs = c.execute(text("SELECT id, match_id, key FROM ticket_legs WHERE result IS NULL")).all()
        res = _results(c, sorted({r.match_id for r in open_legs}))
        done = 0
        for r in open_legs:
            m = res.get(r.match_id)
            won = settle_leg(r.key, m["hg"], m["ag"], m["goals"]) if m else None
            if won is not None:
                c.execute(text("UPDATE ticket_legs SET result = :w WHERE id = :i"), {"w": won, "i": r.id})
                done += 1
        states = c.execute(text("""
            SELECT t.id, bool_or(l.result = 0) AS lost, bool_and(coalesce(l.result = 1, false)) AS won
            FROM tickets t JOIN ticket_legs l ON l.ticket_id = t.id
            WHERE t.state IS NULL OR t.state = 'en cours' GROUP BY t.id""")).all()
        closed = 0
        for s in states:
            state = "perdu" if s.lost else "gagné" if s.won else "en cours"
            c.execute(text("UPDATE tickets SET state = :s, settled_at = :a WHERE id = :i"),
                      {"s": state, "a": now if state != "en cours" else None, "i": s.id})
            closed += state != "en cours"
    return {"legs_settled": done, "tickets_closed": closed}


def window(engine: Engine, days: int, today: date) -> dict:
    """Tickets of the last `days` days by tag: played, won, announced chance (D134, 2.3)."""
    with engine.connect() as c:
        rows = c.execute(text("""
            SELECT tag, count(*) FILTER (WHERE state IN ('gagné', 'perdu')) AS played,
                   count(*) FILTER (WHERE state = 'gagné') AS won,
                   avg(prob) FILTER (WHERE state IN ('gagné', 'perdu')) AS announced
            FROM tickets WHERE generator = :g AND match_day > CAST(:t AS date) - CAST(:d AS int)
              AND match_day <= :t GROUP BY tag ORDER BY tag"""), {"g": GENERATOR, "t": today, "d": days}).mappings().all()
    return {r["tag"]: {"played": r["played"], "won": r["won"],
                       "announced": round(float(r["announced"]), 4) if r["announced"] is not None else None}
            for r in rows}
