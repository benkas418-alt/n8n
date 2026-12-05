# Motion « Shopping » (d'après la pub Google Shopping de @snipzy.ae)

Demande du 5 déc. : il a trouvé la référence « très bien réalisée » et a validé le plan (« Oui lance »).
Analyse de la référence : `references-motion.md`, section @snipzy.ae.

## Recette de l'essai 1 (5 déc.)

- Vertical 1080 × 1920, 24 s, sans voix, texte à l'écran.
- Musique : Mixkit n° 726 « Stylz » (licence Stock Music Free), à partir de 7,0 s du morceau.
  Mesures : charleston toutes les 0,2234 s, temps 0,4468 s (134 BPM), drop sur 7,38 s du film.
  Intro remontée de 5 dB avant le drop (le morceau est très calme avant 14,4 s).
- Grille de montage : `b(k) = 7,38 + k × 0,4468` ; chaque scène commence sur une mesure.
- Scènes :
  1. 0 – 3,8 s : deux barres de verre tapent « Faire toutes les boutiques… » puis « …encore et encore. » ; articles flous qui dérivent derrière.
  2. 3,8 – 9,2 s : « Et si » souligné à la main, « c'était… », puis « simple. » en grand sur le drop ; « Tes boutiques, dans ta poche. »
  3. 9,2 – 12,7 s : la vraie barre de recherche arrive en 3D, « chemise » tapé lettre par lettre, la chemise sort de la barre.
  4. 12,7 – 16,3 s : file de 14 vrais articles détourés, la caméra la traverse, un seul net à la fois ; « Les boutiques de Lubumbashi, dans une seule appli. » ; la vraie fiche de la chemise (Et E.M Kitendi) monte, clic sur « Panier ».
  5. 16,3 – 19,9 s : la chemise tombe dans un colis blanc PitUp, les rabats se ferment, pastille logo ; « Livrée chez toi. », « Tu paies à la livraison. », vraie carte de la boutique.
  6. 19,9 – 21,7 s : « le commerce, simplement. » sur un fond bleu flou.
  7. 21,7 – 24 s : carte de fin (logo, signature, « Disponible sur », badges).
- Sons (3 types validés) : frappe au clavier (0,15 s, 2,0 s, 9,61 s), clic sur Panier (15,87 s), pop à la fermeture du colis (17,21 s).
- Master : `volume=-1.6dB`, limiteur −3,5 dB → −14,3 LUFS, crête vraie −3,4 dB après AAC.
- Projet : `scratchpad/hf/videos/pitup-snip/`, mix `scratchpad/snip/mix/mix.py`.
- Le lint de la charte a bloqué une première version : colis kraft et tailles de texte hors échelle. Colis refait en blanc et bleu PitUp, tailles ramenées à 34 / 55 / 89 / 144 / 233.

## Description livrée

Faire toutes les boutiques pour une chemise, encore et encore… c'est fini.
Tu tapes ce que tu veux, tu choisis chez une boutique de Lubumbashi, on te livre.
Tu paies à la livraison.
PitUp, le commerce, simplement.
#Lubumbashi #RDC #PitUp #ShoppingLushi

## État

Essai 1 livré le 5 déc., pas encore relu par un relecteur indépendant (objectif 8/10), en attente de son retour.
