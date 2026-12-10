"""betPawa pages pasted by the owner on the site (D135).

The owner copies a betPawa page by hand and pastes it on the site, which reads the prices in the
browser (web/betpawa-paste.js) and saves them in Supabase (`betpawa_pastes`). Nothing here reads
betPawa: its terms forbid automated scripts (D64). Each morning `import_pastes` links every price
to a match of the database by date and team names, writes the linked prices to
artifacts/betpawa_pasted.csv (same columns as reference/betpawa_prices.csv, source "paste"),
and marks the paste as imported with what was linked and what was not.
"""

import csv
import json
import logging
import urllib.request
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.engine import Engine

from footintel.ingestion.teams import load_manual_aliases, similarity

log = logging.getLogger(__name__)

FILE = "betpawa_pasted.csv"
COLUMNS = ["captured_at", "source", "book", "match_date", "home", "away", "market", "selection", "price"]
MIN_SCORE, MIN_LEAD = 0.75, 0.1  # a wrong link is worse than a missing one (teams.py)


def _request(url: str, key: str, method: str = "GET", body: dict | None = None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"apikey": key, "Authorization": f"Bearer {key}",
                                          "Content-Type": "application/json", "Prefer": "return=minimal"})
    with urllib.request.urlopen(req, timeout=30) as r:  # our own Supabase project
        raw = r.read()
    return json.loads(raw) if raw else None


def _candidates(engine: Engine, days: set[str]) -> dict[str, list[dict]]:
    """Matches of each pasted day and the days next to it."""
    span = sorted({(date.fromisoformat(d) + timedelta(days=k)).isoformat() for d in days for k in (-1, 0, 1)})
    with engine.connect() as c:
        rows = c.execute(text("""
            SELECT m.id, m.kickoff_date::text AS day, th.name AS home, ta.name AS away
            FROM matches m JOIN teams th ON th.id = m.home_team_id JOIN teams ta ON ta.id = m.away_team_id
            WHERE m.kickoff_date = ANY(CAST(:days AS date[]))"""), {"days": span}).mappings().all()
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["day"], []).append(dict(r))
    return out


def link(row: dict, cands: dict[str, list[dict]], aliases: dict) -> dict | None:
    """The database match of one pasted row, or None when no match is clearly the right one."""
    d = date.fromisoformat(row["date"])
    pool = [m for k in (0, -1, 1) for m in cands.get((d + timedelta(days=k)).isoformat(), [])]
    home = aliases.get(("betpawa", row["home"]), row["home"])
    away = aliases.get(("betpawa", row["away"]), row["away"])
    scored = sorted(((min(similarity(home, m["home"]), similarity(away, m["away"])), m) for m in pool),
                    key=lambda x: -x[0])
    if not scored or scored[0][0] < MIN_SCORE:
        return None
    if len(scored) > 1 and scored[0][0] - scored[1][0] < MIN_LEAD and scored[1][1]["id"] != scored[0][1]["id"]:
        return None
    return scored[0][1]


def import_pastes(engine: Engine, url: str, key: str, artifacts_dir) -> dict:
    pastes = _request(f"{url}/rest/v1/betpawa_pastes?imported_at=is.null&select=id,created_at,rows&order=id", key) or []
    if not pastes:
        return {"pastes": 0, "matched": 0, "unmatched": 0}
    days = {r["date"] for p in pastes for r in p["rows"] if r.get("date")}
    cands, aliases = _candidates(engine, days), load_manual_aliases()
    path = Path(artifacts_dir) / FILE
    new = not path.exists()
    path.parent.mkdir(parents=True, exist_ok=True)
    total_m = total_u = 0
    with path.open("a", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        if new:
            w.writeheader()
        for p in pastes:
            matched, missing = 0, set()
            for r in p["rows"]:
                m = link(r, cands, aliases) if r.get("date") else None
                if m is None:
                    missing.add(f"{r.get('home')} – {r.get('away')}")
                    continue
                w.writerow({"captured_at": p["created_at"][:16], "source": "paste", "book": "betpawa.cd",
                            "match_date": m["day"], "home": m["home"], "away": m["away"], "market": r["market"],
                            "selection": r["selection"], "price": r["price"]})
                matched += 1
            note = {"matched": matched, "unmatched": len(p["rows"]) - matched, "names": sorted(missing)[:20]}
            _request(f"{url}/rest/v1/betpawa_pastes?id=eq.{p['id']}", key, "PATCH",
                     {"imported_at": datetime.now(UTC).isoformat(), "import_note": note})
            total_m, total_u = total_m + matched, total_u + note["unmatched"]
    return {"pastes": len(pastes), "matched": total_m, "unmatched": total_u}


def pasted_rows(artifacts_dir=None) -> list[dict]:
    """The linked pasted prices, for the journal and the value report."""
    if artifacts_dir is None:
        from footintel.config import get_settings

        artifacts_dir = get_settings().artifacts_dir
    path = Path(artifacts_dir) / FILE
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))
