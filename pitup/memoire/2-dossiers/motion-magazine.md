# Motion « le magazine PitUp » (27 nov. 2026)

Demande : « un autre motion design encore plus beau » (après le motion « drench » v7, validé : « tout le reste est parfait »).

## Concept

Tiré de sa référence « I make things move » (une vraie feuille en 3D sous une lumière de fenêtre) : un magazine posé sur une table sombre, des raies de lumière de fenêtre qui glissent, la caméra qui flotte, les pages qui tournent en 3D sur leur reliure, tous les deux temps.

## Recette v1

- `pitup/tools/build_mag.py` → projet `hf/videos/pitup-mag`, 18,5 s. Livré par `livrer.sh` (charte : 0 erreur ; −13,9 LUFS).
- Musique : Jorja Smith « Blue Lights » (COLORS), à partir de 39,87 s (92 BPM, un temps toutes les 0,65 s). Nouveau morceau (règle : changer de musique d'une vidéo à l'autre). Vrai déclic photo sur une page tournée sur deux.
- Pages : couverture (titre PitUp, « ÉDITION LUBUMBASHI », « RDC · 2026 », Alilac Center et avenue en couleurs vives, « Les boutiques de Lubumbashi, / dans ton téléphone. ») → AIR MAX 95 (détourée, ombre sur le papier) → SAMBA (photo) → LA PETITE ROBE NOIRE (détourée) → MONTRES (photo Rolex) → BASIQUES (t-shirts unis détourés) → dernière page « Tu commandes. / On te livre. / Tu paies à la livraison. » (une ligne par temps) + PitUp bleu → fin bleue avec badges.
- Technique : `perspective` CSS + pages `rotateY(-178°)` autour de la reliure, `backface-visibility: hidden`, ombre de pli pendant la rotation ; raies de lumière = deux `repeating-linear-gradient` flous (crème en `soft-light`, nuit en sombre) qui glissent en sens contraire ; caméra = `rotateX` 26 → 14°, `rotateZ` −8 → −3°, échelle 1,06 → 1,18 sur tout le film. Pas de numéro de page (règle).
- Images : celles du motion « drench » (ses 8 photos + appli, plans de Lubumbashi étalonnés `vivid()`).

## v2 (27 nov.) : volume et fiches article PitUp

