"""D136: write the Lecture du jour once on a copy of the saved state, to check the Gemini key.

Run by the read-only model-check workflow (study lecture_check). Writes only in the check
folder; nothing goes to the site or by e-mail. Prints what was written, or why not.
"""

import json
import sys

sys.path.insert(0, "src")
from footintel.agents.analysts import group_inputs, write  # noqa: E402
from footintel.api.dashboard import tickets  # noqa: E402
from footintel.config import get_settings  # noqa: E402
from footintel.notify.tickets import local_today  # noqa: E402

days = [d for d in tickets().get("days", []) if d["date"] >= local_today().isoformat() and group_inputs(d)]
if not days:
    print("no match of the owner's teams: nothing to write")
    sys.exit(0)
r = write(days[0], get_settings().artifacts_dir)
with open("lecture_check.json", "w", encoding="utf-8") as fh:
    json.dump(r, fh, ensure_ascii=False, indent=1)
print(json.dumps(r, ensure_ascii=False, indent=1))
sys.exit(0 if r.get("groups") else 1)
