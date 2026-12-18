"""D137-D138: build the weekend scenarios and the tickets once on a copy of the saved state.

Run by the read-only model-check workflow (study scenarios_check). Writes only
scenarios_check.json in the check folder; nothing goes to the site or by e-mail.
"""

import json
import sys

sys.path.insert(0, "src")
from footintel.api.dashboard import scenarios, tickets  # noqa: E402

sc = scenarios()
tk = tickets()
out = {"scenarios": sc, "tickets": [{"date": d["date"], "tickets": [{"tag": t["tag"], "odds": t["odds"], "prob": t["prob"],
                                                                    "legs": [x["label"] for x in t["legs"]]}
                                                                   for t in d["tickets"]]} for d in tk["days"]]}
with open("scenarios_check.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1, default=str)
print(f"weekend {sc['from']} to {sc['to']}: {len(sc['matches'])} matches")
for m in sc["matches"][:40]:
    s = m["scenes"]
    win = next(x for x in s["main"] if x["code"] == "fav_win")
    back = next(x for x in s["turns"] if x["code"] == "comeback")
    print(f"{m['date']} {m['home']} - {m['away']} [{m['source']}] {s['band']}: fav wins now {win['now']:.2f}, "
          f"past {win['past']}; comeback past {back['past']}; timing {len(m['timing'])}; signals {len(m['signals'])}; "
          f"level {m['level']}")
for d in out["tickets"]:
    print(d["date"], [(t["tag"], t["odds"], round(t["prob"], 3), len(t["legs"])) for t in d["tickets"]])
sys.exit(0 if sc["matches"] else 1)
