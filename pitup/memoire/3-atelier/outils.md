# Atelier : outils, compétences et contrôles

## Remettre l'atelier en place

```bash
bash pitup/memoire/3-atelier/installer.sh etat     # ce qui est là, ce qui manque, disque libre
bash pitup/memoire/3-atelier/installer.sh skills   # compétences (testé le 15 nov. : 55 remises en place)
bash pitup/memoire/3-atelier/installer.sh voix     # VoxCPM2 + faster-whisper (environ 3 Go ; non re-testé sur conteneur neuf)
bash pitup/memoire/3-atelier/installer.sh son      # earshot (environ 3 Go ; non re-testé sur conteneur neuf)
bash pitup/memoire/3-atelier/installer.sh sondesign # compétences sound, sound-effects, free-audio + venv /home/user/sonvenv (testé le 3 déc.)
bash pitup/memoire/3-atelier/installer.sh video     # 23 compétences motion (dont GSAP officiel et Motionsmith) + Blender 5.2.5 LTS dans /home/user/ext/blender (testé le 3 déc.)
```

N'installer que le module utile à la demande : la voix et le son pèsent 3 Go chacun et le disque est petit.

## Quel outil pour quel travail

Tous les scripts sont dans `pitup/tools/`. Chaque script porte son mode d'emploi dans ses premières lignes.

| Travail | Outil |
|---|---|
| Monter une pub ou un film de marque | `build_rj2.py` (dernier en date), `build_ad2.py`, `build_ad.py` |
| Monter un motion design | `build_mc3.py`, `build_mc.py` (calé sur les mots) |
| Monter une vidéo produit ou une story | `build_story.py` + `pitup/cfg/*.json` |
| Rendre la vidéo | `npx -y hyperframes@0.8.181 render . --quality high --fps 30 -o renders/x.mp4` |
| Aperçu rapide d'images clés | `node frames.cjs page.html prefixe t1 t2…` (les vidéos ne jouent pas dans cet aperçu) |
| Générer la voix | `vox_clone_texts.py` (recette validée) ; `vox_cont.py` (ancien mode, refusé) |
| Transcrire une vidéo | `pip install faster-whisper`, puis passer l'audio décodé par ffmpeg (tableau numpy 16 kHz) : passer le fichier directement plante (`av.open() ... metadata_errors`). Script : `python3 -I pitup/tools/transcrire.py <fichiers>` |
| Juger une prise de voix | transcription whisper, `phones.py` (phonèmes), `voice_human.py` (écart à la vraie voix), `voice_qa.sh` |
| Mixer voix et musique | `motion_mix.py` (recette validée) ; `mix_duck_end.py` (ancien) |
| Écouter un son sans oreilles | `cd /home/user/leonxlnx/earshot && .venv/bin/python -m earshot critique fichier.wav` |
| Étalonner les plans | `grade.py entrée sortie` |
| Ralentir un plan | `minterpolate=fps=60:mi_mode=mci,setpts=N*PTS,fps=30` (jamais de duplication d'images) |
| Retirer un filigrane | recadrage d'abord ; sinon `lama_wm.py`, `tiktok_clean.py` |
| Carrousels | `pitup/carousel-rdc/` (`index11.html` carré, `index916.html` vertical) |

## Compétences à charger selon la demande

- **Texte, script, description** : `pitup-content-engine`, `conversion-copywriting-engine`, `viral-psychology-strategist`.
- **Vidéo** : `pitup-motion` d'abord (elle dit l'ordre), `hyperframes` (moteur), `motionsmith` (brief, finition, contrôles), `gsap-*`, puis `motion-art-direction` → `motion-doctrine`, `cut-the-curve`, `seam-craft` (transitions) ; selon le besoin `shot-composition`, `animation-principles`, `color-motion`, `logo-animation`, `motion-background`, `beat-sync-editing`, `captions-overlay`, `oversized-cursor`, `design-motion-principles`, `video-shotcraft`. Remotion (`remotion-video`, `remotion-motion-graphics`) seulement après le contrôle de licence. Détail : `2-dossiers/atelier-video.md`.
- **Son** : `pitup-son` d'abord (elle dit l'ordre), puis `real-sound`, `earshot`, `free-audio`, `sound-effects`, `sound`. Détail : `2-dossiers/atelier-son.md`.
- **Apprentissage** : `pitup-apprentissage` (toujours).

