# Motion « collage » : l'objet, puis l'appli qui le vend (5 déc.)

Origine : deux liens Instagram envoyés le 5 déc. (MhdLabss et shiro_sns01, analyse dans `references-motion.md`). Il a demandé : « Fais un essai par rapport aux vidéos, et vois ce qu'on peut récupérer dans les dépôts GitHub. »

## Idée (interprétation de la référence MhdLabss)
- Un vrai article de boutique, en relief 3D, posé dans une affiche imprimée (papier crème, bande de texte, trame, scotch). Ensuite, on voit la vraie appli, avec un curseur qui ouvre la boutique et touche « Ajouter au panier ». Enfin, une carte « Vue » passe de « Vitrine » à « Colis » : la photo devient un dessin au trait et entre dans un carton dessiné.
- Sens de chaque partie : l'affiche montre que l'article d'une boutique d'ici mérite une belle mise en page ; l'appli montre où le trouver ; le colis dit la livraison (« Livrée chez toi. ») ; la fin montre la marque.

## Articles (vrais, catalogue pi-tup.com)
- Les vestes en cuir de **GG Business** (Lubumbashi), retrouvées le 5 déc. par la recherche « veste en cuir » (`work/s7/cut/vcuir.png`). Seule boutique nommée, parce qu'elle est vérifiée.
- Les baskets en cuir brun (`cuirbrun.png`, p108) et le jean noir (`jean.png`, « Jeans homme »).
- Captures de l'appli : script `scratchpad/mhd/find2.cjs` (Playwright, téléphone 390 × 844 × 3). Les prix sont masqués dans la page avant la capture (règle : pas de prix). « Ajouter au panier » demande la connexion : le film s'arrête donc sur le clic.

