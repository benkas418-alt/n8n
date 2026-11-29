# Motion design « façon pub de SaaS » (29 nov.)

## Demande

- « Je veux un SaaS », puis « Vidéo de motion ». J'ai compris « un logiciel à vendre » et livré un plan + prototype (`saas-motion.md`). Sa correction : « moi, quand je parlais, c'était plus d'une vidéo de motion design ». Il voulait une **vidéo de motion dans le style des pubs de SaaS**, comme sa référence « Claude & me » (`references-motion.md`, lot du 29 nov.).

## v1 : recette

- Script : `pitup/tools/build_saas.py` → `hf/videos/pitup-saas`. 9:16, 25,5 s, sans voix. Livré par `SON=<projet>/assets/mix.wav livrer.sh … --musique anxiety:70.774` : charte 0 erreur, −13,9 LUFS.
- Scènes calées sur les temps de la musique (Anxiety à partir de 70,77 s, 0,44 s par temps) :
  1. Cadre de logiciel de design (grille, petites étiquettes dans les coins) ; « PitUp. » tapé lettre par lettre avec un curseur ; cadre de sélection avec poignées et l'étiquette « MARKETPLACE · LUBUMBASHI » ; curseur marqué « Toi ».
  2. Interrupteur : « Chercher partout. » (gris) → clic → « Tout trouver *ici.* ».
  3. « Trouve » fixe, souligné d'un trait ondulé ; le mot change sur le temps : « tes habits. », « ton repas. », « tes courses. », « tout, *ici.* » ; fond clair et fond bleu en alternance.
  4. Téléphone avec la vraie appli (prix masqués) : le curseur touche « Vêtements », puis « Polo Lacoste », puis « Acheter maintenant » ; carte « Commande envoyée. La boutique prépare ta commande. ».
  5. « COMMENT ÇA MARCHE » : pastilles reliées par une ligne ondulée qui défilent avec un flou : Tu choisis → Tu commandes → On livre → Tu paies à la livraison.
  6. Fin claire : icône bleue, mot PitUp, « Le commerce, *simplement.* » tapé, pi-tup.com, « Disponible sur », badges.
- Sons seulement sur de vrais gestes (`scratchpad/sfx/ref28/`) : touche de clavier sur chaque lettre tapée, clic sur chaque toucher, souffle quand les pastilles bougent.

## Pièges

- Le moteur de rendu baisse le son d'un mélange qui contient des clics nets (« Audio lowered by 9.2 dB to stay under −1 dBTP »), même quand le fichier est à −1,5 dBTP. Solution : `SON=mix.wav livrer.sh …` remet notre mélange sur la vidéo rendue (AAC 256k, twoloop) et affiche le vrai pic du fichier livré.
- Le contrôle de charte reconnaît la police d'accent par le nom de fichier : il doit contenir `instrument-serif`.
- Le dernier mot en serif bleu sur fond bleu disparaît : sur fond bleu, prendre l'accent clair #bfe3ff.
- GSAP 3 : `className` dans `tl.set` ne marche pas ; changer les couleurs directement. Les positions qui dépendent de la largeur du texte se calculent au démarrage de l'animation (valeur fonction), une fois les polices chargées.

## À signaler

- Musique « Anxiety » déjà utilisée dans le motion drench (autre passage ici).
- La fiche produit montre le nom d'une vraie boutique (« Vb business ») et « Polo Lacoste » : vérifier l'accord de la boutique.
