# Motion « film produit 3D » (4 déc.), d'après la pub « ÉCLAT »

Origine : la motion « Le problème d'abord » v1 a été jugée « plutôt bof ». Il a envoyé une pub 3D de 20 s faite avec Blender et Claude Code (canette « ÉCLAT », fruits qui jaillissent, mer floue, pas de voix).

## Analyse de la référence (mesurée sur le fichier)
- 20,1 s, 576 × 1024 ; image utile en bande horizontale (bandes noires de TikTok). Musique seule, aucune voix (transcription vide).
- Déroulé : écran de Blender filmé (0-2 s), gros plan macro sur le liquide et les bulles (2-6 s), la canette qui tourne, titre « L'ÉNERGIE QUI ÉCLATE. » seul sur le décor flou (7-9 s), les fruits et les lettres qui jaillissent, la canette au centre parmi les fruits en apesanteur (11-17 s), puis la fin « RÉVEILLE TON ÉCLAT. » au-dessus du produit.
- Ce qui fait le niveau : un objet photoréaliste, une profondeur de champ forte, un décor réel flou et lumineux, des objets qui volent tout autour de lui, et un titre sur un plan à part.

## Transposition PitUp (interprétation)
- L'objet héros est le vrai téléphone en 3D (règle : toujours un vrai téléphone 3D), avec l'écran de démarrage PitUp puis le Marché.
- Les « fruits » sont les vrais articles des boutiques (maillot de MekorStore, chaussure, parfum, lunettes), détourés, sous forme de cartes fines qui tournent un peu.
- Les « bulles » sont de petites perles bleues et blanches, aux couleurs de la marque.
- Le décor est la photo HDRI `kloofendal_43d_clear` (Poly Haven, CC0, Afrique du Sud, ciel clair), floue pour la caméra. `gum_trees` était trop sombre et `bloem_olive_house` donnait un fond noir.

## Fabrication
- `pitup/tools/b3d_produit.py`, rendu Blender 5.2.5 Cycles sur processeur. Arguments : textures, HDRI, sortie, images, pourcentage de résolution, échantillons. `SHOT=C` donne le plan titre.
- Réglages retenus : rendu AgX « Punchy » (le rendu Standard brûle l'écran en blanc), émission de l'écran 1.0, focale 50 mm, f/2.8. Un essai à 40 % prend environ 9 s par image ; à 50 % avec 32 échantillons, environ 17 s.
- Piège : dans Blender 5, `action.fcurves` n'existe plus. Il faut passer par `anim_utils.action_get_channelbag_for_slot`.
- Piège : `primitive_round_cube_add` n'existe pas sans l'extension « Extra Objects ».
- Montage dans HyperFrames (`scratchpad/hf/videos/pitup-produit3d`) : la vidéo 3D en fond, le titre « Les boutiques d'ici, dans ta poche. » sur le plan C, la fin (logo, « le commerce, simplement. ») sous un voile clair en haut.
- Son : instrumental LINKEDIN, la reprise tombe sur l'envol des articles (2,45 s) ; un seul whoosh.

## Essai 1 (accroche de 7,6 s) : livré le 4 déc., en attente de retour
- Fichier : `scratchpad/livrables/PitUp-Film-Produit-3D-essai1.mp4`, 1080 × 1920 (rendu 3D en 540 × 960, agrandi), −13,7 LUFS, crête −3,5 dBTP, charte : 0 erreur.
- Déroulé : 0-2 s, macro sur le logo PitUp de l'écran de démarrage ; 2-4,6 s, le téléphone en entier, puis les articles et les perles qui jaillissent à 2,45 s sur la reprise de la musique ; 4,6-6,2 s, le plan titre « Les boutiques d'ici, dans ta poche. » ; 6,2-7,6 s, retour sur le téléphone, avec le logo, « le commerce, simplement. » et les stores.
- Piège : dans HyperFrames, les mots montent avec `{ yPercent: 140, y: 0 }`. Sans `y: 0`, GSAP garde le décalage du CSS et le titre reste invisible.
- Piège : l'outil `preview_tl.cjs` ne fait pas avancer une `<video>` de fond : vérifier sur le rendu.
- Charte : « Disponible sur » au-dessus des badges, couleurs seulement de la palette (gris de texte `#3b4a63`).
- Si la direction plaît : la version complète (environ 20 s) demande environ 1 h 30 de rendu de plus. Le rendu à 60 % ou plus serait plus net.