## Fabrication
- Reliefs : `depth_maps.py` + `height_maps.py`, puis `pitup/tools/b3d_relief_turn.py` (relief fermé qui pivote, fond transparent, 16 images de 800 px, environ 11 s par image). Le rendu « Standard » garde les couleurs de la photo (AgX les délavait).
- Page HyperFrames : `scratchpad/hf/videos/pitup-mhd/`. Mouvements « à 12 images par seconde » (`steps()`), petit tremblement de ± 2 px, bord blanc « coupé aux ciseaux » (drop-shadow blancs), trame en `radial-gradient`. Polices de la charte seulement (Poppins 800 pour les bandes ; Anton, plus proche de la référence, n'est pas dans la charte).
- Son : le couplet du remix « Olise » à partir de 39,8 s (le passage qu'il avait choisi le 7 nov.), coupes sur les temps (1,45 / 2,68 / 3,91 / 4,52 / 5,77 / 7,84 / 11,13 s). Bruitages Mixkit : 2 clics (5,14 et 6,58 s) et un « toc » au passage vers le colis (8,67 s), placés de 3 à 8 dB au-dessus de la musique. Le remix a déjà servi dans « Paie à la livraison » (7 nov.) : à lui signaler.

## Dépôts GitHub récupérés (`/home/user/ext/video3`)
- `mg-styles-15` (MIT) : la méthode de travail (idée → images clés → mouvement → son → contrôles → autocritique) et la grille de notation `rubric.md`, utilisées pour cet essai. Le prompt `06-collage.md` a donné les règles du style collage.
- `lemo-opuscar` : code MIT ; guides de style CC BY-NC, avec une permission ajoutée de les suivre pour ses propres films, même commerciaux. Styles utiles : vintage-collage, silkscreen-poster, risograph, living-screencast, glass-product. Le personnage Clawd est exclu.
- `ClaudeAnimationBase` (MIT) : p5.js + p5.brush, rendu peint à la main. Pour plus tard.
- `PDoomVideo` : pas de licence. Lecture seulement, rien réutilisé.
- Recueils de prompts (`awesome-opus5-5-videos` MIT, `awesome-claude-5-5-videos` CC-BY-4.0, `opus-video-prompts` sans licence) : idées seulement.

## Retour sur l'essai 1 (5 déc.) : « Tu peux mieux faire »
Pas d'articles en 3D, appli recadrée sur l'utile, plus de mouvement, musique variée, dépôts intégrés à la méthode (détail dans `apprentissages.md`).

## Essai 2 (5 déc., 16,5 s), livré, en attente de retour
- Projet : `scratchpad/hf/videos/pitup-mhd2/` ; rendu `PitUp-Collage-essai2.mp4` (−14,4 LUFS, crête −3,2 dB, 0 erreur charte).
- Découpage : la veste en cuir de GG Business (« LE CUIR. », la caméra recule sur chaque temps), les baskets brunes (« LE BRUN. », sur le bleu), le jean (« LE NOIR. », sur le marine), les trois ensemble puis plongée ; la barre de recherche seule (clic, « veste en cuir » tapé lettre par lettre) ; la carte de l'article qui se redresse en perspective, gros plan photo, clic sur « Panier » ; la carte de la boutique, la ligne « Les livraisons sont assurées par PitUp » ; « Livrée chez toi. » ; fin (logo, signature, magasins, glissement au centre).
- Vraies photos détourées (ombre douce, reflet de lumière masqué sur l'article). Captures réelles de pi-tup.com, prix masqués (`scratchpad/mhd/crops.cjs`, téléphone × 4).
- Musique : Doechii « Anxiety » (version solo), intro instrumentale à partir de 1,40 s (~129 BPM) ; le couplet a des paroles explicites. Même chanteuse que « Anxiety » de Sleepy Hallow (motion drench) : enregistrements différents, mais à lui signaler.
- Bruitages Mixkit : clic 4,75 s, souffle sur le passage à la carte (pointe à 6,15 s), clic 8,47 s.
- Limite : les photos des boutiques font environ 500 px ; demander les originaux pour aller plus loin en gros plan.

## Retour sur l'essai 2 (5 déc.) : « les sons, les animations ne sont pas ouf »
Pas de grisé sur l'appli, un seul article net par photo (les t-shirts conviennent), 20 à 25 s, notation de l'attention dans la méthode (détail dans `apprentissages.md`).

## Essai 3 (5 déc., 21,3 s)
- Projet : `scratchpad/hf/videos/pitup-mhd3/` (version avant relecture : `index_v1.html`) ; mix : `scratchpad/mhd3/mix3.sh`.
- Articles : ses photos `g_teesg`, `g_halfzip`, `g_penny` (haute définition, sans logo) et le vrai t-shirt « sans griffe 100 % coton » de **LA GRÂCE DIVINE** (Lubumbashi), trouvé par la recherche « t-shirt » sur pi-tup.com (`scratchpad/mhd3/crops.cjs`, prix masqués ; la note « 0.0 » de la boutique retirée de la capture).
- Déroulé : gros plan plein cadre sur les t-shirts qui recule, la tenue qui se construit sur les temps (« TA TENUE. », « dans les boutiques de Lubumbashi. ») ; COTON. / MAILLE. / CUIR. avec poussée de caméra dans la matière ; la tenue qui file dans la barre de recherche, « t-shirt » tapé ; la carte du résultat, le t-shirt qui sort de sa photo (× 1,15, ombre de contact) ; appui sur « Panier » (marqueur de doigt, sans grisé) ; la boutique, « Les livraisons sont assurées par PitUp » ; « Livrée / chez toi. » ; fin.
- Musique : « Visa » (Sam Recks), instrumental séparé par demucs, à partir de 58,84 s (le film de lancement v3 utilisait le début, 6,54 s). Temps mesurés par librosa et écrits dans la page (`B[]`).
- Bruitages (3 sortes) : appui (Mixkit 1109) à 9,03 et 14,21 s ; frappe réelle (Mixkit 1387, filtrée au-dessus de 2 kHz) de 9,15 à 9,8 s ; souffle (Mixkit 1490) sur la sortie du t-shirt. La musique baisse avant la plongée (2,65 s) et avant la sortie (11,25 s).
- Piège : une coupe sèche au milieu d'un morceau fait une crête de +1,6 dB après l'AAC (première image) ; un fondu d'entrée de 20 ms la supprime.
- Relecture indépendante 1 (grille `mg-styles` + accroche en 8 points) : 5,5/10 ; accroche, répétition des matières, écran de recherche vide, flèche de souris, t-shirt flou, frappe masquée. Corrigé avant envoi.

### Essai 3 : notation indépendante, passes 2 et 3 (5 déc.)

- Passe 2 (v2) : ~6/10. Passe 3 (v3) : ~6,5/10. Concept 6, mouvement 7, typo 7, finition 5, son 7, technique 7, rétention 6.
- Corrigé en v3 : ouverture sans flou (échelle 1,7), vêtements qui claquent sur les temps avec un petit coup de caméra, barre de recherche entière (plus de zoom 1,25), les trois articles attendent au-dessus de la barre puis y entrent pendant la frappe, logo caché pendant les poussées de caméra, « Livrée chez toi. » écrit au-dessus de la boutique (plus de rangée morte), clic Panier +4 dB.
- Piège : le fond sous le t-shirt soulevé fait avec la photo floutée garde un fantôme du t-shirt. Bon remède : une pièce de béton propre prise dans un coin de la photo, répétée en miroir, puis floutée 24 px et assombrie de 15 %.
- Piège : relever le clic de 4 dB a fait passer la crête à +0,3 dBTP après AAC. Remède : limiteur à −5,5 dB (−14,4 LUFS, −2,9 dBTP).
- Reste sous 7 : pas de moment « waouh » avant 3 s (le relecteur propose une tenue qui s'assemble à la verticale puis une plongée raccord dans le t-shirt blanc), finition limitée par les photos de boutique en basse définition, badges des magasins en anglais.

### Essai 3 : objectif 8/10 atteint (5 déc.)

Le fondateur a demandé : « Je veux qu'on monte à huit ». Six passes de plus avec le même relecteur indépendant (grille mg-styles) :
v4 7, v5 7,5, v6 7,8, v7 7,9, v8 7,9, **v9 8,0** (les 7 notes à 8). Film final : 20,0 s, −13,9 LUFS, −2,3 dBTP.

Ce qui a fait monter la note (à réutiliser) :
- Accroche : la tenue s'assemble à la verticale sur les temps (pièces qui claquent, petit coup de caméra), avec une ouverture en cercle qui change la couleur du fond et du titre à chaque pièce.
- Boucle fermée : la même tenue se reconstruit à la fin sous « Livrée chez toi. ». Le titre ne s'écrit qu'une fois.
- Trois matières, trois mouvements différents (rideau sur le mot, poussée dans la texture, entrée par le côté).
- Raccord recherche → carte : une petite copie de la vraie carte monte sous la barre, la caméra zoome dedans et coupe sur la carte en grand.
- Son : un vrai silence (−45 dB) avant la plongée ; un whoosh culmine 0,68 s après son début (Mixkit 1490) : le caler sur la crête, sinon il remplit le silence.
- Jamais d'attente : chaque plan fixe reçoit une poussée lente (power1.inOut) ; le titre reste sur une couche fixe, seule la tenue pousse, et rien ne sort du cadre (vérifié par mesure des pixels sombres, y 185 à 1796).
Reste : badges des magasins en anglais.

## Révision 10 de l'essai 3 (5 déc.) : tenue complète, sons discrets

Retour sur la révision 9 (jury 8/10) : « il faut proposer une tenue complète » et « les effets sonores bruyants n'ont pas leur place ».

- Tenue : le demi-zip est remplacé par un pantalon beige (`assets/pants.png`, détouré de ses photos, scratchpad seulement). Mise à plat : t-shirts en haut à gauche, pantalon à droite sous l'ourlet, mocassins en bas. Même tenue dans l'accroche, les vignettes de recherche et la fin. La scène « MAILLE. » devient « COUPE. » (pantalon à taille native, poussée de caméra 1,18 au lieu de 1,9 pour ne pas flouter).
- Son (`mix5.py`) : plus aucun whoosh. Pop Mixkit 2357 (déjà accepté dans Motion Pro v7) quand chaque vêtement se pose, clic doux Mixkit 1113 sur les deux taps (8,34 s et 12,38 s), clavier Mixkit 1387 naturel (sans filtre) pendant la frappe 8,45 à 9,0 s. Chaque effet est environ 5 à 6 dB sous la musique, qui baisse de moitié sous l'effet.
- Correction de calage : l'ancien mix mettait le clic à 7,8 s, alors que le tap visible est à 8,34 s.
- Leçon : le jury ne juge pas le goût du son. Ses demandes « plus de whoosh, plus fort » ont produit le rejet.

## Révision 11 de l'essai 3 (5 déc., 21,6 s)

Retour sur la révision 10 : « on se rapproche de l'image que j'ai en tête ».

- Pantalon re-détouré (`/tmp/.../scratchpad/cutp/cut.py`, OpenCV) : GrabCut amorcé par la couleur beige, contour lissé et tracé anti-crénelé à 4×, rentré d'1 px pour ne pas garder le mur. La ceinture est complète (l'ancien découpage la coupait), le bord du haut est droit à y = 329, les pinces du cintre sont retirées (rectangle de ceinture reconstruit et couleur repeinte). Le bouton et les passants restent intacts.
- Ligne « livraisons assurées par… » sous la boutique supprimée : le titre « Livrée chez toi. » suffit.
- Nouvelle fin : à B26 (16,23 s), le vrai téléphone (`phone3d.py`) monte, écran bleu PitUp (icône et nom en blanc). Les mocassins, le pantalon, les t-shirts, le titre, puis la barre de recherche, la carte et la boutique sont aspirés dans l'écran (décalés de 0,04 à 0,06 s, 0,4 à 0,5 s chacun). À B27, l'icône bat une fois. Ensuite l'écran PitUp reste seul jusqu'à B29 (18,25 s), le téléphone sort par le bas, et la carte de fin avec les badges dure jusqu'à 21,6 s.
- Sons (`mix6.py`) : 5 au lieu de 8, en alternant les types : pop (1,83 s, quand le pantalon se pose), frappe (8,45 s), clic (12,38 s, Panier), pop (14,21 s), pop (16,83 s, tout est entré). Les autres gestes restent muets.

## Voix off de l'essai 3 (5 déc.), sur la révision 11 validée

Demande : « prépare un vrai speech, un vrai truc ». Le montage n'est pas modifié.

Texte, calé sur les plans (temps de début dans le film) :
- 0,2 s (accroche « TA TENUE. ») : « Ta tenue t'attend dans les boutiques de Lubumbashi. »
- 3,25 s (COTON, COUPE, CUIR) : « Le coton qui tient, la coupe qui tombe bien, » (pause de 0,45 s) « le cuir qui dure. »
- 7,82 s (barre de recherche, frappe) : « Tu tapes ce que tu cherches. »
- 9,8 s (fiche, le t-shirt sort de la photo) : « Et tu vois la vraie pièce, chez une boutique d'ici. »
- 12,68 s (après l'appui sur Panier, « Livrée chez toi. ») : « Tu commandes, elle est livrée chez toi, et tu paies à la livraison. »
- 16,22 s (tout rentre dans le téléphone) : « Toute la ville, dans une seule appli. »
- 18,4 s (carte de fin) : « PitUp, le commerce, simplement. »

Fabrication :
- Voix de la sœur, recette validée : VoxCPM2, consigne « voix naturelle, directe et dynamique… avec le sourire ». 26 prises au total.
- Texte envoyé à VoxCPM : « Louboumbachi » et « Pit-ap ». La signature est générée à la suite de « Toute la ville… », puis coupée au silence avant [p].
- Prises gardées : `r1_3`, `p_5`, `r3_1`, `p_9`, `p_13`, `p_17` (scratchpad `vo11/`). Hauteur de 186 à 214 Hz, texte exact à la transcription. Phonèmes contrôlés : [lubunbaʃi], [pitap].
- Prises écartées : « Tu tapes… » à 246 et 295 Hz (trop aiguës) ; « coeur » au lieu de « cuir » ; « gouttique » ; « salle à plis ».
- Mix (`mhd3/mix7.py`) : chaque phrase au même niveau. La musique baisse d'un seul tenant de 0,25 à 20,7 s (−20 dB) et sa bande 700 Hz–2,2 kHz est creusée de 7 dB pendant la voix. Voix à environ 12 dB au-dessus de la musique. Les 5 sons validés restent en place. Résultat : −14,4 LUFS, crête −1,4 dBTP.
- Piège : sans creuser la bande de la voix, la transcription du mix entendait « et les livres y » au lieu de « elle est livrée ».

## Voix off v2 (5 déc.) : le texte du fondateur

Deux textes refusés : le premier décrivait l'interface (« Tu tapes… », « tu vois la vraie pièce »), le second était trop « slogan » (« Plus besoin de faire tout le marché… »). Texte dicté par le fondateur, repris tel quel :
« Tu n'as plus besoin de faire toutes les boutiques pour t'habiller. Tous tes articles sont ici. Tu cherches, tu trouves, tu commandes. On te livre chez toi, et tu paies à la livraison. C'est tout. PitUp, le commerce, simplement. »

- Prises (scratchpad `vo13/`) : `p_1` (197 Hz, intonation vivante), `p_7` « tous tes » contrôlé [tutez], `c_0` (202 Hz). Pour `c_0`, « Tu cherches… » et « On te livre… » sont générés d'un seul tenant, puis coupés à 1,73 s : seules, les 4 prises de « On te livre » perdaient le « On ». « C'est tout » : `t_1`. Signature : `vo11/p_17` après 1,86 s.
- Placement : 0,15 / 4,3 / 8,25 (« cherches » à l'appui sur la barre) / 13,35 (« livre » avec « Livrée chez toi. ») / 17,05 / 18,4 s.
- Piège : « C'est tout » posé sur le pop de 16,83 s était entendu « C'est toi ». Déplacé à 17,05 s, après le pop.
- Son : `mhd3/mix8.py`, +11 dB, limiteur à −6,5 dB → −14,9 LUFS, crête AAC −2,7 dB.

## Voix off v3 (5 déc.) : la cible nommée d'entrée

Retour : il manquait une entrée qui délimite qui est concerné, les habitants de Lubumbashi. Nouvelle première phrase : « Toi qui vis à Lubumbashi, tu n'as plus besoin de faire toutes les boutiques pour t'habiller. » (texte VoxCPM : « Louboumbachi »).
- 5 prises (`vo13/h_*`). Gardée : `h_1`, 211 Hz, 4,6 s, phonèmes [twa ki vi a lubumbaʃi]. Écartées : `h_0` « vais », `h_3` sans « Toi », `h_4` « viens le bomba », `h_2` [lubumbatʃi].
- Placement : 0,1 s ; « Tous tes articles sont ici » décalé à 5,15 s. Le reste ne change pas (`mhd3/mix9.py`) : −14,2 LUFS, crête AAC −2,7 dB.
- Livrée le 5 déc. : `livrables/PitUp-Collage-essai3-voix.mp4`, 21,6 s, charte conforme (0 erreur ; attention : musique Visa déjà utilisée). Transcription du fichier final conforme au texte, mot pour mot. En attente de son retour.
