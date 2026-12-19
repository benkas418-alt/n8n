"""D130, phase 0: durable history, ticket inputs kept for rebuilding, one list of the owner's teams."""

import json
from datetime import date
from pathlib import Path

import pytest

from footintel.analysis import bilan
from footintel.export import archive as A


class FakeStorage:
    """In-memory stand-in for Supabase Storage (same calls as archive.Storage)."""

    def __init__(self, corrupt: bool = False):
        self.objects: dict[str, bytes] = {}
        self.corrupt = corrupt

    def put(self, path, body, content_type):
        if path in self.objects:
            raise RuntimeError("409 already exists")
        self.objects[path] = body

    def get(self, path):
        b = self.objects.get(path)
        if b is not None and self.corrupt and path.endswith(".gz"):
            import gzip

            return gzip.compress(b"changed")
        return b


def _history(tmp_path: Path) -> Path:
    (tmp_path / "ticket_inputs").mkdir(parents=True)
    (tmp_path / "tickets_archive.json").write_text('{"2026-12-05": {"tickets": []}}')
    (tmp_path / "counter_archive.json").write_text("{}")
    (tmp_path / "ticket_inputs" / "2026-12-05.json").write_text('{"inputs": {}}')
    return tmp_path


def test_history_is_uploaded_checked_and_restored(tmp_path):
    src = _history(tmp_path / "a")
    st = FakeStorage()
    files = A.collect(src)
    assert set(files) == {"tickets_archive.json", "counter_archive.json", "ticket_inputs/2026-12-05.json"}
    m = A.upload_day(st, files, date(2026, 12, 5))
    assert m["status"] == "archived" and "daily/2026-12-05/manifest.json" in st.objects
    assert A.upload_day(st, files, date(2026, 12, 5))["status"] == "already archived"  # never overwritten
    A.restore_day(st, date(2026, 12, 5), tmp_path / "b")
    for name, raw in files.items():
        assert (tmp_path / "b" / name).read_bytes() == raw


def test_a_bad_copy_is_reported_and_leaves_no_manifest(tmp_path):
    st = FakeStorage(corrupt=True)
    with pytest.raises(RuntimeError, match="archive check failed"):
        A.upload_day(st, A.collect(_history(tmp_path)), date(2026, 12, 5))
    assert "daily/2026-12-05/manifest.json" not in st.objects


def test_ticket_archive_is_no_longer_cut(tmp_path):
    old = {"days": [{"date": "2026-09-01", "tickets": [{"tag": "A"}]}]}
    bilan.archive(tmp_path, old, date(2026, 9, 1))
    bilan.archive(tmp_path, {"days": [{"date": "2026-12-05", "tickets": [{"tag": "B"}]}]}, date(2026, 12, 5))
    assert set(json.loads((tmp_path / bilan.ARCHIVE).read_text())) == {"2026-09-01", "2026-12-05"}


def test_saved_inputs_rebuild_the_same_tickets(tmp_path):
    match = {"id": 1, "kickoff_date": "2026-12-06", "kickoff_utc": "2026-12-06T15:00:00Z", "competition": "ENG-PL",
             "home": "Arsenal", "away": "Everton", "p1": 0.62, "p2": 0.15, "p_over": 0.55, "source": "marché",
             "scenarios": [], "home_league": "ENG-PL", "away_league": "ENG-PL"}
    matches = [match | {"id": i, "home": h, "away": a}
               for i, (h, a) in enumerate([("Arsenal", "Everton"), ("Liverpool", "Fulham"), ("Brentford", "Leeds"),
                                           ("Newcastle", "Burnley"), ("Tottenham", "Wolves"), ("Brighton", "Hull")])]
    from footintel.analysis.tickets import BUILDER, day_tickets

    inputs = {"view": "hermes", "today": "2026-12-06", "builder": BUILDER, "matches": matches, "journal": []}
    out = {"days": json.loads(json.dumps(day_tickets(matches, {}, date(2026, 12, 6)), default=str))}
    path = bilan.save_inputs(tmp_path, inputs, out)
    saved = json.loads(path.read_text())
    assert bilan.rebuild(saved) == saved["days"] and saved["days"][0]["tickets"]


def test_settings_are_the_one_team_list():
    from footintel.analysis.tickets import FOLLOWED, NATIONAL_ALWAYS, owner_settings

    s = owner_settings()
    assert s["followed"]["ITA-SA"] == sorted(FOLLOWED["ITA-SA"]) and s["followed"]["ENG-PL"] == "*"
    assert set(s["national_always"]) == NATIONAL_ALWAYS and s["markets"]["GER-BL"] == "btts"
    static = Path(__file__).resolve().parents[1] / "src" / "footintel" / "api" / "static"
    for js in ("app.js", "value.js"):
        assert '"Lazio", "Inter"' not in (static / js).read_text()  # no second copy left in the site


def test_lecture_inputs_accept_a_datetime_kickoff():
    """The morning cycle calls the tickets directly: kickoff_utc is a datetime there (failing
    since 20/11, so the Lecture du jour stayed empty)."""
    from datetime import UTC, datetime

    from footintel.agents.analysts import GROUPS, group_inputs

    code = next(iter(GROUPS[0][1]))
    m = {"followed": True, "competition": code, "match": "Synthetic FC 1 – Synthetic FC 2",
         "kickoff_utc": datetime(2026, 12, 12, 17, 45, tzinfo=UTC), "alternatives": [], "scenarios": []}
    out = group_inputs({"date": "2026-12-12", "matches": [m]})
    assert out[0][1]["matchs"][0]["heure_utc"] == "17:45"
    assert group_inputs({"date": "2026-12-12", "matches": [m | {"kickoff_utc": "2026-12-12 17:45:00+00:00"}]}
                        )[0][1]["matchs"][0]["heure_utc"] == "17:45"


