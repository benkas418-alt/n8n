#!/usr/bin/env python3
# Licence register of every sound PitUp uses. Holds metadata only (no audio: the repository is public).
# The audio stays in the scratchpad or the sound library; this file says where each one comes from and what it allows.
# usage:
#   son_registre.py ajoute --id swoosh_q --fichier sfx/x.wav --source freesound --url URL --auteur NAME \
#                          --licence CC0-1.0 [--conditions "..."] [--note "..."]
#   son_registre.py liste [--licence inconnue]
#   son_registre.py verifie id1 id2 ...     # exit 1 if one is unknown, or not cleared for a commercial video
import argparse, datetime, json, os, sys

REG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "son", "registre.json")
# Licences cleared for a PitUp ad posted on social media, and what each asks for.
OK = {"CC0-1.0": "aucune condition", "domaine-public": "aucune condition", "synthese-maison": "aucune condition (fait par nous)",
      "Mixkit-SFX-Free": "usage commercial permis, pas de crédit ; interdit de redistribuer le son seul (donc jamais dans le dépôt)",
      "CC-BY-4.0": "créditer l'auteur dans la description", "CC-BY-3.0": "créditer l'auteur dans la description",
      "fondateur": "fourni par le fondateur, qui en répond"}


def load():
    return json.load(open(REG)) if os.path.exists(REG) else {"sons": {}}


def save(d):
    os.makedirs(os.path.dirname(REG), exist_ok=True)
    json.dump(d, open(REG, "w"), ensure_ascii=False, indent=1); open(REG, "a").write("\n")


p = argparse.ArgumentParser()
sp = p.add_subparsers(dest="cmd", required=True)
a = sp.add_parser("ajoute")
for k in ("id", "fichier", "source", "licence"):
    a.add_argument("--" + k, required=True)
for k in ("url", "auteur", "conditions", "note"):
    a.add_argument("--" + k, default="")
sp.add_parser("liste").add_argument("--licence")
sp.add_parser("verifie").add_argument("ids", nargs="+")
x = p.parse_args()
d = load()
if x.cmd == "ajoute":
    d["sons"][x.id] = {"fichier": x.fichier, "source": x.source, "url": x.url, "auteur": x.auteur, "licence": x.licence,
                       "conditions": x.conditions or OK.get(x.licence, "INCONNUES : ne pas utiliser dans une vidéo publiée"),
                       "note": x.note, "ajoute_le": datetime.date.today().isoformat()}
    save(d); print("ajouté", x.id, "->", d["sons"][x.id]["conditions"])
elif x.cmd == "liste":
    for k, v in sorted(d["sons"].items()):
        if not x.licence or v["licence"] == x.licence:
            print(f"{k:22} {v['licence']:16} {v['source']:14} {v['conditions']}")
else:
    bad = [i for i in x.ids if i not in d["sons"] or d["sons"][i]["licence"] not in OK]
    for i in x.ids:
        v = d["sons"].get(i)
        print(f"{i:22} {'ABSENT du registre' if not v else v['licence'] + ' : ' + v['conditions']}")
    if bad:
        print("BLOQUÉ :", ", ".join(bad), "(licence inconnue ou absente : remplacer le son ou obtenir ses conditions)")
    sys.exit(1 if bad else 0)