## Contrôles avant chaque livraison

1. **Image** : extraire 10 à 20 images clés et les regarder (textes lisibles, rien qui se chevauche, aucun interdit, plan net).
2. **Voix** : chaque prise transcrite ; le mix final transcrit aussi (tous les mots reconnus par-dessus la musique).
3. **Son** : `ffmpeg -i fichier -af ebur128=peak=true -f null -` sur le fichier livré. Viser −14 à −17 LUFS, crête sous −1 dB.
4. **Rendu** : aucun clip HDR (`ffprobe color_transfer` doit dire bt709 ou smpte170m) ; plus de 1 Go de disque libre.
5. **Rapport** : dire ce qui a été vérifié, ce qui ne l'a pas été, et les défauts connus.

## Fichiers hors dépôt (à redemander au fondateur)

- Voix : `audio/soeur/ref.wav`, `audio/soeur/full.wav`, référence de la « jumelle ».
- Musique : Tems « Me & U » et les autres morceaux fournis.
- Plans vidéo : dossier `story/v/`, vidéo de @djeudy_243.
- Captures et enregistrements d'écran de l'appli montrant de vrais utilisateurs.
- Il existe un **kit média** (archive du 13 nov.) qu'il a reçu : le lui redemander en premier.

## Environnement

- Sessions dans un conteneur cloud éphémère : tout ce qui n'est pas poussé sur la branche est perdu.
- Le dossier de travail (`scratchpad`) n'est pas durable : y fabriquer, mais ranger les scripts et les notes dans le dépôt.
- Disque très limité (environ 1 Go libre) : supprimer les anciens rendus et les téléchargements au fur et à mesure.

## Sites d'inspiration (envoyés par le fondateur, 18 nov.)

- Are.na (motion, typo, composition), Eyecannndy (nom et exemple de chaque effet de montage), Color-hex (palettes), Behance (projets de designers), Cari (esthétiques nommées, moodboards).
- Usage : chercher une idée de mouvement ou de transition, puis l'appliquer dans la DA PitUp (jamais copier un univers).

## Théorie de design envoyée par le fondateur (19 nov.)

- **Échelle typographique** (vidéo « stop guessing text sizes ») : choisir une taille de base, puis multiplier ou diviser par un ratio fixe (1,618 = nombre d'or ; ratio plus grand = hiérarchie plus marquée, plus « premium »). Pour nos vidéos : 34 → 55 → 89 → 144 → 233 px (base 34, ratio 1,618). Appliqué dans `build_cmd.py` (variable `SCALE`).
- **Quatre styles d'une même affiche** : audacieux (deux couleurs qui contrastent, titre exagéré), minimaliste (peu d'éléments, texte petit, beaucoup d'espace), affiche de film (sombre, lumière dramatique, couleurs 60-30-10), éditorial (la photo raconte la même histoire que le texte, deux typographies).
- **Règle 60-30-10 pour PitUp** : 60 % fond clair, 30 % bleu #1f88c9, 10 % accent (bleu nuit #0d1b2a du texte).
- **20 principes d'UX et d'animation** (capture Instagram) : les 12 principes d'animation (anticipation, follow-through, ease in/out, arcs, action secondaire, timing, exagération…) et les lois d'UX (Fitts, Hick, Miller, Doherty, Postel, Jakob). Loi de Jakob : « ton appli doit marcher comme celles qu'on connaît » (ex. panier en haut à droite).

## Retirer des autocollants d'un plan filmé en voiture (19 nov.)

- Demande : enlever les autocollants du pare-brise et « reconstruire ces parties, pas flouter ».
- Ce qui ne marche pas sur un plan tenu à la main : masque fixe, alignement ECC sur le tableau de bord, reconstruction par images voisines (la rue et les autocollants bougent presque ensemble).
- Ce qui marche : `pitup/tools/sticker_track_lama.py in.mp4 out.mp4 masks.json ref t0 t1` : chaque autocollant suivi par sa propre texture (corrélation, recherche locale, chaînée), LaMa à chaque image, bords fondus, léger mélange avec les images voisines. Masques à tracer sur l'image lue par OpenCV (débit variable : les numéros d'image diffèrent de ffmpeg).
- Limite : légère différence de teinte possible dans les grandes zones refaites ; vérifier en zoom.

