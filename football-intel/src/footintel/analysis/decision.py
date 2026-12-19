"""Decision engine (D131, phase 1): one probability per match and market, with its source.

`decide` is the rule the tickets have used since D69 and D72, moved here unchanged: the
bookmakers' 1X2 and over 2.5 (margin removed) when they exist, else the model's; then, for
league matches priced by the bookmakers, the learnt scenarios move the 1X2.

In shadow mode (`DECISION_ENGINE=shadow`) the morning cycle writes each decision to
`decision_probabilities`, next to the candidates it was chosen from: Hermès's own numbers,
LightGBM's own numbers and the bookmakers'. Nothing reads the table yet: the site, tickets
and e-mail are unchanged. It feeds phase 2 (score every candidate on the same matches) and
phase 3 (a champion per market and league).
"""

from datetime import UTC, date, datetime

from sqlalchemy import text
from sqlalchemy.engine import Engine

from footintel.analysis.derived import selections

ENGINE_VERSION = "2"  # D141: BTTS_Y corrected
MODES = ("off", "shadow", "on")
# Base markets kept each morning; every other selection follows from them through derived.py.
MARKETS = ("1", "X", "2", "O2.5", "BTTS_Y")


def decide(m: dict, snap: dict | None, ctype: str | None, learnt: dict | None,
           lightgbm: bool = False) -> dict | None:
    """The probabilities the tickets use for one match of the value board (dashboard rows)."""
    from footintel.analysis import scenario_adjust

    # D107: in the LightGBM view, LightGBM's own probabilities decide every match it predicts.
    mk = {} if lightgbm and m.get("source_model") == "lightgbm" else (m.get("market") or {})
    probs = {r["key"]: r["prob"] for r in m["markets"]}
    p1, p2 = (mk["1"], mk["2"]) if mk.get("1") else (probs.get("1"), probs.get("2"))
    if p1 is None or p2 is None:
        return None
    notes: list[dict] = []
    # D72: league matches only, where the scenario weights were learnt (on the market price).
    if ctype == "league" and mk.get("1"):
        p1, p2, notes = scenario_adjust.adjust(p1, p2, snap, learnt, m["home"], m["away"], m["competition"])
    return {"p1": p1, "p2": p2, "p_over": mk.get("O2.5") or probs.get("O2.5"),
            "source": "marché" if mk.get("1") else ("LightGBM" if lightgbm else "modèle"), "scenarios": notes}


def _source(decided: dict, mk: dict) -> str:
    """market, adjusted (scenarios moved the market 1X2), hermes or lightgbm."""
    if decided["source"] != "marché":
        return "lightgbm" if decided["source"] == "LightGBM" else "hermes"
    moved = abs(decided["p1"] - mk["1"]) > 1e-9 or abs(decided["p2"] - mk["2"]) > 1e-9
    return "adjusted" if moved else "market"


# Goal-market source of the value board (D109) -> source name of the table.
GOALS = {"bookmakers": "market", "lightgbm": "lightgbm", "hermes": "hermes"}


def _own(engine: Engine, table: str, ids: list[int], side: bool) -> dict[int, dict]:
    """Each match's latest own prediction of Hermès (`predictions`) or LightGBM (side table)."""
    join = "JOIN model_versions v ON v.id = p.model_version_id AND v.name = 'lightgbm'" if side else ""
    sql = f"""SELECT DISTINCT ON (p.match_id) p.match_id, p.p_home, p.p_draw, p.p_away, p.p_over_2_5, p.p_btts
              FROM {table} p {join} WHERE p.match_id = ANY(:ids) ORDER BY p.match_id, p.predicted_at DESC"""
    with engine.connect() as c:
        return {r["match_id"]: dict(r) for r in c.execute(text(sql), {"ids": ids}).mappings()}


def _candidate(row: dict | None) -> dict:
    if not row:
        return {}
    return {"1": row["p_home"], "X": row["p_draw"], "2": row["p_away"], "O2.5": row["p_over_2_5"],
            "BTTS_Y": row["p_btts"]}


def rows(engine: Engine, day: date, decided: list[dict], board: list[dict]) -> list[dict]:
    """One row per match and base market: the decision and the three candidates. BTTS is
    `derived`: the tickets compute it from the 1X2 and over 2.5 (derived.py), not from a model."""
    ids = [d["id"] for d in decided]
    if not ids:
        return []
    hermes, lgbm = _own(engine, "predictions", ids, False), _own(engine, "side_predictions", ids, True)
    market = {m["id"]: m.get("market") or {} for m in board}
    goals = {m["id"]: GOALS.get(m.get("goals_source"), "hermes") for m in board}
    out = []
    for d in decided:
        sel = selections(d["p1"], d["p2"], d["p_over"])
        mk = market.get(d["id"], {})
        chosen = {"1": d["p1"], "X": 1 - d["p1"] - d["p2"], "2": d["p2"], "O2.5": d["p_over"],
                  "BTTS_Y": sel["BTTS_Y"] if d["p_over"] is not None else None}
        h, lg = _candidate(hermes.get(d["id"])), _candidate(lgbm.get(d["id"]))
        for k in MARKETS:
            if chosen[k] is None:
                continue
            out.append({"decided_on": day, "match_id": d["id"], "market": k, "prob": float(chosen[k]),
                        "source": _source(d, mk) if k in ("1", "X", "2") else "derived" if k == "BTTS_Y" else
                        ("market" if mk.get("O2.5") else goals.get(d["id"], "hermes")),
                        "p_hermes": h.get(k), "p_lightgbm": lg.get(k), "p_market": mk.get(k),
                        "market_captured_at": mk.get("captured_at"),
                        "scenarios": [f"{n['team']}: {n['scenario']}" for n in d["scenarios"]] or None,
                        "engine_version": ENGINE_VERSION})
    return out


def write(engine: Engine, records: list[dict]) -> int:
    """Upsert the morning's rows: a rerun on the same day replaces them, an earlier day stays."""
    import json

    if not records:
        return 0
    now = datetime.now(UTC)
    sql = text("""
        INSERT INTO decision_probabilities (decided_on, match_id, market, prob, source, p_hermes, p_lightgbm,
            p_market, market_captured_at, scenarios, engine_version, decided_at)
        VALUES (:decided_on, :match_id, :market, :prob, :source, :p_hermes, :p_lightgbm, :p_market,
            :market_captured_at, CAST(:scenarios AS jsonb), :engine_version, :decided_at)
        ON CONFLICT (decided_on, match_id, market, engine_version) DO UPDATE SET
            prob = EXCLUDED.prob, source = EXCLUDED.source, p_hermes = EXCLUDED.p_hermes,
            p_lightgbm = EXCLUDED.p_lightgbm, p_market = EXCLUDED.p_market,
            market_captured_at = EXCLUDED.market_captured_at, scenarios = EXCLUDED.scenarios,
            decided_at = EXCLUDED.decided_at""")
    with engine.begin() as c:
        c.execute(sql, [r | {"scenarios": json.dumps(r["scenarios"]) if r["scenarios"] else None,
                             "decided_at": now} for r in records])
    return len(records)


def save(artifacts_dir, day: date, records: list[dict]) -> str:
    """The morning's rows as artifacts/decisions/<day>.json, for the durable history (D130)."""
    import json
    from pathlib import Path

    path = Path(artifacts_dir) / "decisions" / f"{day.isoformat()}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(records, default=str, ensure_ascii=False, indent=1), encoding="utf-8")
    return str(path)
