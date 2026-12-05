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

## Retour sur l'essai 1 (4 déc.) : « C'est plutôt beau »
Demandes : le logo entier quand il tourne, ses propres photos d'articles, des vêtements en volume, rien au hasard (les bulles ne voulaient rien dire).

## Essai 2 : livré le 4 déc., en attente de retour
- Fichier : `scratchpad/livrables/PitUp-Film-Produit-3D-essai2.mp4`, 7,6 s, −13,7 LUFS, charte : 0 erreur. Même montage, même titre et même son que l'essai 1.
- Fin du plan B : caméra moins avancée (−3,45 au lieu de −3,0), pour que les articles ne soient pas coupés ; pantalon plus petit et sous le téléphone.
- Plan A : caméra de 50 mm à environ 1,2 de l'écran (au lieu de 85 mm à 0,5) et logo agrandi sur l'écran de démarrage (230 px de haut dans la capture) : le logo reste entier pendant que le téléphone tourne de −32° à −6°.
- Articles : ses photos `g_halfzip`, `g_brogue`, `g_teesg`, `g_penny`, `g_pantalons`. Écartées : les modèles où un grand logo se voit (swoosh des Air Max, Adidas, New Balance) et `g_corteiz`.
- Volume : `pitup/tools/depth_maps.py` (Depth Anything V2 Small, Apache-2.0, environnement voxcpm) donne la profondeur. Ensuite, `pitup/tools/height_maps.py` arrondit le bord (quart de cercle sur 6 % de la taille). Blender bâtit une face avant (relief ×0,05 à ×0,16 de la taille) et une face arrière qui se rejoignent au contour : un objet fermé, éclairé comme un vrai.
- Bulles remplacées par 11 colis kraft fermés par un ruban bleu PitUp. Sens : la livraison (« nous te livrons »), comme les bulles de la canette disaient la boisson.

## Retour sur l'essai 2 (4 déc.) : « c'est bien, mais la vidéo est trop courte »
Il demande d'autres histoires, et le bloc de fin (logo et stores) doit glisser du haut vers le centre.

## Version longue v1 (19,6 s) : livrée le 4 déc., en attente de retour
Chaque plan a un sens :

| Temps | Plan | Ce que ça dit | Texte |
|---|---|---|---|
| 0-2 s | A, macro sur le logo | la marque d'abord | — |
| 2-4,6 s | B, le téléphone, l'envol des articles et des colis | tout est dans l'appli | — |
| 4,6-6,2 s | C, le décor seul | la promesse | « Les boutiques d'ici, dans ta poche. » |
| 6,2-9,2 s | D, gros plan tournant sur les derbies, mocassins flous derrière | le choix | « Tu choisis ton style. » |
| 9,2-12,2 s | E, les t-shirts et le pull entrent dans un carton PitUp ouvert, rabats, ruban | la commande préparée | « On prépare ta commande. » |
| 12,2-14,7 s | F, le colis fermé traverse le jardin et se pose devant nous | la livraison | « Livrée chez toi. » |
| 14,7-16,1 s | fin du plan B | tout réuni | — |
| 16,1-19,6 s | G, le décor, des colis au loin | les livraisons continuent | logo, signature et stores en haut, puis le bloc glisse au centre |