## Réinitialisation de l'environnement (25 nov.)

- Le scratchpad, les fichiers envoyés (musiques, voix de référence de la sœur) et les outils installés ont disparu. Réinstallé : `installer.sh voix` + `son`, demucs dans le venv voxcpm, OpenCV système, extras d'écoute d'earshot (torch CPU).
- Ressources graphiques réutilisables dans le dépôt : `pitup/shared-assets/` (icône blanche, logo texte, slogan, polices Poppins, gsap) et `pitup/carousel-rdc/` (badges App Store et Google Play).
- À redemander au fondateur : référence de la voix de la sœur, musiques (Tems « Me & U », Raindance, Drake…).

## Inventaire du dépôt (25 nov.) : ce qui n'est PAS perdu

- Logos de 24 boutiques : `pitup/videos/pitup-story/assets/shops/` (+ `names.json`). Autres logos : `pitup/tools/shoplogo.cjs <nom>` les cherche sur pi-tup.com.
- Écrans de l'appli : `appshot.cjs` (accueil, marketplace, shopping, produit, boutique), `cartshot.cjs`, `loginshot.cjs`, `cardlogo.cjs` capturent pi-tup.com en vue mobile (site joignable depuis le conteneur). Ce sont des captures fixes : un enregistrement d'écran filmé reste à demander.
- Photos réelles et articles : `pitup/videos/pitup-story/assets/real/` et `st/`.
- Voix : `phones.py` (phonèmes, pour vérifier « pit-ap »), `voice_human.py`, `prep_soeur.py`, `room_tail.py`, `add_breath.py`, `wiener_denoise.py`, `voice_qa.sh`, `vox_cont*.py`.
- Mixage et rythme : `mix_duck.py`, `mix_bed.py`, `beats*.py`, `music.py`.
- Téléphone 3D : `glbshot.cjs` (le modèle .glb n'est pas dans le dépôt).
- Notes marketing du 21 nov. (présentes seulement sur master) : copiées dans `2-dossiers/marketing-et-motion.md`.
- Aucune autre branche distante ne contient de fichier PitUp absent de notre branche, à part `ccr-66613461-5optll` (`pitup/tiktok-veille/`, un workflow de veille TikTok).

## Dépôts envoyés le 27 nov. (étudiés, clonés dans `/home/user/ext/`)

| Dépôt | Ce que c'est | Pour nous |
|---|---|---|
| `Vincentwei1021/video-shotcraft` (Apache-2.0) | Compétence Claude Code : 125 fiches de plans animés avec le code de démonstration (Remotion), une méthode en 6 étapes (capture des vraies pages, découpage, calage sur le rythme, sons, contrôle image par image), un outil de recherche de bruitages sur Freesound | **Utile.** Fiches à adapter en HyperFrames : `speed-ramp-freeze` (ralenti), `logo-shrink-wordmark-lockup` et `white-flash-logo-simplify-cut` (fins de logo), `radial-ripple-phone-chips`, `deck-deal-flyin`, `card-stack` (articles), `flying-words`, `lead-word-zoom-assemble` (texte), `beat-cut-moves` (coupes sur le rythme), `crash-zoom-punch`. Les fiches sont en chinois. Installée comme compétence (`installer.sh skills`). |
| `ayghri/i-have-adhd` (MIT, commit f53642f, 5 déc.) | Compétence de style de réponse : l'action d'abord, des étapes numérotées, pas de digression, l'état rappelé à chaque tour, des durées précises, pas de formule d'ouverture ni de clôture. Lue avant installation : du texte seulement ; le crochet de démarrage optionnel ne fait que relire SKILL.md, sans réseau. | **Installée** (`installer.sh skills`). Ne s'active qu'à la demande : `/i-have-adhd`. S'arrête avec « stop adhd mode ». Mode permanent non activé (il faudrait le fichier `~/.claude/.i-have-adhd-always` et le crochet du plugin). |
| — son outil `assets/scripts/sfx-source.py` | Recherche de vrais enregistrements sur Freesound, sans clé, licence CC0 par défaut | **Utile, avec accord du fondateur.** Ex. : un vrai déclencheur d'appareil argentique (« Pentax K1000 Camera Shutter », fs:579883, CC0). `python3 -I assets/scripts/sfx-source.py search "camera shutter click" --max-duration 2`. Ses sons de modèle (`template/public/audio`) viennent de Mixkit : ne pas les utiliser (règle « aucun bruitage de banque »). |
| `processing/p5.js` (v2.4.0, installé dans `/home/user/ext/npm/node_modules/p5/lib/p5.min.js`) | Bibliothèque de dessin génératif sur canvas (particules, formes, bruit) | Possible pour des fonds ou des effets génératifs dans la DA. Charger depuis jsdelivr avec une version exacte ; en mode `noLoop()` et redessiner à partir du temps de la timeline GSAP, sinon le rendu HyperFrames (qui saute d'image en image) n'est pas reproductible. |
| `danielwh2/cuelume` | 14 sons d'interface synthétisés (Web Audio) | **Refusé par le fondateur** (27 nov. : « juste p5.js et video-shotcraft »). Désinstallé. |
| `elevenlabs/skills` | Compétences pour l'API ElevenLabs | **Refusé par le fondateur** (27 nov.). Désinstallé ; règle « jamais ElevenLabs » inchangée. |

## Charte et contrôle avant livraison (27 nov.)

- Charte lisible par le code : `pitup/charte/charte.json` (couleurs, polices, échelle de tailles, formats, textes interdits, règle acheteurs/vendeurs, fin « Disponible sur » + badges, sons bannis, musiques déjà utilisées, volume −14 LUFS). Idée tirée du dépôt `langchain-ai/lca-managed-agents`, sans LangChain ni clé.
- Contrôle : `python3 pitup/tools/charte_lint.py <projet> --video rendu.mp4 --script build.py --musique nom:début`. ERREUR = livraison bloquée ; ATTENTION = à dire au fondateur (ex. musique déjà utilisée).
- **Toujours livrer avec** `bash pitup/tools/livrer.sh <projet> <Nom.mp4> --script ... --musique ...` : rendu, contrôle, puis copie dans `scratchpad/livrables/` seulement si la charte est respectée.
- Quand le fondateur fixe une nouvelle règle mesurable, l'ajouter aussi à `charte.json`.


- `SON=<mix.wav> livrer.sh …` (29 nov.) : remet notre mélange sur la vidéo rendue quand le moteur baisse le son (mélange avec clics nets) ; affiche le vrai pic du fichier livré.

## Scènes 3D en HTML (motion propre v2, 27 nov.)

- Python pour les scripts `build_*.py` : `librosa` et `soundfile` ne sont plus dans le Python système. Utiliser `/home/user/voxcpm/.venv/bin/python` (module `voix` de `installer.sh`).
- Profondeur CSS : `perspective` sur la scène, `transform-style: preserve-3d` sur les groupes, cartes placées par `rotateY(…) translateZ(…)`. Reflet : `-webkit-box-reflect: below 18px linear-gradient(transparent 72%, rgba(255,255,255,.22))`.
- Une opacité < 1 (ou un `filter`) sur un groupe `preserve-3d` l'aplatit. Mettre l'opacité et le flou sur les éléments feuilles.
- Un dessin image par image avec le « clock » GSAP (`modifiers`) passe avant les autres tweens du même instant. Calculer l'état directement à partir du temps (`gsap.parseEase(...)` sur une progression bornée), sans dépendre d'un autre tween.

## Bruitages tirés des références (28 nov.)

- Repérer : `/home/user/leonxlnx/earshot/.venv/bin/earshot timeline <video> --detail low`. Il liste les événements, avec leur étiquette et leur hauteur au-dessus de la musique. Garder ceux à +18 dB ou plus, dans un passage sans voix.
- Découper avec ffmpeg (fondu de 5 ms au début, court fondu à la fin), puis vérifier avec `earshot describe <fichier>`. Écarter tout extrait où l'AudioSet entend « Speech ».
- Banque actuelle : `scratchpad/sfx/ref28/` (key, whoosh, stab, riser, sub). Hors dépôt (sons de tiers).
- Lot du 3 déc. : `scratchpad/sfx/ig03/` (pop_a, pop_c, tog_a, clk_a d'après l'intro sans musique de r07 ; les essais tirés des stems demucs de r04 et r03 gardent trop de musique, écartés). Hors dépôt.
- Poser les bruitages : `pitup/tools/fx_mix.py <mix.raw.wav> <out.wav> '[[son, début_s, gain_dB], …]'` (crête de chaque son à −4 dBFS + gain, −14 LUFS, limiteur à −2 dBFS ; affiche la dynamique). Viser +1,9 dB avant le limiteur pour sortir à −14,4 LUFS.
- Ne pas passer par une banque (Epidemic Sound via Higgsfield, etc.) : règle « aucun bruitage de banque » (26 nov.).
- **Chercher un bruitage propre (3 déc.)** : `earshot timeline --detail normal --json` sur toutes les références de motion (au plus 2 en parallèle si VoxCPM tourne : sinon manque de mémoire), puis garder les événements WHOOSH / HIT / RISER avec `t > 1 s`, `bed_db < −45` (son seul sur un quasi-silence) et `ast Speech < 0,08`. Un son coupé sur de la musique ou de la voix reste sale. Le kick de 72 Hz, 860 ms, en fin de plusieurs vidéos `ref27`/`ref28` est un son de plateforme : l'écarter. Banque retenue : `scratchpad/sfx/ig03b/` (whC = whoosh de r4 à 7,45 s ; risB = impact de r5 à 7,2 s). Hors dépôt.

- **Ses sons de référence (3 déc.)** : 4 vidéos envoyées comme « les bruitages d'ici » (hors dépôt : `scratchpad/inbox/sons7/`). La plus utile est s2 (« Hello / I'm Luca Radez », 34 s) : texte écrit au curseur (1 s, 2,6–5 s, 8,4–9,8 s) avec un son de frappe par lettre ; icônes qui arrivent une à une (10–13 s), un petit son par icône toutes les ~0,13 s ; liste qui défile (18–19,4 s) avec des tics aigus. La musique y est basse (≈ −25 dB sous les sons) : des extraits de 0,22 s gardent 20 à 28 dB d'écart. s4 (« we don't just code ») : un swish grave par mot qui arrive. s1 (drench, déjà dans `ref27`) et s3 (moverunion) : les sons sont dans la musique, rien à découper. Extraits : `scratchpad/sfx/s7c/`. Planche numérotée à lui faire choisir : `livrables/Planche-bruitages-a-choisir.mp4`.

