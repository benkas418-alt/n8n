"""D135: betPawa pages pasted by the owner, linked to matches, merged into the journal."""

import csv
import json
import shutil
import subprocess
from pathlib import Path

import pytest

WEB = Path(__file__).resolve().parents[1] / "web" / "betpawa-paste.js"


def _cands():
    return {"2026-12-13": [{"id": 1, "day": "2026-12-13", "home": "Man United", "away": "Liverpool"},
                           {"id": 2, "day": "2026-12-13", "home": "Arsenal", "away": "Chelsea"},
                           {"id": 3, "day": "2026-12-13", "home": "Bayern Munich", "away": "Dortmund"}]}


def test_pasted_names_are_linked_only_when_clear():
    from footintel.analysis.betpawa_paste import link

    row = {"date": "2026-12-13", "home": "Manchester United", "away": "Liverpool"}
    assert link(row, _cands(), {})["id"] == 1
    assert link(row | {"home": "Bayern München", "away": "Borussia Dortmund"}, _cands(), {})["id"] == 3
    assert link(row | {"date": "2026-12-12"}, _cands(), {})["id"] == 1  # one day apart (time zones)
    assert link(row | {"home": "Real Madrid", "away": "Getafe"}, _cands(), {}) is None
    assert link(row | {"home": "Gunners"}, _cands(), {("betpawa", "Gunners"): "Arsenal"}) is None  # away differs
    assert link({"date": "2026-12-13", "home": "Gunners", "away": "Chelsea"}, _cands(),
                {("betpawa", "Gunners"): "Arsenal"})["id"] == 2


def test_pasted_prices_join_the_journal(tmp_path):
    from footintel.analysis.betpawa_paste import COLUMNS, FILE, pasted_rows
    from footintel.analysis.tickets import load_journal

    with (tmp_path / FILE).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerow({"captured_at": "2099-01-01T10:00", "source": "paste", "book": "betpawa.cd",
                    "match_date": "2099-01-02", "home": "Synthetic FC 1", "away": "Synthetic FC 2",
                    "market": "1UP", "selection": "1", "price": "1.72"})
    rows = pasted_rows(tmp_path)
    j = load_journal(pasted=rows)
    assert j[("Synthetic FC 1", "Synthetic FC 2", "1UP_1")] == 1.72


def test_import_marks_each_paste(monkeypatch, tmp_path):
    from footintel.analysis import betpawa_paste as bp

    calls = []

    def fake(url, key, method="GET", body=None):
        calls.append((method, url, body))
        if method == "GET":
            return [{"id": 7, "created_at": "2026-12-10T11:05:00+00:00", "rows": [
                {"date": "2026-12-13", "home": "Manchester United", "away": "Liverpool", "market": "1X2",
                 "selection": "H", "price": 3.1},
                {"date": "2026-12-13", "home": "Unknown FC", "away": "Nobody", "market": "1X2",
                 "selection": "H", "price": 2.0}]}]
        return None

    monkeypatch.setattr(bp, "_request", fake)
    monkeypatch.setattr(bp, "_candidates", lambda engine, days: _cands())
    assert bp.import_pastes(None, "https://x.supabase.co", "k", tmp_path) == {"pastes": 1, "matched": 1, "unmatched": 1}
    patch = next(c for c in calls if c[0] == "PATCH")
    assert patch[1].endswith("id=eq.7") and patch[2]["import_note"]["names"] == ["Unknown FC – Nobody"]
    assert bp.pasted_rows(tmp_path)[0]["home"] == "Man United"


@pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
def test_browser_reader_reads_a_page():
    script = (f"const {{parse}} = require({json.dumps(str(WEB))});"
              "const r = parse('13/12 15:00\\nArsenal\\nChelsea\\n1\\n1.85\\nX\\n3.60\\n2\\n4.20\\n+245\\n"
              "Demain 20:00\\nInter\\nMilan\\n1,90\\n3,30\\n4,10', '1X2', new Date('2026-12-10T10:00:00Z'));"
              "console.log(JSON.stringify(r.rows.map(x => [x.home, x.selection, x.price, x.date])));")
    out = json.loads(subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout)
    assert out[:3] == [["Arsenal", "H", 1.85, "2026-12-13"], ["Arsenal", "D", 3.6, "2026-12-13"],
                       ["Arsenal", "A", 4.2, "2026-12-13"]]
    assert out[3] == ["Inter", "H", 1.9, "2026-12-11"] and len(out) == 6
