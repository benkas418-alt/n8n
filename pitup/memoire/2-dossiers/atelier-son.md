# Dossier : l'atelier de sound design (3 déc.)

Demande : « Je veux un véritable environnement professionnel de sound design, pas un générateur de bruitages approximatifs. »
Il a envoyé 4 dépôts : `MichaelBarney/agent-skills`, `ruminoob/sound-skill`, `sxhzju/sfx`, `owoevan-dev/sfx-skill`.
Remise en place : `bash pitup/memoire/3-atelier/installer.sh son` (earshot), puis `installer.sh sondesign`. Mode d'emploi au quotidien : compétence `pitup-son`.

## Audit (3 déc.)

| Outil | Ce qu'il fait | Licence | État | Décision |
|---|---|---|---|---|
| earshot (déjà là) | écoute : `timeline`, `describe`, `match`, `rank`, `find`, `realness` (enregistré ou synthétique), `compare`, `critique` ; fabrique aussi des sons (`make`, `build`) à partir de 692 enregistrements du domaine public | MIT ; sons rendus à partir du domaine public | installé | l'oreille de toute la chaîne |
| `real-sound` (déjà là, **inutilisée** dans les dernières vidéos) | chaîne complète pour une vidéo : liste des moments à sonoriser d'après l'image, recherche Freesound et Mixkit, contrôle de licence (`audit.py`), mixeur JSON, contrôle (`qa.py` : clics, son masqué, dureté sur téléphone, calage, niveau), mastering, crédits, mux | MIT | installé | **colonne vertébrale** de chaque vidéo |
| `sound` (ruminoob) | synthèse en Python (résonateurs, FM, filtres, réverbes), planche de contrôle (`listen.py check` : LUFS, crête vraie, bords, brillance), page d'écoute à niveau égal | MIT | installé | synthèse fine et planches |
| `sound-effects` (owoevan) | sons en couches (attaque, corps, grave, queue), recettes, variantes, `readout` (bandes d'octave dans le temps, notes, attaques), FSD50K (CC0), page d'écoute avec retours | MIT | installé, sans FSD50K | mesure de référence et synthèse en couches |
| `free-audio` (MichaelBarney) | recherche Freesound / Wikimedia / Jamendo par l'API Openverse, filtre CC0, `CREDITS.md` automatique | MIT | installé | recherche de sons à licence connue |
| `sfx-sources` (sxhzju) | recherche Mixkit, Pixabay, Kenney, Freesound | MIT | **non installé comme compétence** | seule la commande `mixkit` est permise : la recherche Freesound lit `/search/` (interdit par leur robots.txt), Kenney interdit les robots de Claude, Pixabay est lu en contournant sa protection |

Environnement Python commun : `/home/user/sonvenv` (numpy 2.1.2 épinglé par `sound-effects`, scipy, soundfile, matplotlib, pyloudnorm, pedalboard). earshot garde son propre venv.

Conflits trouvés :
- `sound` dit « rester sur la synthèse sauf demande » ; `real-sound` dit « le code ne génère jamais un son ». Sa mission tranche : bibliothèques d'abord, synthèse ensuite, mélange possible.
- Trois outils de recherche (real-sound, free-audio, sfx-sources) : free-audio pour chercher, Mixkit par sfx-sources, real-sound pour le contrôle de licence et le mix.
- Ses packs TikTok/Instagram (`sfx/s8`, `sfx/s10`, utilisés dans la v9 et la 3D v1) n'ont ni auteur ni conditions connus : bloqués par le registre (`son_registre.py verifie`) tant qu'il n'a pas donné leur source.

Ce qui manque :
- Originaux Freesound en WAV : la clé API est gratuite, mais les conditions de l'API (freesound.org/help/tos_api, lues le 3 déc.) disent que l'usage commercial de l'API « sera négocié au cas par cas » avec l'UPF. Position proposée : pas de clé. **Décision du fondateur (3 déc.) : utiliser l'API**, clé gratuite. La clé (en-tête `Authorization: Token`) donne la recherche et les aperçus ; le téléchargement de l'original exige OAuth2 (connexion du compte, jeton de 24 h), donc les originaux restent à télécharger par lui sur le site. On travaille avec les aperçus (ogg HQ par real-sound, mp3 128 kb/s par Openverse) et les WAV de Mixkit ; si un son précis exige l'original, le fondateur le télécharge lui-même sur le site avec un compte, sous la licence du son.
- FSD50K (6 718 enregistrements CC0 triés) : 2,9 Go à télécharger, 7,2 Go en tout, à refaire à chaque nouveau conteneur. À son accord.
- Surge XT et les instruments échantillonnés (`music-production`, 1 à 12 Go) : seulement pour les sons tonals qui sonnent longtemps. Pas installé.
- Packs Kenney (CC0) : à télécharger par lui, puis `sfx.py samples --add`.

## Architecture

```mermaid
flowchart LR
  R[Référence du fondateur] --> A[Analyse : earshot timeline / describe / realness, readout, listen.py check]
  A --> F[Fiches CUES.md : source, forme, sens, mesures]
  F --> S1[1. Bibliothèques à licence connue : free-audio CC0, Mixkit, FSD50K, earshot make]
  S1 -->|rien ne convient| S2[2. Synthèse : sound-effects couches, sound dsp.py]
  S1 --> M[3. Mélange enregistrement + couches]
  S2 --> M
  M --> V[Variantes x3]
  V --> Q[Contrôle : son_qa mesure / compare / masque --telephone, earshot rank / realness]
  Q --> L[Registre des licences : son_registre.py]
  L --> P[Page d'écoute : il choisit]
  P --> X[Mix et contrôle final : real-sound qa.py, livrer.sh]
```

Scripts PitUp ajoutés (seulement ce qui manquait) :
- `pitup/tools/son_qa.py` : `mesure` et `compare` appellent les compétences ; `masque` est le seul ajout : il dit si un son passe au-dessus du mix, bande par bande, au moment prévu, avec `--telephone` (coupe sous 200 Hz, approximation d'un haut-parleur de téléphone). Pour une vidéo montée avec real-sound, le contrôle de référence reste `qa.py`.
- `pitup/tools/son_registre.py` + `pitup/son/registre.json` : registre des licences (métadonnées seulement, aucun son dans le dépôt).

## Premières mesures (3 déc.)

- Le swoosh de son pack (`sfx/s10/swoosh.wav`) : 95 % de son énergie sous 108 Hz (`readout`). C'est un souffle grave : un kick ou une voix le couvre, et un téléphone ne le reproduit presque pas.
- Test `masque --telephone` sur le mix de la Motion 3D v1 : les deux swooshs (écart +1,4 et −1,8 dB) et le flash (+3,2 dB) sont masqués ; UI Pop (+10,4 dB) et UI Start (+14,2 dB) passent. C'est le même résultat qu'earshot sur le fichier livré : l'outil est cohérent avec l'écoute.
- `earshot realness` : son swoosh et un whoosh CC0 de Freesound (qubodup, 60026) sont « réels ou produits par des pros » (0,96 et 0,95) ; son UI Pop est « incertain » (0,21 : niveau trop régulier, comme un oscillateur).
- `earshot rank "a fast airy whoosh that passes by"` : swoosh du pack z +5,2, slice whoosh +4,4, whoosh CC0 +4,2 (tous « strong »).
- Le whoosh CC0 en aperçu mp3 commence à −34 dB et finit à −28 dB (`listen.py check`) : il faut des fondus avant de l'utiliser.
- Mixkit, licence lue sur leur site le 3 déc. : usage commercial permis, y compris sur les réseaux sociaux, pas de crédit ; interdit de redistribuer le son seul.