def test_inputs_without_builder_are_rebuilt_with_version_1():
    """D137: days saved before the odds-5 ticket keep their old tickets (no ticket E)."""
    match = {"id": 1, "kickoff_date": "2026-12-06", "kickoff_utc": "2026-12-06T15:00:00Z", "competition": "ENG-PL",
             "home": "Arsenal", "away": "Everton", "p1": 0.62, "p2": 0.15, "p_over": 0.55, "source": "marché",
             "scenarios": [], "home_league": "ENG-PL", "away_league": "ENG-PL"}
    matches = [match | {"id": i, "home": h, "away": a}
               for i, (h, a) in enumerate([("Arsenal", "Everton"), ("Liverpool", "Fulham"), ("Brentford", "Leeds"),
                                           ("Newcastle", "Burnley"), ("Tottenham", "Wolves"), ("Brighton", "Hull")])]
    old = bilan.rebuild({"inputs": {"today": "2026-12-06", "matches": matches, "journal": []}})
    new = bilan.rebuild({"inputs": {"today": "2026-12-06", "builder": "2", "matches": matches, "journal": []}})
    assert "E" not in {t["tag"] for t in old[0]["tickets"]}
    assert new[0]["tickets"][0]["tag"] == "E" and new[0]["tickets"][0]["odds"] >= 5


def test_btts_no_is_named_plainly_from_builder_3():
    """D139: the old words stay on days built by versions 1 and 2."""
    from footintel.analysis.tickets import BUILDERS, match_legs

    m = {"home": "Barcelona", "away": "Sociedad", "p1": 0.8, "p2": 0.07, "p_over": 0.78}
    new = {x["key"]: x["label"] for x in match_legs(m, {})}
    old = {x["key"]: x["label"] for x in match_legs(m, {}, BUILDERS["2"][2])}
    assert new["BTTS_N"] == "Au moins une équipe ne marque pas" and old["BTTS_N"] == "Les deux ne marquent pas"


def test_reasoned_ticket_takes_only_selections_that_pass_the_four_checks():
    """D140: ticket R uses checked selections only; every selection carries its reason."""
    from footintel.analysis.tickets import day_tickets

    teams = [("Arsenal", "Everton"), ("Liverpool", "Fulham"), ("Brentford", "Leeds"), ("Newcastle", "Burnley"),
             ("Tottenham", "Wolves"), ("Brighton", "Hull"), ("Bournemouth", "Sunderland")]
    matches = [{"id": i, "kickoff_date": "2026-12-20", "kickoff_utc": f"2026-12-20T{12 + i}:00:00Z",
                "competition": "ENG-PL", "home": h, "away": a, "p1": 0.55 + 0.03 * i, "p2": 0.18, "p_over": 0.55,
                "source": "marché", "scenarios": [],
                "counter": [{"text": "Everton marque souvent", "side": "a", "outcome": "dog_scores", "effect": 0.03,
                             "status": "piste"}] if i == 0 else []} for i, (h, a) in enumerate(teams)]
    day = day_tickets(matches, {}, date(2026, 12, 20))[0]
    legs = [x for m in day["matches"] for x in m["alternatives"]]
    assert all(len(x["checks"]) == 4 and x["reason"] for x in legs)
    arsenal = {x["key"]: x for x in day["matches"][0]["alternatives"]}
    assert arsenal["1UP_1"]["checks"][2] is False and "Everton marque souvent" in arsenal["1UP_1"]["reason"]
    # After the D141 correction, "both teams score" is as announced in the past: check 2 passes.
    assert all(x["checks"][1] for x in legs if x["key"] in ("BTTS_N", "BTTS_Y") and 0.3 <= x["prob"] < 0.7)
    r = [t for t in day["tickets"] if t["tag"] == "R"]
    assert all(x["ok"] for t in r for x in t["legs"])
    assert r or any(m.get("why") == "checks" for m in day["missing"])
    # A match priced by the site alone fails check 1.
    alone = day_tickets([matches[1] | {"source": "modèle"}], {}, date(2026, 12, 20))[0]
    assert all(not x["checks"][0] for x in alone["matches"][0]["alternatives"])


def test_btts_correction_raises_yes_and_keeps_old_builders():
    """D141: "both teams score" is corrected from builder 5 on; older days keep the raw value."""
    from footintel.analysis.derived import selections
    from footintel.analysis.tickets import match_legs

    raw = selections(0.55, 0.2, 0.55, btts_fix=False)["BTTS_Y"]
    fixed = selections(0.55, 0.2, 0.55)["BTTS_Y"]
    assert 0.01 < fixed - raw < 0.06
    m = {"home": "A", "away": "B", "p1": 0.55, "p2": 0.2, "p_over": 0.55}
    old = {x["key"]: x["prob"] for x in match_legs(m, {}, btts_fix=False)}
    assert abs(old["BTTS_Y"] - round(raw, 4)) < 1e-9
