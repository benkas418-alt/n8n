"""D130, phase 0: the tickets of real days, rebuilt exactly from the inputs saved that morning.

The files in tests/data/ticket_reference/ are copies of artifacts/ticket_inputs/<day>.json from the
durable history (footintel restore-history). Any later change that alters the tickets of these days
fails here and must be explained."""

import json
from pathlib import Path

import pytest

from footintel.analysis.bilan import rebuild

DATA = Path(__file__).resolve().parent / "data" / "ticket_reference"
DAYS = sorted(DATA.glob("*.json")) if DATA.exists() else []


@pytest.mark.skipif(not DAYS, reason="reference days not yet collected (five cycles from 2026-12-06)")
@pytest.mark.parametrize("path", DAYS, ids=[p.stem for p in DAYS])
def test_reference_day_is_rebuilt_exactly(path):
    saved = json.loads(path.read_text(encoding="utf-8"))
    assert rebuild(saved) == saved["days"]
