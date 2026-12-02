# Motion design « façon pub de SaaS » (29 nov., v2 le 2 déc. REFUSÉE, v3 le 2 déc. REFUSÉE)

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

## v2 (2 déc.) : le problème d'abord, un écran vivant

- Déclencheur : il a envoyé « Raindance » (Dave & Tems) sans commentaire, en réponse à « dis-moi go, ou envoie-moi un autre son ». Lu comme : go pour la v2, sur ce son.
- Ce qui change, d'après les références du 30 nov. (Pulse, CarePath, `references-motion.md`) :
  - ouverture sur le problème : « Tu cherches *un habit.* » tapé, puis un plan de ville où un point « toi » marche d'un marché à l'autre ; à chaque marché, une épingle tombe et une question : « Ce marché ? », « Celui-là ? », « Encore un *autre ?* » ; les marchés visités pâlissent. Le logo est en haut dès la 1re image ;
  - puis « PitUp. » tapé (le « Meet Pulse »), l'interrupteur, « Trouve… », l'appli dans le téléphone (comme v1) ;
  - nouvel écran de suivi de commande qui se construit tout seul (façon CarePath) : blocs gris → contenu → étapes Envoyée, Préparée, En route, Livrée qui se cochent, barre qui se remplit, étiquette d'état qui change, trajet qui se trace avec un point de livraison qui avance jusqu'à « chez toi », puis notification « C'est livré. Tu paies à la livraison. » ;
  - un seul mot coloré par grande phrase (serif bleu).
