# Motion « le problème d'abord » (4 déc.)

Demande : après les carrousels, « On rentre dans les motions ». Choix parmi le menu (`pistes-video.md`) : piste E, « Le problème d'abord ».

## Texte (voix de la sœur, VoxCPM, même référence et même style que la v9)
1. « Tu cherches le maillot des Léopards. »
2. « Tu fais un marché, puis un autre, puis un autre… »
3. « Toute la matinée. Et tu rentres sans rien. »
4. « Pourtant, il était là, chez MekorStore, à Lubumbashi. »
5. « Aujourd'hui, les boutiques d'ici sont sur une appli. »
6. « Tu trouves ton maillot, tu commandes, et nous te livrons. »
7. Fin de la v7 Motion Pro, validée (`audio/s9/fin.wav`).
Pourquoi le maillot : c'est un vrai article de MekorStore et on a la vraie page de l'appli (boutique, puis maillot, bouton « Acheter maintenant »). Le problème et la solution montrent le même objet.
Pas de carte : la carte de ville a été refusée sur la Motion SaaS (« C'est quoi cette carte »). Le problème est dit par la typographie seule.

## Fabrication
- `pitup/tools/build_probleme.py` + `probleme_scene.js`, projet `scratchpad/hf/videos/pitup-probleme`.
- Style Motion Pro validé. Nouveau : dans le problème, les lignes sont en 144 px et chaque « puis un autre » fait passer les lignes d'avant au gris.
- Son : instrumental LINKEDIN, reprise calée sur « Pourtant » ; niveau de musique de la v7 (`MM_DEPTH=-12`, `MM_RIDEMAX=10`, `MM_LAST_DB=-4`, `OUTRO_DB=9.5`) ; 2 bruitages (appui, « Commande envoyée »).
- Voix : `scratchpad/audio/s13/` (3 prises par phrase).

## v1 livrée le 4 déc. : « C'est plutôt bof ta vidéo. »
Suite : `motion-produit3d.md` (essai en vraie 3D d'après la référence « ÉCLAT » qu'il a envoyée).
- Fichier : `scratchpad/livrables/PitUp-Motion-Probleme-v1.mp4`, 23,9 s, 1080 × 1920, −14,1 LUFS, crête −1,9 dBTP après encodage AAC, charte : 0 erreur.
- Prises retenues : l0_1, l1_2, l2_1, l3_0, l4_1, l5_2 (hauteur médiane 186 à 210 Hz, comme la v7). Écartées : l0_2 (intonation de question), l2_0 (« de la matinée »), l3_1 (« Pourtant » manquant), l4_2 (« des dixies »).
- Piège : Whisper coupe « Aujourd 'hui » et « d 'ici » en deux mots. La ligne 4 compte 10 mots, pas 8 : les indices de la légende E en tiennent compte.
- Piège : `assemble_s13.py` lit les clés de `words.json` en chemins relatifs (lancer depuis le scratchpad, `audio/s13/...`).
- Mise en page : les trois légendes du problème (A, B, C) descendent vers le milieu de l'écran (haut à 560-620 px), sinon les deux tiers bas restaient vides.
- Son : dynamique 9,8 dB avec `MM_DEPTH=-12`, donc rendu avec `MM_DEPTH=-13` (10,1 dB). Correction de crête : `volume=2.6dB` puis le limiteur.
- Rendu : `MM_DEPTH=-13 python3 pitup/tools/build_probleme.py audio/s13/voice.json`, puis `livrer.sh ... --musique linkedin:16.97`.