- **Banques de sons isolés (3 déc., v8)** : `scratchpad/inbox/sons8/` (hors dépôt). u1 « Sound effects for motion » (@aaura.fx) : Glass Shine 0,3 s, Inertia Ramp 2,0, Camera Flash 4,35, Glitch 5,97, Camera Charge 7,17, Riser 9,1, Low Rise 11,12, Thunder 12,79. u4 « UI » (Part 1) : UI Active 0,02, **UI Pop 1,00** (bulle), Morph 1,47, Scroll 3,58, Toggle 3,96, UI Select 4,58, UI Start 5,32, UI Minimise 6,73, Wondering 8,11, UI Exit 9,64. t3 (jaune) : slice whoosh 0,42, Rapid burst 2,22, Cinematic whoosh 3,99, Digital Click 6,23, Bass Impact 7,68, Bass Stabs 9,54, Cinematic Impact 11,58, swoosh 13,56, **typing 16,81**, Heartbeat 18,64. t2 : Gears, Hit, Camera 8,01, Elevate. t1 « SFX breakdown » : sons superposés, à éviter. Repérage : niveau par tranches de 10 ms, régions au-dessus de −52 dB, puis lecture du nom à l'écran. Coupes : `scratchpad/sfx/s8/` (typing → key0–3 touche par touche, uipop, toggle, uiselect, digiclick, swoosh, glassshine).