- Retour sur la v1 : « Faut donner du volume au journal. Ressembler chaque page à une page ou fenêtre d'article PitUp. » + 11 photos d'articles (`scratchpad/appimg/ref2/`, hors dépôt).
- Fiche article reproduite d'après une vraie page produit de pi-tup.com (`/marketplace/product/…`, capture Playwright) : barre blanche (icône PitUp, profil), « ← Produit », photo dans une carte arrondie, carte blanche avec pastille « Vêtements & Mode », nom de l'article, « Les livraisons sont assurées par PitUp », « Paiement à la livraison », « Achat sécurisé », boutons « Ajouter au panier » / « Acheter maintenant ». **Sans prix** (règle) et **sans nom de boutique** (inconnu : ne pas inventer). Couleurs de l'appli ramenées à la charte (bleu #1f88c9, pas de vert).
- Articles : New Balance 9060, pull torsadé Ralph Lauren, mocassins en daim, polos en maille zippés, cardigans en maille, Timberland 6 pouces. Restent en réserve : mocassins en cuir, New Balance 1906R, pulls Ralph Lauren à losanges, polos col ouvert.
- Volume : couverture rigide bleue (#1672ab, ombre #0d2846) sous un bloc de 24 feuilles grises décalées (1,1 × 1,5 px et −2 px en profondeur chacune) : la tranche se voit grâce à l'inclinaison ; ombre de reliure à gauche de chaque page.
- 19,9 s, −14,0 LUFS, charte : 0 erreur.

## Version « motion propre » v1 (27 nov.)

- Demande : « au lieu de faire sortir ça en journal, tu peux le faire sortir en motion, animation de texte durant des apparitions… un truc très propre ».
- `pitup/tools/build_clean.py` → projet `hf/videos/pitup-clean`, 19,2 s, même musique (« Blue Lights » dès 39,87 s, même contenu). Livré par `livrer.sh` (charte : 0 erreur ; −13,9 LUFS).
- Déroulé : fond clair DA ; icône + logo PitUp au centre, puis le logo remonte, petit, en haut ; « Les boutiques / de Lubumbashi, » avec l'Alilac Center et l'avenue en cartes arrondies qui glissent des côtés ; « dans ton téléphone. » ; carrousel des six fiches article PitUp (entrée par la droite avec rotation 3D de 28°, sortie à gauche ; dans la fiche, photo qui se pose, nom révélé par masque, lignes puis boutons en cascade) ; promesse « Tu / commandes. » / « On te livre. » / « Tu paies » / « à la livraison. » (surligné) avec trois icônes au trait (panier, camion, billet) qui arrivent une par temps ; fin bleue.
- Mots longs passés sur deux lignes pour rester en 144 px (« de / Lubumbashi, », « Tu / commandes. »).
- Retour : « Certes mais c'est très plat » (+ 9 vidéos de référence, `scratchpad/inbox/ref28/`, hors dépôt).

## Motion propre v2 « profondeur » (27 nov.)

- Ce que les 9 références ont en commun (et que la v1 n'avait pas) : un faisceau de lumière et des halos, des cartes d'interface qui flottent en 3D, une caméra qui avance, des mises au point (flou → net), des reflets sur un sol brillant, un fond sombre qui fait ressortir les cartes claires.
- `pitup/tools/build_depth.py` → projet `hf/videos/pitup-depth`, 19,2 s. Il réutilise `ICO`, `fiche()`, `PROD` et le CSS de la fiche de `build_clean.py`. Même musique (« Blue Lights » dès 39,87 s) : à signaler. Livré par `livrer.sh` : charte 0 erreur, −13,9 LUFS, crête −2,6 dB.
- Déroulé :
  - fond bleu nuit #0d1b2a avec halo bleu et sol en perspective ; un faisceau crème balaie l'écran et révèle « PitUp » par une mise au point ;
  - l'icône PitUp reste en haut ; trois photos de Lubumbashi (Alilac, avenue, tour) flottent à trois profondeurs et la caméra avance entre elles pendant « Les boutiques / de Lubumbashi, / dans ton téléphone. » ;
  - les six fiches article PitUp sur un carrousel circulaire 3D (rayon 760 px) qui arrive du fond puis tourne d'une fiche tous les deux temps ; fiche de face nette, les autres floues, plus sombres et en biais ; reflet sous chaque fiche ;
  - promesse mot par mot avec mise au point (flou 22 px → net) ; fin bleue avec badges.
- Pièges techniques (notés dans `3-atelier/outils.md`) :
  - une opacité < 1 sur un conteneur `preserve-3d` aplatit toute la scène : mettre l'opacité sur chaque fiche ou photo ;
  - un dessin image par image piloté par un « clock » GSAP s'exécute avant les autres tweens du même instant : il affichait l'état de l'image précédente. Calculer angle, profondeur et opacité directement à partir du temps.
- Retour sur la v2 : « C'est trop peu » (voir `1-essentiel/apprentissages.md`, 27 nov.).

## Motion « duo » v1 (27 nov.)

- Ce que ses références apportent :
  - r9 (DataSave, en français) : accroche par une question sur un vrai problème (« Et si tes forfaits Internet ne se perdaient plus… »), puis « Eh bien, ton rêve vient d'être réalisé… Découvre DataSave ».
  - r4 : « Still looking for an editor? » puis une barre de recherche qui tape la question.
  - r1 et r2 : texte qui arrive avec la voix ou au curseur.
  - r5 : un mot à la fois, fond clair et fond foncé en alternance, mot clé plus gros en couleur.
- Texte (acheteurs ; F = sœur, G = garçon) :
  - F : « Tu fais encore le tour de toute la ville pour trouver tes habits ? »
  - G : « Ça, c'est fini. Tout est sur PitUp. »
  - F : « Des baskets, des pulls, des mocassins, des montres… »
  - G : « Les boutiques de Lubumbashi, direct dans ton téléphone. »
  - F : « Tu choisis, tu commandes… »
  - G : « On te livre. »
  - F : « Et tu paies à la livraison. »
  - G : « Allez, télécharge l'appli ! »
- Image :
  - fond clair, grand logo PitUp plat fondu dans le fond (#e4eef7 sur #f5f8fb, ou #3aa2df sur le bleu), qui dérive lentement ;
  - coupes franches vers le bleu PitUp pour les répliques du garçon ;
  - un mur de ses 19 articles en 4 colonnes qui défilent en sens contraire ; à chaque catégorie dite (baskets, pulls, mocassins, montres), ses pièces ressortent et le mot s'affiche dans une pastille bleue ;
  - la fiche article PitUp monte sur « téléphone » ; sur « Tu choisis », la photo change vite ; sur « tu commandes », le bouton « Acheter maintenant » s'enfonce.
- Outils : `pitup/tools/build_duo.py`, `pitup/tools/pick_duo.py` (choix des prises : texte exact, ton, ressemblance, haché).
- Voix :
  - sœur : recette du 14 nov. (`vox_clone_texts.py`, référence = 21,3 premières secondes de sa vidéo TikTok, `scratchpad/inbox/soeur/src.wav`) ;
  - garçon : recette v3 du présentateur (`vox_jobs.py`, amorce F + `ref2.wav`).
- Musique : Dave & Tems « Raindance » (nouvelle).
- Mémoire : VoxCPM (environ 8 Go) et Whisper medium (3 Go) en même temps font tuer le processus. Les lancer l'un après l'autre.
- Livré : `PitUp-Motion-duo-v1.mp4`, 20,8 s, charte 0 erreur, −13,9 LUFS. Musique : instrumental de « Raindance » (voix retirées par demucs) à partir de 36,873 s (temps du morceau), −17 dB sous les voix, remontée sur la fin.
- Prises retenues : sœur fs0_2, fs1_6, fs2_2, fs3_2 (204 à 227 Hz) ; garçon g_0_2, g_1_2, g_2_1, g_3_2. Contrôle : Whisper sur le mélange final entend tout le dialogue.
- Bruitages tirés de ses références : pas encore ajoutés (seul le déclic 1432 sur une coupe sur deux). À faire si la v1 lui plaît.
- Pièges :
  - `pitup/tools/av.py` masque la bibliothèque `av` de faster-whisper : lancer les scripts de `pitup/tools/` avec `python -I` ;
  - les chemins de `place.json` sont relatifs au scratchpad : `build_duo.py` les complète et refuse une voix vide (une v1 sans voix a failli partir) ;
  - le volume se mesure avec ebur128 (même mesure que la charte), cible −13,6 LUFS avant rendu.
- Retour sur la v1 : « très nul visuellement… pas pro » ; ne garder que la voix de la fille. Voir « Motion solo ».

## Motion « solo » v1 (27 nov.)

- `pitup/tools/build_solo.py` → `hf/videos/pitup-solo`, 19,9 s, charte 0 erreur, −13,8 LUFS. Livré : `PitUp-Motion-solo-v1.mp4`.
- Voix : la sœur seule, en 4 blocs de deux phrases (et non phrase par phrase) pour une intonation continue. Style : « voix claire et naturelle, débit fluide et posé, bien articulée, avec le sourire ». 4 prises par bloc, choisies avec `pick_duo.py`.
  - Prises retenues : b0_2, b1_1, b2_2, b3_1.
  - Contrôle de la question : la hauteur de « habits » monte de 172 à 250 Hz.
  - Texte : « Tu fais encore le tour de toute la ville pour trouver tes habits ? Ça, c'est fini. » / « Sur PitUp, les boutiques de Lubumbashi sont dans ton téléphone : des baskets, des pulls, des mocassins, des montres… » / « Tu choisis, tu commandes, et on te livre. Et tu paies à la livraison. » / « Allez, télécharge l'appli ! »
- Image (d'après r2 et r5) :
  - fond crème (dégradé radial blanc → #efe9dd) en alternance avec le bleu PitUp à anneaux fins ;
  - petites étiquettes dans les quatre coins (icône + PITUP, LUBUMBASHI — RDC, BOUTIQUES LOCALES / LIVRAISON, PI-TUP.COM) ;
  - 1 à 3 mots en 144 px (233 pour « fini. »), qui montent d'un masque quand ils sont dits ; le groupe suivant pousse le précédent ;
  - les premiers mots sont tapés avec un curseur bleu ;
  - une petite photo s'ouvre dans le texte (« ville », « habits ») ;
  - « Sur » puis le logo plat bleu ;
  - articles détourés (rembg isnet, `scratchpad/appimg/cut2/`) qui suivent la voix, avec une liste de catégories qui tourne comme la roue de mots de r2 ; puis tous ses articles défilent vite jusqu'à la coupe ;
  - trait bleu sous « livraison. ».
- Son : musique à −20 dB sous la voix. Déclic 1432 sur les coupes qui tombent dans un silence (la première coupe tombait sur « habits »).
- Détourages écartés : polos zippés (le blanc se perd), Timberland (boîte restée). Les Air Max grises gardent une ombre grise.
- Mémoire : rembg (birefnet), VoxCPM et Whisper ne tiennent pas ensemble. Lancer un seul gros modèle à la fois ; rembg isnet en 1100 px passe seul.
- Retour sur la v1 : « Travaille encore un peu mieux le texte de la fille. Niveau effets sonores ??? »
- Bug trouvé : dans la v1, la ligne des déclics était devenue un commentaire (texte inséré après un `#`), donc la v1 n'avait **aucun** bruitage. Toujours vérifier la bande de bruitages (`sfx peak` affiché par le script).

## Motion « solo » v2 (28 nov.)

- Livré : `PitUp-Motion-solo-v2.mp4`, 24,0 s, charte 0 erreur (attention : 3e usage de « Raindance »), −13,9 LUFS.
- Texte (sœur) :
  - « Le soleil, les embouteillages, boutique après boutique… tout ça pour une seule paire de baskets ? »
  - « Ça, c'est fini. Avec PitUp, les boutiques de Lubumbashi viennent à toi. »
  - « Des baskets, des pulls, des mocassins, des montres… Tu choisis, tu commandes, on te livre. »
  - « Et tu paies seulement à la livraison. »
  - « Télécharge PitUp, et fais tes achats sans bouger de chez toi. »
- Piège voix : sans article, « pulls » sort en « poules », « pulse » ou « pose » (4 prises sur 4) ; avec « des pulls », c'est bon. Prises retenues : b0_0 (question qui monte de 241 à 334 Hz), b1_3, b2_1, b3_0, b4_3.
- Bruitages (extraits de ses références, `scratchpad/sfx/ref28/`, hors dépôt ; repérés avec `earshot timeline`, vérifiés avec `earshot describe`) :
  - `key` : r2, 1,00–1,26 s, frappe de clavier ; une frappe par lettre sur « Le soleil, » tapé ;
  - `whoosh` : r2, 2,00–2,32 s ; sur les passages crème → bleu ;
  - `stab` : r5, 4,33–4,62 s, frappe sèche ; sur « fini. » et sous « livraison. » ;
  - `riser` : r2, 20,55–21,34 s, montée inversée ; pendant le défilé de tous les articles, jusqu'à la coupe ;
  - `sub` : r2, 30,40–31,30 s, coup grave sur fond silencieux ; sur la carte de fin ;
  - plus le déclic 1432 à l'arrivée du logo et sur la coupe « Et tu paies » ; une petite frappe à chaque catégorie de la liste ;
  - écarté : le « pop » de r4 (contient de la voix).
- Correctifs d'image : frappe et curseur calculés ensemble à partir du temps (le curseur avait une image de retard) ; plus de marge sous les mots dans le masque (le « q » était coupé).

## Motion v3 (28 nov.), d'après les références Instagram (Lumo, Bitstack, Holo)

- Choix du fondateur : « Les deux » (v3 maintenant avec ce qu'on a, puis remplacer les plans par ses rushs) ; « Tout Lubumbashi » pour les quartiers ; « Oui » à une police d'accent italique à empattements.
- `pitup/tools/build_v3.py` → `hf/videos/pitup-v3`, 26,1 s, charte 0 erreur (attention : 4e usage de « Raindance »), −13,7 LUFS. Livré : `PitUp-Motion-v3.mp4`.
- Texte (structure Lumo : mini-histoire du problème → « Et si… ? » → solution) :
  - « Tu as vu un pull qui te plaît… mais la boutique est à l'autre bout de la ville. »
  - « Le soleil, les embouteillages… et quand tu arrives, plus ta taille. »
  - « Et si la boutique venait à toi ? Sur PitUp, tu choisis, tu commandes, on te livre. »
  - « Et tu paies seulement à la livraison. »
  - « À Golf, à Bel-Air, à Kenya… partout à Lubumbashi. » (Golf, Bel-Air et Kenya : à faire valider)
  - « Télécharge PitUp, et fais tes achats sans bouger de chez toi. »
  - PitUp n'est dit qu'à 10 s, mais le logo et l'étiquette PitUp sont visibles dès la première image.
- Prises : b0_0, b1_2, b2_1, b3_0, b4_0 (b4_3 écartée : 47 Hz trop grave), b5_0 (la seule où PitUp est bien dit ; un peu hachée, 3,5 creux/s).
- Image :
  - pull détouré au-dessus des mots ;
  - photo de la ville dans une carte arrondie avec une forme organique derrière (Lumo) ;
  - minibus jaune dans une grande carte sur le bleu, texte blanc dessus ;
  - « ta taille. » barré (Bitstack) ;
  - défilé de tous ses articles sur « tu choisis » ;
  - deux notifications PitUp (« Commande confirmée — Pull torsadé Ralph Lauren », « Ton livreur est en route — Paiement à la livraison ») ;
  - roue « Livré à : Golf, Bel-Air, Kenya, partout à Lubumbashi » sur des photos de la ville (144 px) ;
  - Instrument Serif italique pour pull, ville, taille, toi, livraison.
- Bruitages : comme la v2, plus un pop par notification (frappe courte en attendant un pop sans voix tiré de Holo) et une frappe par quartier.
- Les photos de Lubumbashi font 608 px de haut : jamais en plein écran vertical, toujours en carte avec un lent zoom.
- Collage des mots coupés par Whisper (« Bel » + « Air ») dans `build_v3.py`.
- À remplacer quand ses rushs arrivent : les cartes de ville et le minibus, par de vrais plans (scroll de l'appli, livreur qui remet un colis, paiement en espèces, rue animée).

## Motion v4 (28 nov.) : v3 rendue fluide et propre

- Retours : « au Golf, au Bel-Air, à la Kenya » ; « plus pro, fluide et naturel, pas rempli de petites imperfections ».
- Livré : `PitUp-Motion-v4.mp4`, 25,7 s, charte 0 erreur, −13,7 LUFS. Même script `build_v3.py`. Voix : nouvelle prise b4_2 pour les quartiers (exacte et fluide ; 240 Hz, un peu au-dessus de la moyenne).
- Système d'animation (remplace le mot-par-mot de la v3) :
  - une phrase entre d'un bloc à son premier mot (montée + fondu, 0,55 s, 45 ms entre les mots) et sort en fondu 0,2 s avant la suivante ;
  - un seul emplacement de texte par scène : centré sans image, en 89 px sous l'image avec une image ;
  - images : entrée en fondu + légère montée (0,6 s), lent zoom tant qu'elles sont à l'écran, sortie en fondu (0,3 s) ;
  - formes organiques qui changent lentement de contour ;
  - ombre douce sous les articles détourés ;
  - plus de petites photos dans le texte, plus de rebond (back.out) ;
  - carte du minibus en 900 × 900 (moins agrandie, plus nette) ;
  - roue « Livré : au Golf, au Bel-Air, à la Kenya, partout à Lubumbashi ».
- Piège de rendu : le rendu calcule les images dans l'ordre. Si la sortie d'un élément commence alors que son entrée n'est pas finie, l'élément peut réapparaître (« PitUp » fantôme sur les articles). Après chaque sortie, poser `tl.set(sel, {opacity: 0}, fin)`, et finir les entrées avant les sorties.
- Contrôle avant livraison : planche de la vidéo **rendue**, 4 images par seconde (`ffmpeg -vf fps=4,scale=135:240,tile=13x4`), en plus des aperçus navigateur.
