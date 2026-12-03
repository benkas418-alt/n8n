---
name: pitup-son
description: Chaîne de sound design PitUp. À utiliser pour toute vidéo PitUp qui a des bruitages, pour analyser le son d'une référence envoyée par le fondateur, pour chercher, fabriquer, contrôler ou remplacer un effet sonore. Dit dans quel ordre utiliser real-sound, earshot, free-audio, sound-effects, sound et les scripts PitUp, et ce qui bloque une livraison (licence inconnue, son masqué sur un téléphone).
---

# Sound design PitUp

Cette compétence n'ajoute pas d'outil : elle range ceux qui sont installés (`installer.sh son`, puis `installer.sh sondesign`).
**Pour une vidéo, la colonne vertébrale est `real-sound`** : liste des moments d'après l'image, recherche, contrôle de licence, mixeur, `qa.py`, mastering, crédits. Les étapes ci-dessous disent quoi brancher dessus.
Python : `/home/user/sonvenv/bin/python` (noté `PY`). Compétences : `~/.claude/skills/{sound,sound-effects,free-audio}`.
Avant de commencer, lire `pitup/memoire/1-essentiel/regles.md` (section son) et `pitup/memoire/2-dossiers/atelier-son.md`.

## 1. Analyser la référence (avant de chercher quoi que ce soit)

Pour chaque son de la vidéo de référence :

| Mesure | Outil |
|---|---|
| Où sont les événements, leur forme, leur hauteur au-dessus du fond | `earshot timeline <vidéo> --detail normal --json` |
| Ce que c'est (étiquettes) | `earshot describe <extrait.wav>` |
| Durée, LUFS, crête vraie, bords, brillance dans le temps | `PY ~/.claude/skills/sound/scripts/listen.py check <dossier> x.wav --curve` |
| Bandes d'octave dans le temps, notes tenues, attaques | `PY ~/.claude/skills/sound-effects/scripts/sfx.py readout x.wav` (`--view decay` pour l'attaque et la chute) |
| Spectrogramme à regarder | la planche de `listen.py check`, ou `sfx.py spectrogram` |
| Calage avec l'image | images extraites aux temps des événements (`ffmpeg -ss t`) |

Si la référence a de la voix ou de la musique, séparer d'abord (demucs). N'écrire que ce qui est mesuré : « enregistré ou synthétique » se dit seulement si la mesure le montre (bruit de fond, réverbération de pièce, partiels non harmoniques), sinon « non déterminé ».
Écrire une fiche par son dans le dossier du projet (`CUES.md`) : la source, la forme dans le temps, le sens à l'écran, les mesures.

## 2. Trouver le son, dans cet ordre

1. **Enregistrements à licence connue.**
   - `node ~/.claude/skills/free-audio/scripts/audio.mjs search "<mots>" --sfx --cc0` (Freesound et Wikimedia par l'API Openverse). Limites : aperçu mp3 128 kb/s, 20 requêtes par minute et 200 par jour.
   - Mixkit : `python3 -I /home/user/ext/sound/sxhzju_sfx/skills/sfx-sources/scripts/sfx.py mixkit <mot>` puis `get <dossier> mk:<id>` (WAV, licence Mixkit SFX Free).
   - earshot : `earshot rank "<description>" fichiers…` pour choisir, `earshot make "<description>"` (sons rendus à partir d'enregistrements du domaine public).
   - FSD50K (CC0, environ 7 Go) : `PY ~/.claude/skills/sound-effects/scripts/sfx.py samples --find "<mots>" --passing`, si la bibliothèque est installée.
   - Ne pas utiliser les commandes `freesound`, `pixabay` et `kenney` du script `sfx-sources` : elles lisent des pages que ces sites interdisent aux robots, ou contournent leur protection.
2. **Synthèse**, si aucun enregistrement ne convient : `sound-effects` (couches et recettes, variantes, page d'écoute) ; `sound` (`dsp.py` : résonateurs, FM, filtres) pour une source physique précise.
3. **Mélange** d'un enregistrement et de couches de synthèse (attaque, corps, grave, queue) dans un projet `sound-effects`.
4. Toujours **3 variantes au moins** de chaque son, chacune avec une note d'une ligne sur ce qui change.

Chaque son entre au registre avant tout usage : `python3 pitup/tools/son_registre.py ajoute --id … --source … --url … --auteur … --licence …`.

## 3. Contrôler (un son ne vaut rien parce que le code a tourné)

- Seul : `PY pitup/tools/son_qa.py mesure x.wav` (crête vraie sous −1 dBTP, bords à zéro, pas de clic, brillance) et lire la planche.
- Contre la référence : `PY pitup/tools/son_qa.py compare x.wav --ref ref.wav` (écart par bande, et les deux lectures d'earshot).
- Réel ou synthétique : `earshot realness fichiers…` (le juger sur la coupe utilisée).
- Dans un projet real-sound : `qa.py` (son masqué, clics, dureté, calage, niveau) est le contrôle de référence.
- Dans le mix, au moment prévu (pré-contrôle rapide, ou mix monté sans real-sound) : `PY pitup/tools/son_qa.py masque x.wav --mix mix_sans_fx.wav --at T --gain G --telephone`. Un son qui ne passe pas sur un téléphone est inutile : changer de son ou creuser sa bande dans la musique.
- Sur le fichier livré : `earshot describe` de chaque extrait (0,7 s) et comparaison au son seul.

## 4. Faire choisir le fondateur

Il écoute, je mesure. Page d'écoute à niveau égal : `PY ~/.claude/skills/sound/scripts/listen.py page manifest.json dossier --artifact`, publiée en artefact. Ne jamais livrer mon choix par défaut quand je lui ai demandé de choisir.

## 5. Bloquant avant livraison

- `python3 pitup/tools/son_registre.py verifie <ids>` : une licence inconnue bloque.
- Aucun fichier audio dans le dépôt : seulement les scripts, les fiches et le registre.
- Mix : plus de 10 dB de dynamique, −14 LUFS, crête vraie sous −1 dBTP après encodage AAC (`livrer.sh` le contrôle).
