"""D131 (phase 1): the single selection formula and the decision engine in shadow mode."""

from datetime import date

import pytest
from sqlalchemy import text


def test_tickets_use_the_single_formula():
    from footintel.analysis import derived, tickets

    assert tickets.probabilities is derived.selections
    assert tickets.dc_up is derived.dc_up
    assert "random order" in derived.ASSUMPTION


@pytest.mark.parametrize("p1,p2,p_over", [(0.55, 0.20, 0.58), (0.30, 0.42, None), (0.80, 0.06, 0.71)])
def test_selections_are_consistent(p1, p2, p_over):
    from footintel.analysis.derived import selections

    s = selections(p1, p2, p_over)
    assert all(0 <= v <= 1 for v in s.values())
    assert s["1"] + s["X"] + s["2"] == pytest.approx(1)
    assert s["BTTS_Y"] + s["BTTS_N"] == pytest.approx(1)
    for line in (1.5, 2.5, 3.5):
        assert s[f"+{line}"] + s[f"-{line}"] == pytest.approx(1)
    assert s["1UP_1"] >= s["1"] and s["2UP_1"] >= s["1"] and s["1UP_1"] >= s["2UP_1"]
    if p_over is not None:
        assert s["+2.5"] == pytest.approx(p_over, abs=0.01)


def _board(market=True):
    return {"id": 7, "home": "Synthetic FC A", "away": "Synthetic FC B", "competition": "SYN-1",
            "source_model": "routed_competition",
            "market": {"1": 0.5, "X": 0.27, "2": 0.23, "O2.5": 0.55} if market else None,
            "markets": [{"key": "1", "prob": 0.6}, {"key": "2", "prob": 0.15}, {"key": "O2.5", "prob": 0.5}]}


def test_decide_keeps_the_market_rule():
    from footintel.analysis.decision import decide

    # A cup match is never moved by scenarios: the market's numbers as they are.
    d = decide(_board(), None, "cup", None)
    assert (d["p1"], d["p2"], d["p_over"], d["source"]) == (0.5, 0.23, 0.55, "marché")
    d = decide(_board(market=False), None, "league", None)
    assert (d["p1"], d["p2"], d["p_over"], d["source"]) == (0.6, 0.15, 0.5, "modèle")
    lg = _board() | {"source_model": "lightgbm"}
    assert decide(lg, None, "league", None, lightgbm=True)["source"] == "LightGBM"
    assert decide(_board() | {"market": None, "markets": []}, None, "league", None) is None


def test_source_names():
    from footintel.analysis.decision import _source

    mk = {"1": 0.5, "2": 0.23}
    assert _source({"source": "marché", "p1": 0.5, "p2": 0.23}, mk) == "market"
    assert _source({"source": "marché", "p1": 0.52, "p2": 0.22}, mk) == "adjusted"
    assert _source({"source": "modèle", "p1": 0.6, "p2": 0.15}, {}) == "hermes"
    assert _source({"source": "LightGBM", "p1": 0.6, "p2": 0.15}, {}) == "lightgbm"


def test_shadow_rows_are_written_once_per_day(db, tmp_path):
    from footintel.analysis import decision

    board = [_board() | {"goals_source": "bookmakers"}]
    decided = [{"id": 7, "p1": 0.5, "p2": 0.23, "p_over": 0.55, "source": "marché", "scenarios": []}]
    day = date(2026, 12, 11)
    recs = decision.rows(db, day, decided, board)
    assert [r["market"] for r in recs] == list(decision.MARKETS)
    by = {r["market"]: r for r in recs}
    assert by["X"]["prob"] == pytest.approx(0.27) and by["1"]["source"] == "market"
    assert by["1"]["p_market"] == 0.5 and by["1"]["p_hermes"] is None
    assert by["O2.5"]["source"] == "market" and by["BTTS_Y"]["source"] == "derived"
    assert decision.write(db, recs) == 5
    assert decision.write(db, recs) == 5  # a rerun the same morning replaces, never doubles
    with db.connect() as c:
        assert c.execute(text("SELECT count(*) FROM decision_probabilities")).scalar() == 5
    assert decision.save(tmp_path, day, recs).endswith("decisions/2026-12-11.json")


def test_shadow_is_off_by_default(monkeypatch):
    from footintel.config import Settings

    monkeypatch.delenv("DECISION_ENGINE", raising=False)
    assert Settings(_env_file=None).decision_engine == "off"
    with pytest.raises(ValueError):
        Settings(_env_file=None, decision_engine="on")


def test_tickets_are_kept_for_good_and_settled(db, tmp_path, monkeypatch):
    """D134 (phase 2): the archive file goes into the tickets tables once; a replaced day is
    replaced; legs are settled with the Bilan's rules."""
    import json

    from footintel.analysis import ticket_store

    leg = {"match_id": 11, "key": "1", "label": "Victoire A", "prob": 0.6, "fair": 1.67, "price": 1.6,
           "known": False, "source": "marché"}
    t = {"tag": "D", "name": "Court", "prob": 0.36, "odds": 2.6, "ev": -0.05,
         "legs": [leg, leg | {"match_id": 12, "key": "+2.5"}]}
    path = tmp_path / "tickets_archive.json"
    path.write_text(json.dumps({"2026-12-11": {"tickets": [t], "from": "2026-12-10"}}))
    assert ticket_store.import_archive(db, tmp_path) == {"tickets": 1, "legs": 2, "unchanged": 0}
    assert ticket_store.import_archive(db, tmp_path) == {"tickets": 0, "legs": 0, "unchanged": 1}
    path.write_text(json.dumps({"2026-12-11": {"tickets": [t | {"odds": 2.7}], "from": "2026-12-11"}}))
    assert ticket_store.import_archive(db, tmp_path)["tickets"] == 1  # the day's own version replaces
    with db.connect() as c:
        assert c.execute(text("SELECT count(*) FROM tickets")).scalar() == 1
        assert c.execute(text("SELECT count(*) FROM ticket_legs")).scalar() == 2

    monkeypatch.setattr(ticket_store, "_results", lambda conn, ids: {11: {"hg": 2, "ag": 0, "goals": None}})
    assert ticket_store.settle(db) == {"legs_settled": 1, "tickets_closed": 0}  # match 12 not played
    monkeypatch.setattr(ticket_store, "_results", lambda conn, ids: {12: {"hg": 1, "ag": 0, "goals": None}})
    assert ticket_store.settle(db) == {"legs_settled": 1, "tickets_closed": 1}
    with db.connect() as c:
        assert c.execute(text("SELECT state FROM tickets")).scalar() == "perdu"
    w = ticket_store.window(db, 30, date(2026, 12, 20))
    assert w == {"D": {"played": 1, "won": 0, "announced": 0.36}}