- Colis : `make_box()` dans `b3d_produit.py`. Les rabats sont articulés sur les arêtes du haut : les petits se ferment d'abord, puis les grands. Le ruban bleu se déroule, et l'étiquette PitUp est sur la face avant.
- Piège : un objet gardé d'un plan à l'autre garde ses images clés (l'envol rétrécissait les derbies). `solo()` efface les clés avant d'en poser d'autres. `DBG=1` affiche la caméra et les articles sans lancer le rendu.
- Son : 2 whoosh (l'envol à 2,45 s, le colis qui arrive vers 13,3 s), −13,8 LUFS.
- Livré : `PitUp-Film-Produit-3D-v1.mp4`, 1080×1920, 30 i/s, −13,7 LUFS, crête −3,4 dB, 0 erreur de charte. Contrôlé sur planche : les trois légendes sont lisibles, le bloc de fin part du haut et finit centré.
- À surveiller s'il réagit : dans le plan E, le t-shirt qui tombe passe un instant près du mot « On ».

## Retour sur la version longue v1 (4 déc.) : « c'est bien fait », plus une tablette, un PC et une figurine
Plan H (4,5 s, 14,7-19,2 s), remplace la fin du plan B ; film v2 = 22,7 s.
- Sens : le téléphone, la tablette et le PC montrent la même appli (l'appli sur tous les écrans). La figurine, c'est le client d'ici, bien habillé : il arrive, se pose à côté du téléphone et nous regarde.
- Écrans : `pitup/tools/b3d_screens_multi.py` compose les écrans à partir des vraies captures. La tablette (portrait) montre la page produit du maillot Congo. Le PC montre côte à côte le Marché, MekorStore et le produit. La bannière de MekorStore est floutée parce qu'elle montre des sponsors de clubs.
- Figurine : `pitup/tools/b3d_figurine.py`. C'est un jouet en vinyle aux pièces rigides sur pivots. Il porte une coupe afro (sphère déplacée), un polo crème (#EEE2C8, un peu plus chaud que l'image #F6EFDF pour que le crème survive au rendu), un baggy jean noir avec des plis sur les baskets blanches, et il a les yeux, les sourcils et un sourire. Il mesure 1,04 unité, contre 1,47 pour le téléphone.
- Animation : 2 cycles de marche procéduraux (la distance suit l'amplitude, les pieds ne glissent pas), puis il se tourne, la tête d'abord. Pose : sa main gauche se pose sur le bord du téléphone et la droite va dans la poche ; la tête penche, puis un petit hochement.
- Sol : un plan « shadow catcher » donne les ombres de contact sur le jardin flou.
- `CLOSE=1 SHOT=H` rend un gros plan de contrôle sur la figurine.
- Piège : « tout carré » veut dire « soigné » en argot, pas « en forme de cube ».
- v2 livrée le 5 déc. : `PitUp-Film-Produit-3D-v2.mp4`, 22,7 s, −14,1 LUFS, crête −3,4 dB, 0 erreur de charte. Montage `seq4` : anim2 1-138, animc2, D, E, F, H 1-135, G. Le bloc de fin a été décalé de +3,07 s (19,32 à 20,32 s). Contrôlé sur planche : la marche, l'arrêt, la main sur le téléphone, le regard caméra, puis la fin centrée. En attente de retour.

## Retour sur la v2 (5 déc.) : « Retire la figurine »
v3 : plan H sans figurine (`FIG=0`), 3 s (90 images). La caméra avance vers le téléphone, avec la tablette et le PC derrière. Le film fait 21,2 s, et le bloc de fin est à 17,82 / 18,82 s. Le code de la figurine reste dans `b3d_figurine.py`, mais il n'est pas utilisé.
- v3 livrée le 5 déc. : `PitUp-Film-Produit-3D-v3.mp4`, 21,2 s, −13,9 LUFS, crête −3,4 dB, 0 erreur de charte. Montage `seq5` avec `shH0` (90 images). En attente de retour.

## Retour sur la v3 (5 déc.) : « les écrans sont flous, l'image est comme saturée »
- Causes : écrans éclairés comme une surface par les lampes (délavés sous AgX), vitre trop forte (voile), mise au point à f/2,6 qui floutait la tablette et le PC, rendu à 50 %.
- Correction : `SCR=1.0` (écran = lumière pure, `screen_mat()`), reflet de vitre ×0,25 (`SCRREF`), `HFSTOP=5.6`, rendu à 75 %, 24 échantillons (environ 40 s par image, 1 h pour les 90 images du plan H). Plan H refait dans `shH1`, montage `seq6`.
- v3.1 livrée le 5 déc. : `PitUp-Film-Produit-3D-v3.1.mp4`, 21,2 s, −13,9 LUFS, crête −3,4 dB, 0 erreur de charte. Comparaison v3 et v3.1 à 16,9 s : le texte du téléphone se lit, ainsi que celui de la tablette et du PC. En attente de retour.