## Vraie 3D WebGL dans HyperFrames (3 déc.)

- three.js 0.170 installé dans `/home/user/ext/npm/node_modules/three` (`npm install three@0.170.0`). Le build copie `build/three.module.js` et les dossiers `examples/jsm` utiles dans `assets/three/` et les déclare avec un `importmap`.
- HyperFrames 0.8.181 fait bien le rendu WebGL (GPU logiciel). Dessiner la scène dans un `onUpdate` de la timeline GSAP, à partir de `tl.time()`. N'inscrire `window.__timelines` qu'après le chargement des polices et des images (`await document.fonts.load`).
- `motion_mix.py` : `MM_DEPTH` (baisse de la musique sous la voix, −20 dB par défaut) et `MM_NORIDE=1` (garde les coups de la musique au lieu de les aplatir).
- **Le vrai téléphone dans une scène three.js (4 déc.)** : `pitup/tools/phone3d.py` (`phone_css()`, `phone_html(écran)`) = le `phone()` de `build_launch3.py` en un seul bloc DOM. Dans la scène, `CSS3DObject` + `CSS3DRenderer` (copier `examples/jsm/renderers`) calés sur la caméra, et un corps three.js invisible (`colorWrite:false`) pour l'ombre. Piège : dessiner le calque CSS dans une copie de la scène **×1000** (`renderCSS()` de `motion3d2_scene.js`) ; en mètres, les couches du téléphone ne sont qu'à 0,0002 px les unes des autres et Chrome affiche le dos devant l'écran. Le calque CSS passe toujours devant le WebGL : faire sortir le téléphone sur le côté, jamais à travers le bureau.
- **Images fixes d'un projet HyperFrames (4 déc.)** : `node pitup/tools/preview_tl.cjs <dossier> <préfixe> t1 t2 …` (port 8771). Pièges : ne jamais renvoyer la timeline GSAP depuis `page.evaluate`/`waitForFunction` (Playwright essaie de copier l'objet et bloque) ; appeler `seek(t, false)`, sinon les `onUpdate` (canvas du téléphone) ne tournent pas. GSAP : un `fromTo` sur un élément décalé en CSS par `translateY(%)` doit porter `y:0` des deux côtés, sinon le décalage reste en px.
- **Séparer voix et musique (4 déc.)** : `/home/user/voxcpm/.venv/bin/python -m demucs -n htdemucs --two-stems vocals -o <sortie> <fichier.wav>` (demucs n'est pas dans sonvenv). Donne `no_vocals.wav`, la version instrumentale d'un morceau chanté.


## Atelier de sound design (3 déc.)

- Chaîne complète, audit et architecture : `2-dossiers/atelier-son.md`. Mode d'emploi : compétence `pitup-son`.
- Contrôles ajoutés : `/home/user/sonvenv/bin/python pitup/tools/son_qa.py mesure|compare|masque` ; registre des licences : `python3 pitup/tools/son_registre.py ajoute|liste|verifie`.
- Recherche : `node ~/.claude/skills/free-audio/scripts/audio.mjs search "<mots>" --sfx --cc0` ; Mixkit : `python3 -I /home/user/ext/sound/sxhzju_sfx/skills/sfx-sources/scripts/sfx.py mixkit <mot>`.

## Atelier vidéo (3 déc.)

- Blender 5.2.5 LTS : `/home/user/ext/blender/blender-5.2.5-linux-x64/blender -b -noaudio --python scene.py -- <sortie> <moteur>`. Les arguments du script vont **après** `--` ; un `-f` placé après `--` est ignoré (le rendu ne part pas). Lancer le rendu dans le script (`bpy.ops.render.render(write_still=True)`).
- Cycles sur processeur : 5 s pour une image 540×960 à 32 échantillons. Eevee passe par Mesa (lent, 32 s la première image, messages `EGL_BAD_MATCH` sans effet) et demande `libegl1`.
- Remotion 4.0.548 rend avec le navigateur déjà présent : `--browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`. Licence à vérifier avant tout usage pour PitUp.