- Les pastilles « Tu choisis → … » de la v1 sont retirées : le suivi de commande raconte la même chose en montrant.
- Script : `pitup/tools/build_saas2.py` → `hf/videos/pitup-saas2`. 28,8 s, 68 temps. Musique : « Raindance » chantée (pas l'instrumental) à partir de 54,126 s, le refrain de Tems ; on démarre après « undress ya » du couplet (vérifié par transcription : la vidéo commence sur « …the way in my mind »). Charte 0 erreur, −13,9 LUFS.
- Livré : `PitUp-Motion-SaaS-v2.mp4`.

### Pièges v2

- Le contrôle de charte prend un identifiant CSS qui ressemble à une couleur (`#acc`) pour une couleur hors charte : choisir des identifiants qui ne sont pas des nombres hexadécimaux.
- Une règle `#c1 span{color}` (identifiant + balise) passe devant `.cp.b` : l'étiquette « En route » était bleue sur bleu. Préfixer les règles de l'étiquette par les identifiants.
- Une valeur Python (`b(2)`) collée dans le JavaScript casse toute l'animation sans message visible au rendu : vérifier la page avec Playwright (`pitup/tools/snap.js`) avant de rendre.
- Le conteneur avait perdu `librosa` : `pip install librosa soundfile`.

### À signaler

- 5e usage de « Raindance » (les 4 premiers sur l'instrumental, autres passages).
- Toujours « Vb business » et « Polo Lacoste » dans les captures de l'appli.

## v2 refusée (2 déc.)

« C'est trop mécanique et IA. C'est quoi cette carte 💔. Le son des animations et bruitages vraiment c'est dégueulasse. »
Mes fautes, mesurées sur la vidéo :
- **Son** : touche de clavier sur chaque lettre, pop sur chaque clic, collés sur une chanson R&B très grave (Raindance : presque rien au-dessus de 4 kHz). Ça enfreignait déjà « Trois sons seulement » et « jamais de pop » (`regles.md`). Dynamique écrasée : 1,8 LU d'écart de volume, contre 3,6 à 5,4 LU dans ses vidéos préférées.
- **Mouvement** : des gestes très courts (0,18 s en moyenne, contre 0,4 à 0,6 s dans « point », « glass », « survol », et environ 1 s dans le métal liquide) et saccadés (variation d'une image à l'autre égale à la moitié du mouvement, contre moins de 10 % dans « point » et « survol »). Sept scènes qui repartent à zéro avec la même coupe floue.
- **Images** : plan de ville dessiné, épingles, « Boutique partenaire », écran de suivi inventé : rien de vrai, donc ça fait « IA ».
La suite : voir l'analyse des 7 vidéos dans `references-motion.md` (lot du 2 déc.) et les règles « Mouvement (2 déc.) » et « Le son vient de la musique » de `regles.md`.

## v3 (2 déc.) : la vraie carte comme fil, la voix de la sœur

- Demande : « Avec sa voix. Raindance. » (réponse à mes deux questions après la synthèse des 56 vidéos).
- Script : `pitup/tools/build_saas3.py <voice.json>` → `hf/videos/pitup-saas3`, 22 s. Musique : même passage que la v2 (54,126 s), mixée par `motion_mix.py` sous la voix. **Aucun bruitage.**
- Le fil : la **vraie carte OpenStreetMap de Lubumbashi** (zoom 16, 2160 × 3840, crédit « © OpenStreetMap ») est le sol de tout le film :
  1. « Tu cherches un habit, et tu fais tous les marchés de la ville. » : la carte inclinée en perspective, la caméra glisse lentement ;
  2. « Avec PitUp, les boutiques de Lubumbashi viennent à toi. » : 12 **vrais logos de boutiques** de pi-tup.com montent de la ville et se rangent en anneau qui tourne lentement autour de la tuile PitUp ;
  3. « Tu choisis ton article, et tu commandes. » : téléphone 3D (tranche en couches) avec les vraies pages de l'appli (prix masqués), 8 vrais produits détourés qui flottent autour ;
  4. « Nous te livrons chez toi, et tu paies à la livraison. » : la carte redevient plate, le trajet se trace sur de **vraies rues** (`map_route.py`) jusqu'à un repère maison, la caméra suit la tête du trajet ;
  5. « Télécharge l'appli. PitUp, le commerce, simplement. » : carte de fin claire (icône, mot, signature, pi-tup.com, « Disponible sur », badges).
- Lumière de fenêtre : bandes d'ombre floues qui dérivent lentement sur tout le film (une seule animation de 22 s).
- Mouvements : 0,5 à 1,5 s, courbes douces (`power3`, `sine`), rien au métronome, aucune scène qui repart à zéro.
- Voix : prises a_2, b_0, c_0, d_0, e_2 (`scratchpad/audio/s3/`, 186 à 210 Hz, texte vérifié par transcription et phonèmes). Placement : `audio/s3/place.py`.

### Pièges v3

- VoxCPM restait bloqué au chargement (réseau Hugging Face) : lancer avec `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`.
- Whisper entend « un abîme » pour « un habit » : les phonèmes donnent bien [a n a b i] ; c'est la transcription qui se trompe.
- Le trajet doit être tracé pendant la phrase entière : la caméra descend sur la carte 1,4 s **avant** « Nous te livrons », le trajet finit sur « livraison ».
- La carte doit toujours couvrir l'écran : bornes sur la position de la caméra une fois la carte à plat.
- Mesure voix/musique sur la dernière phrase : 8,7 dB (au lieu de 12) à cause d'une pause de 0,5 s après « PitUp ». Baisser la musique là ne sert à rien : `motion_mix.py` remet la musique à niveau constant sous la voix.

### À signaler

- 6e usage de « Raindance ».
- La page produit de l'appli montre toujours « Vb business ».

## v3 refusée (2 déc.)

« Je vois pas la plus value de la vidéo franchement. Le téléphone doit toujours être en 3D et pas juste une plaque. »
- Téléphone : `build_saas3.py` a un `phone()` allégé (9 couches, sans boutons ni caméra) qui monte de face sans tourner. Il faut reprendre `phone()` de `build_launch3.py` (20 couches, boutons, caméra) et le faire tourner pour montrer la tranche.
- Plus-value : la forme est corrigée (0 coupe, 16 dB de dynamique, sans bruitage), mais le fond est le même argumentaire que les vidéos précédentes. Rien de neuf, pas d'émotion. Ce qu'il faut changer est l'idée, pas la finition.
