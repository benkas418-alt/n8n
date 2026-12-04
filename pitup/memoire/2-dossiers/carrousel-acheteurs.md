# Carrousels acheteurs (4 déc.)

Demande : « Avant de passer à un autre motion, il me faut des carrousels. » Choix : acheteurs, même message que la Motion Pro v7 validée ; un seul carrousel, en 4:3 paysage (1440 × 1080).

## Fabrication
- `pitup/tools/build_carrousel_acheteurs.py <dossier>` écrit la page (une `section.s` par diapositive) et copie les éléments de `pitup-pro2/assets` (scratchpad : produits détourés, logos de boutiques, captures de l'appli, hors dépôt).
- `DSF=2 node pitup/tools/shot_carrousel.cjs <page> <dossier> <préfixe>` : une image JPEG qualité 92 par diapositive (2880 × 2160).
- Style de la Motion Pro : fond clair, Poppins 700, un mot dans le cadre bleu ou en italique bleu, un seul objet par diapositive, téléphone 3D `phone3d.py`, flèche bleue de défilement, aucun compteur ni petite carte.

## Les 11 diapositives
1. « Pas besoin de commander en Chine, à Dubaï ou en Tanzanie. » (texte seul, pays barrés)
2. « Ce que tu cherches est déjà à Lubumbashi. » + 5 logos de boutiques
3-6. Chaussures (Soulier d'or), maillots (MekorStore), parfums (Natty boutique), lunettes (KY SHOP Accessories)
7. « Tout ça, tu le trouves dans les boutiques d'ici. » + téléphone (Marché)
8. « Aujourd'hui, ces boutiques sont sur une appli créée par des jeunes lushois. » + grande icône
9. « Tu commandes chez elles, et nous te livrons. Tu paies à la livraison. » + téléphone (page maillot)
10. « Chaque commande fait grandir une boutique de chez nous. » + MekorStore et courbe
11. Logo, « le commerce, simplement. », « Télécharge l'appli », badges officiels

## Corrigé avant livraison
- En-tête « Lubumbashi · +100 boutiques locales » → « Lubumbashi » : le chiffre est réservé au message vendeurs.
- Même chaussure en 1 et 3, même écran en 7 et 8 : la couverture devient texte seul, la 8 montre l'icône.

## Livré
`scratchpad/livrables/carrousel-acheteurs/PitUp-carrousel-acheteurs-01…11.jpg`, le 4 déc. En attente de son retour.

## Puis « Il m'en faut même 5 » (4 déc.)
Quatre de plus, chacun avec un angle neuf (règle du 2 déc. : chaque contenu apporte quelque chose de nouveau, pas encore « tu commandes, on te livre, tu paies ») :
- `boutiques` (8) : faire connaître des boutiques réelles, une par diapositive (MekorStore, Hussein Fashion, MaLingerie, KY SHOP Accessories, Magloire Boutique). Ce qui est dit de chacune vient de son logo ou d'un produit déjà montré avec elle.
- `tenue` (9) : une tenue complète, un article par diapositive (t-shirt, pull demi-zip, veste en cuir, mocassins, lunettes, parfum). Seuls les produits sans logo de grande marque visible (le dossier `fly` en contient beaucoup : Nike, Adidas, Barça, Diesel… écartés). Boutique nommée seulement quand elle est connue (lunettes, parfum). **À vérifier avec lui : que le t-shirt, le pull, la veste et les mocassins sont bien vendus par des boutiques de l'appli.**
- `fierte` (6) : le texte du film « fierté » (28 nov.), formulation « des jeunes Lushois », couleurs du drapeau en fin trait sur la dernière diapositive seulement (charte).
- `mode-emploi` (6) : trouver un article sur l'appli, un geste par diapositive, sur les vrais écrans (Marché, page MekorStore, page du maillot, bouton « Acheter maintenant »).
Fabrication : `python3 pitup/tools/build_carrousel_acheteurs.py <dossier> <nom>` (noms : acheteurs, boutiques, tenue, fierte, mode-emploi).
Corrigé à l'aperçu : retours à la ligne ratés sur 3 couvertures, texte qui touchait le logo (fierté 3), lunettes coupées au bord (hauteur 330 px).
Livrés : `scratchpad/livrables/carrousel-<nom>/`, 2880 × 2160. En attente de son retour.
