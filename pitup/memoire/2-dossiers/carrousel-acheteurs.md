# Carrousel acheteurs (4 déc.)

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
