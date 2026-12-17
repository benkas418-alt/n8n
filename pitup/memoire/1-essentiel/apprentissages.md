# Journal d'apprentissage

Tenu par la compétence `pitup-apprentissage`. Une entrée par retour du fondateur, la plus récente en haut.
Format : date · contexte · ce qu'il a dit (au plus près de ses mots) · ce que j'en retiens · où c'est rangé.
« (interprétation) » marque ce qui vient de moi et non de lui.

## 2026-12-13

- **« Il y a certaines choses que tu as changées par rapport à l'ending des vidéos. Les logos arrivent seulement comme ça avec les badges […] Alors qu'avant, il y avait la flèche. D'abord, le P de PitUp apparaissait. La flèche venait entrer dans le P. Ça faisait une belle animation. Mais tu as bougé ça. »** Cause : depuis les motions de décembre, j'ai écrit chaque fin à la main avec le logo entier qui glisse. Les pièces de l'animation (`logo_split.py`) étaient restées dans le dossier temporaire, effacé depuis. Retenu : la fin signature est une règle (`regles.md`) ; ses pièces se refont avec `pitup/tools/logo_split2.py`, qui est dans le dépôt. Les autres ajouts (compétences, script d'installation) restent comme ils sont.

- **v6 après publication : « Les plans sont flous (la majorité). »** C'est vrai : ses rushes sont des vidéos TikTok retéléchargées en 1024 × 576 à environ 1 Mb/s, recadrées en vertical, donc agrandies environ 3 fois. Je l'avais signalé, mais j'ai monté quand même. Or la règle « Netteté d'abord » (14 nov.) dit qu'un plan flou est refusé, même s'il est le seul à montrer Lubumbashi. Retenu :
  - **aucune source sous 1080 p dans le sens de la vidéo** : un plan horizontal en 576 p ne va pas dans une vidéo verticale ;
  - **demander les fichiers d'origine aux créateurs** (il a leur accord) au lieu de travailler sur des copies TikTok ;
  - **mesurer la netteté avant de monter**, et refuser le plan s'il est mou, même quand la relecture donne 8/10 ;
  - la relecture indépendante avait relevé « un peu mous » comme défaut faible : à l'avenir, c'est un défaut bloquant.

- **Motion identitaire v6 : « OK la vidéo ».** C'est la première version de cette série qu'il valide. Retenu, ce qui a marché :
  - **ses vrais rushes de Lubumbashi**, avec les filigranes retirés sans flou ;
  - **un seul étalonnage** pour tous les plans ;
  - **un texte qui part d'un vrai problème de la ville** (« Lubumbashi, ton cuivre a fait le tour du monde. Mais pour une chemise, tu fais encore le tour de la ville »), avec PitUp dans la 2e phrase ;
  - **1 à 3 mots à l'écran**, calés mot à mot sur la voix ;
  - **le téléphone 3D de Blender**, pour un seul plan ;
  - **des plans de 1 à 2,5 s**, avec un carton de fin court ;
  - deux relectures indépendantes avant livraison (8/10).
  - (interprétation) la moto et l'archive des mineurs sont acceptées dans cette vidéo. Il n'a pas répondu à ces deux questions : ne pas en faire une règle générale.
  Rangé : `2-dossiers/motion-identite.md`.

## 2026-12-12

- **Sur la v6 en cours : « ce que j'ai toujours dit par rapport au téléphone. Un téléphone en 3D, un bon téléphone 3D. Et quand tu mets les choses à l'intérieur, tu t'assures que tout est ajusté de manière à ce que ça ressemble à un vrai téléphone. »** J'avais mis l'appli dans un rectangle arrondi plat, avec des bords coupés. Retenu : l'appli va toujours dans le téléphone 3D de Blender (`b3d_identite.py`, plan D sur fond bleu PitUp), avec l'écran ajusté à la bonne proportion.
- **« Je n'ai pas interdit à ce que les marques figurent […] je n'ai jamais dit ça. »** J'avais retiré des plans (une Mercedes, une page de l'appli avec Lacoste et Ralph Lauren) à cause d'une ligne de `regles.md` (« logo de grande marque visible » parmi les interdits, notée vers le 14 nov.) et de mes propres consignes de relecture. Retenu : les marques sont permises ; la ligne est retirée de `regles.md`. Les prix et les chiffres à l'écran restent interdits.

- **Compte Instagram de PitUp : `pitup.rdc`.** À mettre dans `pitup/instagram/voice.md` (ligne « Handle : À COMPLÉTER », fichier sur la branche principale, ajouté par la PR #144). Les 13 compétences `ig-*` ont été contrôlées le 12 déc. : aucun appel réseau dans leurs scripts, aucun hook, aucun réglage modifié, elles ne publient jamais. Seul `ig-viral` demande d'utiliser un navigateur pour lire des reels, à vitesse humaine, sans jamais se connecter à Instagram à la place du fondateur.

- **Ses rushes de Lubumbashi (5 vidéos TikTok) : « Uniformise le colorgrading et sélectionne des plans clairs (haute et bonne résolution). »** Puis : « pour ce qui est des droits, j'ai leur accord, mais il faudrait supprimer les filigrammes des créateurs TikTok et reconstruire les parties en question […] pour que ça ne semble pas que c'est flouté. »
  Retenu :
  - **un filigrane se retire en recadrant ou en reconstruisant l'image (outil `pitup/tools/demark.py`), jamais en floutant** ; vérifier chaque plan en grand avant et après ;
  - **un seul étalonnage pour tous les plans en couleur** (`match_grade.py` puis la même chaîne chaude), les archives à part en noir et blanc chaud ;
  - les créateurs des rushes ont donné leur accord (selon le fondateur) ; leurs fichiers restent hors du dépôt ;
  - (interprétation) leurs vidéos ne font que 576 p : préférer les plans déjà verticaux et le dire honnêtement plutôt que promettre de la haute définition.
  Rangé : `2-dossiers/motion-identite.md`.

## 2026-12-11 (soir)

- **Motion identitaire v4 (Blender, relue 8/10) refusée.** Ses mots, au plus près : « c'est pas encore ça […] les couleurs, le color grading, les images de la visualisation. Je t'ai demandé d'utiliser Blender, mais pas pour tout et rien. Toi, tu as tout utilisé Blender […] Par rapport aux images et aux plans, utiliser même le récit de la fille, ce n'est pas maîtrisé. […] utiliser toujours l'indice de rétention. La note de viralité, c'est viralité. » Avec une nouvelle référence Instagram (reel DgY9I6Lp9Ui).
  Retenu :
  - **Blender seulement là où la 3D apporte quelque chose** (un ou deux plans forts), pas comme décor de toute la vidéo ; le reste en vrais plans et images ;
  - **l'étalonnage et le choix des images sont jugés en premier** : fond gris-bleu clair et rendu « maquette » = pas premium ;
  - **la voix de la sœur doit porter le récit et les images doivent suivre ce récit** (interprétation : l'image doit illustrer exactement chaque phrase, au bon moment) ;
  - **une note de relecture (8/10) ne vaut pas validation** : il veut l'indice de rétention et la note de viralité de ses outils, chiffrés, avant de livrer ;
  - (interprétation) la note de viralité = la grille du skill `virality` (et l'outil payant `virality_predictor` de Higgsfield, à ne lancer qu'avec son accord).
  Rangé : `2-dossiers/motion-identite.md`.

## 2026-12-11

- **« Je t'ai fait installer Blender, pourquoi tu ne l'utilises pas ? »** Avec un reel de référence « Claude + Blender » (une rue japonaise construite en 8 étapes par des scripts Python : maquette, modèle, couleurs, textures, matières, ciel, soleil, brume ; caméra fixe, aucune vidéo générée par IA).
  Retenu :
  - **la 3D d'un motion se fait dans Blender**, pas en fausse 3D HTML : la v3 « cobalt » faisait le téléphone et la batterie en CSS et a eu 6/10 à la relecture indépendante (non livrée) ;
  - la v4 construit dans Blender le téléphone (capot bleu qui s'envole, batterie « Co · Cobalt · Katanga RDC »), le minerai en relief et le colis PitUp, sur un fond clair ;
  - (leçon de la relecture, de moi) **relire `1-essentiel/regles.md` avant chaque motion** : la v3 enfreignait des règles écrites (carte dessinée, fond sombre à halo, logo absent des 3 premières secondes, trop de mots à l'écran, téléphone trop petit et presque immobile).
  Rangé : `2-dossiers/motion-identite.md`, `2-dossiers/references-motion.md`, script `pitup/tools/b3d_identite.py`.

## 2026-12-10

- **Motion identitaire : le script « robots de circulation » (v3 proposée) refusé.** Ses mots : « Non, le script n'est pas bon. […] Utilise l'outil que j'avais ajouté pour scanner les vidéos, les scripts, et mesurer la rétention. Toi, tu m'envoies des trucs pour que moi-même je valide. […] C'est vraiment pas bon. »
  Retenu :
  - **passer chaque script au crible de ses outils avant de lui montrer quoi que ce soit** : `pitup-studio`, puis `viral-psychology-strategist`, `virality` (8 points), `viral-hooks`, `storytelling-hooks`, et le minutage syllabe par syllabe ;
  - **ne pas lui envoyer un brouillon à valider** : c'est moi qui valide, avec la grille, puis je livre la vidéo finie avec le bilan des outils ;
  - un script qui se contente d'énumérer des faits ne retient pas : il faut une boucle ouverte dès la première phrase et une révélation à la fin.
  Rangé : `2-dossiers/motion-identite.md`, `.claude/skills/pitup-studio/SKILL.md` (déjà la chaîne d'outils).

- **Motion identitaire v2 : retour (dictée vocale, coupée à la fin).** Ce qu'il dit, au plus près : « tu es en train de faire textuellement selon la procédure qu'on a faite ces derniers temps […] tu refais encore la même chose » ; « certaines images, je comprends pas pourquoi tu les as mises à telle position […] une image de la circulation » ; « quand tu parles de l'histoire du pays, je ne comprends pas trop, de quoi tu parles ? […] l'article en question. Je sais que ça parle correctement, mais… ».
  Retenu :
  - **ne pas recopier la dernière recette** : la v2 reprenait la mise en page et même quatre plans de « Rejoignez-nous » (femme en kente, femme au bandeau, vendeuse, drapeau). Chaque vidéo doit avoir sa propre idée et ses propres plans ;
  - **chaque image doit se comprendre sans la voix** : le feu tricolore (mis pour « les robots règlent la circulation ») et la coupure de presse granuleuse (le réacteur) ne disaient rien au spectateur ;
  - **un fait historique bien montré vaut mieux que trois faits enchaînés** : Ishango, réacteur et robots en 12 s, c'est trop pour qu'on suive ;
  - (interprétation) il me demande d'écrire moi-même un vrai récit, pas de dérouler la procédure.
  Rangé : `2-dossiers/motion-identite.md`.

- **Motion identitaire : « Un nouveau motion. Identitaire au peuple congolais et son histoire avec la technologie et aboutissement vers PitUp. Voix off, plans et images libres de droit. »** Puis, en m'envoyant la pub « Rejoignez-nous » v8 : « Je disais dans ce sens. » Et : « Fais très attention aux images que tu choisis […] les images doivent refléter l'environnement africain. »
  Retenu :
  - « dans ce sens » = un film de **vrais plans plein écran** (visages, lieux), avec les mots blancs en bas à gauche et le trait bleu, comme « Rejoignez-nous ». Pas un motion typographique sur fond clair (ma v1, jamais envoyée) ;
  - **chaque image doit montrer l'Afrique** : prendre des plans tournés en Afrique par des vidéastes africains, et pas des intérieurs neutres qui pourraient être n'importe où ;
  - (interprétation) jamais de ville d'un autre pays présentée comme Lubumbashi ou Kinshasa : là où la voix nomme une ville, montrer une vraie image de cette ville ou une archive.
  Rangé : `2-dossiers/motion-identite.md`.

- **Lecture des vues TikTok corrigée.** Sur la grille, le haut est le plus récent, le bas le plus ancien. La vidéo record (10,9 K vues, environ 830 likes) est un **motion design** fait avec des images de Lubumbashi. Les vidéos avec des personnes (2 à 3,8 K) sont anciennes, montées par lui seul. Le motion « Toi qui vis à Lubumbashi, tu n'as plus besoin de faire toutes les boutiques pour t'habiller » (essai 3 du collage, vignette des t-shirts) a fait **1,6 K vues en une journée**. Ses mots : « nos vidéos de motion doivent surtout travailler sur ce qui est de la rétention du public […] les gens s'arrêtent, ils disent : de quoi ils parlent, ce type ? C'est ce que je veux dans tous nos motions. »
  Retenu : **la rétention est l'objectif n° 1 de chaque motion.** La première phrase nomme les gens de Lubumbashi et pose une affirmation qui surprend et fait se demander « de quoi il parle ? » ; la suite répond petit à petit, sans tout donner d'un coup. Ma première lecture (« le motion seul plafonne, passer aux visages ») était fausse. Rangé : `2-dossiers/performances-tiktok.md`, `.claude/skills/pitup-motion/SKILL.md` (section 4).

## 2026-12-05

- **Référence @snipzy.ae (pub Google Shopping) : « C'est très bien réalisé. »** Retenu (interprétation) : il aime un récit complet problème → « et si » → appli → abondance → colis → signature, sur un rythme posé, avec des interfaces filmées comme des objets en 3D et des sons discrets. Analyse : `2-dossiers/references-motion.md`.

- **« Un autre motion »** : à ma question, il a choisi le sujet **les chaussures** et **sans voix**. Retenu : un motion peut se passer de voix ; le texte à l'écran porte alors le message (accroche « TA PAIRE. », matières, « Livrée chez toi. »). Recette du collage rév. 11 reprise telle quelle. Rangé : `2-dossiers/motion-chaussures.md`.

- **Voix off v2 (son texte) : « le gros problème, c'est qu'il n'y a pas mention pour dire que les habitants de Lubumbashi se sentent concernés […] dans le préambule, on est censé délimiter qui sont concernés. »** Retenu : la première phrase d'une pub **nomme la cible** (les habitants de Lubumbashi) pour que la personne se reconnaisse tout de suite. C'est une interpellation simple, en langage normal. Appliqué : « Toi qui vis à Lubumbashi, tu n'as plus besoin de faire toutes les boutiques pour t'habiller. »

- **Deuxième texte refusé : « Plus besoin de faire tout le marché pour t'habiller. Ça veut rien dire. Parle normalement. »** Son texte à lui : « Tu n'as plus besoin de faire toutes les boutiques pour t'habiller. Tous tes articles sont ici. Tu cherches, tu trouves, tu commandes. On te livre chez toi et tu paies à la livraison. C'est tout. » Retenu : **parler comme on parle**, pas comme un slogan. Des phrases simples qu'un client dirait, sans image recherchée (« faire tout le marché », « dans ta poche »). Quand il dicte un texte, le prendre tel quel, sans le réécrire.

- **Voix off du collage : « le speech que tu as choisi, ce n'est pas bon […] Tu tapes, je sais pas quoi, non. »** Ce qu'il a dit : « il faut pas aller dans des explications qui n'intéressent pas le client. Le client a besoin de savoir que quand il arrive sur l'application, il n'a qu'à chercher, il a le truc, il commande, c'est tout » ; « quand on comble le vide, on le comble proprement » ; « il faut un vrai speech. Je t'ai donné beaucoup de trucs de copywriting » ; « certaines prononciations ne sont pas ouf ». Retenu :
  - une voix off de pub ne décrit pas l'interface (« tu tapes », « tu vois la vraie pièce ») : elle dit ce que le client gagne, en phrases courtes ;
  - le parcours se dit en trois temps secs : chercher, trouver, commander ;
  - écrire avec les outils de copywriting déjà installés (`pitup-content-engine`, `conversion-copywriting-engine`, `hook-formulas`) : tension dans l'accroche, rythme, bénéfice ;
  - le silence entre deux phrases se laisse à la musique, il ne se remplit pas de mots creux ;
  - prononciation : même les prises « justes » à la transcription peuvent sonner mal (« Ta tenue t'attend » se lit « t'as tenu ») ; éviter les enchaînements de sons proches et refaire plus de prises.

- **Collage essai 3, révision 11 (pantalon re-détouré, fin dans le téléphone, 5 sons) : « Là, c'est très bien, c'est très bien. »** Image et sons validés : ne plus y toucher. Suite demandée : « la voix off, prépare un vrai speech, un vrai truc. On compte sur toi. » Retenu : écrire un texte qui suit les plans (accroche, matières, recherche, article, commande et livraison, téléphone, signature), puis la voix de la sœur selon la recette validée, sans changer le montage.

- **Collage essai 3, révision 10 (tenue complète, sons discrets) : « là on se rapproche de l'image que j'ai en tête ».** Ses demandes : « détoure un peu mieux le pantalon » ; enlever la ligne du bas « les livraisons sont assurées par PitUp » (« le texte que tu avais déjà mis, livrée chez toi, c'était déjà bon ») ; à la fin, après l'appui sur Panier et avant les badges des stores, **tous les éléments visuels rentrent dans le téléphone**, et le téléphone montre juste l'écran PitUp ; sons : « c'est des bons effets sonores », mais « on ne met pas les effets sonores pour tout et pour rien […] ça fait trop. Tu ajustes, tu alternes ». Retenu :
  - pop / clic doux / frappe = les bons types de sons (validé) ;
  - pas un son sur chaque geste : en choisir un sur deux ou trois, alterner les types, laisser des gestes muets ;
  - une ligne d'information sous le visuel (encart « livraisons assurées par… ») n'apporte rien quand le titre le dit déjà : un message, une fois ;
  - fin de pub = les articles retournent dans le téléphone, écran PitUp, puis les badges.

- **Essai 3 (8/10 au relecteur) jugé sur deux points : « il faut proposer une tenue complète. Si tu proposes juste le haut, ça veut rien dire » ; « les effets sonores […] tu les fais au bon moment, certes, mais tu ne mets pas les bons effets sonores. C'est des effets sonores bruyants qui n'ont pas leur place. Moi, je ne les ai jamais vus dans des montages. […] À un moment, quand j'étais tout installé, tu faisais des histoires bien. Là, maintenant, c'est du n'importe quoi. »** Retenu :
  - une « tenue » = haut + bas + chaussures. Ma tenue avait deux hauts (t-shirts + pull) et pas de pantalon ;
  - le calage était bon, le **choix** des sons non : 5 whooshes « Fast whoosh transition » (Mixkit 1490), une frappe filtrée au-dessus de 2 kHz à +36 dB et un clic à +14 dB. Ces niveaux venaient des demandes du relecteur (« le clic est trop faible », « mets un whoosh sur chaque volet ») : **le relecteur ne juge pas le goût du son, le fondateur oui**. Une note de 8 ne valide pas le son ;
  - revenir aux seuls sons qu'il a acceptés : frappe quand un texte s'écrit, petite goutte / bulle quand un élément arrive, clic doux sur un appui (Motion Pro v7, validée : clic et pop Mixkit à −4 dB, musique −7 dB dessous). Pas de whoosh de transition. Niveau discret : le son accompagne, il ne couvre pas la musique ;
  - (interprétation) « quand j'étais tout installé » = la période où l'atelier son venait d'être installé (3-4 déc.), Motion Pro v7 et film produit 3D.

- **Objectif de note** : le fondateur veut des vidéos notées **8/10** par le relecteur indépendant (« Je veux qu'on monte à huit »). Boucler corrections → rendu → nouvelle note jusqu'à 8 sur chaque critère avant de livrer, et lui donner l'évolution des notes. Recette qui a marché : `2-dossiers/motion-collage.md`, section « objectif 8/10 ».

- **Collage essai 2 : « Les sons, les animations ne sont pas ouf. »** Ce qu'il a dit (au plus près) : pas besoin de griser des choses (comme la fonction panier) ; mettre des articles où on voit un seul article (les t-shirts, même plusieurs sur la photo, « ça suffisait bien ») au lieu des vestes en cuir en tas ; une vidéo de 20 à 25 s ; appliquer le système de notation de l'attention, et dans la manière de travailler. Retenu :
  - aucun voile gris ni assombrissement sur un bouton ou un écran de l'appli : un appui = petit écrasement de la carte + anneau, rien d'autre ;
  - une photo d'article = un article net, posé proprement (pas de pile en désordre) ;
  - durée cible des pubs collage : 20 à 25 s ;
  - avant de livrer : contrôle d'accroche en 8 points (`virality`) puis notation par un relecteur indépendant avec la grille `mg-styles/rubric.md` (scores sur 10, corrections classées), et correction de tout ce qui est sous 7.

- **Collage essai 1 : « Tu peux mieux faire. »** Retenu :
  - pas d'articles en 3D (relief) : « ça se voit pas que c'est réaliste ». Les vraies photos des boutiques, détourées, avec une ombre douce et un reflet de lumière ;
  - l'appli ne se montre pas en entier : on recadre sur la partie utile (la barre de recherche, on clique, on tape ; puis seulement la carte de l'article), avec beaucoup de mouvements de caméra ;
  - les dépôts GitHub qu'il donne doivent être installés **et** intégrés à la méthode (compétence `pitup-motion`), pas seulement clonés ;
  - varier la musique : il a remarqué que LINKEDIN et OLISE revenaient. Avant chaque vidéo, lire `musiques_deja_utilisees` dans la charte et prendre un titre pas encore utilisé.

- **Film produit 3D v3 : « Ce qui s'affiche sur l'écran du téléphone, de la tablette et du PC est un peu flou, l'image est comme saturée. Elle doit être plus nette. »** Retenu :
  - un écran 3D est une source de lumière pure : pas de couleur diffuse éclairée par les lampes de la scène (sinon il blanchit sous AgX) ;
  - une vitre très légère par-dessus (reflet × 0,25), sinon elle fait un voile ;
  - la profondeur de champ ne doit pas flouter l'écran qu'on regarde (f/5,6 au lieu de f/2,6) ;
  - le rendu doit être à 75 % ou plus.
  - Vérifier sur un recadrage à 100 % avant de livrer.
  - Rangé dans : `2-dossiers/motion-produit3d.md`.
- **Nouvelles références (MhdLabss, Shiro) : « Fais un essai par rapport aux vidéos, et vois ce qu'on peut récupérer dans les dépôts GitHub. »** Essai « l'objet, puis l'appli qui le vend » en cours. Rangé dans : `2-dossiers/motion-collage.md`.

- **Film produit 3D v2 : « Retire la figurine là. »** Il garde la tablette et le PC, mais pas le personnage. Retenu :
  - pas de personnage dans ce film ;
  - avant de construire un personnage, proposer d'abord une image fixe (interprétation) ;
  - le code reste disponible (`FIG=1`), au cas où.
  - Rangé dans : `2-dossiers/motion-produit3d.md`.

## 2026-12-04

- **Film produit 3D, version longue v1 : « C'est bien fait et tout. »** Deux ajouts demandés :
  1. « En plus du téléphone, rajouter une tablette et un PC. » Les écrans peuvent montrer l'appli, mais ce n'est pas obligatoire (« ce que je dis, c'est déjà bon »).
  2. Un personnage façon figurine, d'après une illustration qu'il envoie : un jeune à la coupe afro, vu de dos, au trait noir sur fond crème. Il le veut « bien sapé, à la manière d'un jeune, tout carré », avec un baggy jean noir et un polo de la couleur de l'image (crème, mesuré à #F6EFDF). Il marche normalement, puis prend la pose à côté du téléphone et regarde la caméra. Il est plus petit que le téléphone.
  - Retenu : la version longue est validée sur le fond. Un personnage peut porter la marque si c'est un jouet ou une figurine, pas un humain photoréaliste (interprétation).
  - Rangé dans : `2-dossiers/motion-produit3d.md`.

- **Film produit 3D, essai 2 : « Ok, c'est bien, mais la vidéo est trop courte. Si tu pouvais rajouter d'autres histoires. »** Et pour le dernier plan (logo PitUp, badges App Store et Play Store) : « il faudrait qu'il quitte le haut vers le centre pour se centraliser ». Retenu :
  - l'essai 2 est validé sur le fond (ses articles en relief, les colis, le logo entier) ;
  - il faut une version plus longue, avec plusieurs petites histoires ;
  - le bloc de fin part du haut et glisse jusqu'au centre de l'écran.
  - Rangé dans : `2-dossiers/motion-produit3d.md`.

- **Film produit 3D, essai 1 : « C'est plutôt beau. »** Quatre demandes :
  1. « Quand on monte le PitUp et tout, et qu'il tourne, il faudrait qu'on le voie entièrement. » Dans le plan macro, le logo était coupé : il doit rester entier pendant qu'il tourne.
  2. « On ne retourne pas seulement sur les mêmes accessoires que l'on a vus sur l'autre vidéo. Je t'avais envoyé moi-même des photos d'accessoires. » Utiliser ses photos (`scratchpad/work/s7/cut/g_*.png`), pas le maillot, le parfum et les lunettes de la v7.
  3. « Quand tu prends un vêtement, c'est mieux de le rendre le plus réaliste possible, pas juste comme une plaque 2D. » Un vêtement doit avoir du volume.
  4. « Les bulles blanches et bleues, c'est intéressant, mais qu'est-ce que ça veut dire ? Rien ne doit être laissé au hasard, rien du tout. »
  - Retenu (règle) : chaque élément à l'écran doit avoir un sens qu'on peut dire en une phrase ; pas de décor gratuit.
  - Retenu (règle) : ne pas réutiliser les articles d'une vidéo dans la suivante.
  - Rangé dans : `2-dossiers/motion-produit3d.md`, `1-essentiel/regles.md`.

- **Motion « Le problème d'abord » v1 : « C'est plutôt bof ta vidéo. »** Il envoie en référence une pub 3D de 20 s faite avec « Blender + Claude code » : une canette « ÉCLAT » photoréaliste. Elle montre un gros plan macro sur le liquide, puis le titre « L'ÉNERGIE QUI ÉCLATE. », puis des fruits qui volent autour de la canette devant une mer floue avec des palmiers, et finit sur « RÉVEILLE TON ÉCLAT. ». Pas de voix, seulement de la musique. Il envoie aussi un lien Instagram (`instagram.com/share/_rHay1lls`), non lisible ici, probablement la même vidéo. Retenu :
  - la typographie seule sur fond blanc paraît « bof » à côté d'un vrai rendu produit (interprétation) ;
  - le niveau attendu : un objet héros en 3D photoréaliste, de la matière, de la lumière, de la profondeur de champ, une caméra qui bouge comme au cinéma ;
  - ce n'est pas la « 3D à fond » refusée le 3 déc. (une pièce et un bureau, des objets qui sortent d'un écran), mais un film produit (interprétation).
  - Fait : un essai de 7,6 s en vraie 3D (Blender) dans cet esprit, avec le téléphone et les vrais articles.
  - Rangé dans : `2-dossiers/motion-produit3d.md`.

- **Après les carrousels 3:4 : « Okay. On rentre dans les motions. »** Aucune remarque sur les carrousels (interprétation : acceptés). Choix de la motion suivante : piste E, « Le problème d'abord ».
  - Rangé dans : `2-dossiers/motion-probleme.md`.

- **Sur les carrousels 4:3 : « Le 4/3 ne passe pas très bien… c'est assez long en largeur… j'aurais aimé que ça prenne toute la hauteur du téléphone. »** Retenu : pour Instagram, carrousels en 3:4 portrait (1080 × 1440), le plus haut accepté ; à publier depuis l'appli Instagram (les outils de programmation passent par l'API, limitée au 4:5).
  - Rangé dans : `2-dossiers/carrousel-acheteurs.md`, `1-essentiel/regles.md`.

- **Après le premier carrousel : « Il m'en faut même 5. »** Retenu : 5 carrousels acheteurs, chacun avec un angle différent (récit, boutiques, tenue, fierté, mode d'emploi) plutôt que 5 fois le même message (interprétation, appuyée sur la règle de la plus-value du 2 déc.).
  - Rangé dans : `2-dossiers/carrousel-acheteurs.md`.

- **Après la validation de la v7 : « Avant de passer à un autre motion, il me faut des carrousels. »** Choix : acheteurs, même message que la vidéo ; un seul, en 4:3 paysage. Retenu : un carrousel reprend le récit validé de la vidéo, une idée par diapositive, sans le chiffre « +100 boutiques » (réservé aux vendeurs).
  - Rangé dans : `2-dossiers/carrousel-acheteurs.md`.

- **Sur la v7 (musique plus présente) : « C'est bon. »** Validation : la Motion Pro v7 (accroche Chine, Dubaï, Tanzanie, pont, musique à 11–15 dB sous la voix) est la version retenue. Le niveau de musique devient la référence.
  - Rangé dans : `2-dossiers/studio-contenu.md`, `2-dossiers/motion-pro.md`.

- **Après la v6 : « La musique en fond ne s'écoute pas très bien. Ça donne une certaine morosité à la vidéo. Tout est bon, mais il faudrait qu'on écoute un peu plus la musique en fond. »** Retenu :
  - sous la voix, la musique était trop basse : 19 à 30 dB sous la voix (mesure pleine bande), presque inaudible ;
  - nouveau réglage : environ 10 à 15 dB sous la voix (`MM_DEPTH=-12`, `MM_RIDEMAX=10` pour que le début calme de l'instrumental remonte), et −4 dB de plus sous la dernière phrase (`MM_LAST_DB=-4`) pour que l'appel à l'action reste net ;
  - contrôle : chaque phrase transcrite à part, dans le mixage et dans la voix seule, doit donner le même texte.
  - Rangé dans : `1-essentiel/regles.md` (Son), `2-dossiers/studio-contenu.md`.

- **Après la v5 (Chine, Dubaï, Tanzanie) : « Il manque un petit pont entre aujourd'hui, tous ces articles sont sur les boutiques d'ici [...] entre ça et la phrase d'introduction. Il manque un pont. »** Retenu :
  - changer l'accroche casse l'enchaînement : « Aujourd'hui, ces boutiques… » renvoyait à « une boutique d'ici » de l'ancienne accroche ; après la liste des articles, plus rien ne présente les boutiques ;
  - (interprétation) pont ajouté après la liste : « Tout ça, tu le trouves dans les boutiques d'ici. », avec les logos des vraies boutiques ;
  - leçon : quand on remplace une phrase, relire la suivante (pronoms, « ces », « elle ») pour vérifier qu'elle renvoie encore à quelque chose.
  - Rangé dans : `2-dossiers/studio-contenu.md`.

- **Après les accroches v4 A et B : « au lieu de commander à Dubaï seulement, parle aussi de Chine, de Tanzanie et tout. »** Retenu :
  - l'accroche A (« Pas besoin de commander à… ») lui parle ; il veut qu'elle couvre toutes les filières d'achat à l'étranger que ses clients connaissent, pas une seule ville ;
  - (interprétation) l'ordre et les noms : Chine, Dubaï, Tanzanie, chacun barré quand il est dit ; « et tout » = d'autres pays possibles, à lui de les nommer s'il en veut d'autres.
  - Rangé dans : `2-dossiers/studio-contenu.md`.

- **Après la Motion Pro v2 : une recommandation collée pour 6 dépôts (vyralcontent, yaxeen, Ootto-AI, Nocyl, marcosmodly, rediumvex) organisés en « Content Intelligence Studio », sans « une compétence géante », en vérifiant les doublons.** Retenu :
  - une compétence chef d'orchestre (`pitup-studio`) qui renvoie aux autres, étape par étape ; les règles PitUp passent avant les conseils génériques (prix, urgence, listes à l'écran) ;
  - doublons : une seule installation par rôle ; `short-form-video` de marcosmodly écarté, le `viral-hooks` de rediumvex renommé `hook-formulas` ;
  - (interprétation) l'amélioration continue n'est réelle qu'avec ses statistiques ; je les lui demanderai après chaque publication.
  - Rangé dans : `2-dossiers/studio-contenu.md`, `.claude/skills/pitup-studio/`, `3-atelier/installer.sh` (module `contenu`).

- **Après la Motion Pro v2 : « Ajoute aussi les 3 packs iart : pubs, e-commerce, TikTok. Ajoute ceux de Remotion comme pour un individu. Utilise toutes ces compétences, skills et leçons de manière optimale. » Puis : « quand il fallait énumérer certaines choses […] tu utilises un point bleu, tu les mets dans une petite carte […] C'est ça qui rend ce côté générique IA que je ne veux pas. »** Retenu :
  - Remotion : il décide d'en installer les compétences sous la licence gratuite « individu ». J'ai signalé une fois que PitUp compte une dizaine de salariés (licence entreprise prévue par Remotion) ; c'est sa décision, je ne la répète pas ;
  - avant chaque vidéo, choisir les compétences qui servent (liste dans `2-dossiers/atelier-video.md`) et appliquer les leçons de `1-essentiel/` ;
  - (interprétation) le point bleu en carte vise la vidéo : cartes produits, « Nouvelle commande » à point bleu, carte de livraison. Interdit ajouté dans `regles.md` (Image). Je limite aussi les listes à puces dans mes réponses.
  - Rangé dans : `1-essentiel/regles.md`, `2-dossiers/atelier-video.md`, `2-dossiers/motion-pro.md`.

- **Après la Motion Pro v1 : « Vérifier les prononciations de mots : chaque,... Si possible reprenons » et 6 nouveaux dépôts à ajouter.** Retenu :
  - whisper ne suffit pas pour contrôler une prononciation : il corrige vers le mot attendu (« Chaque » transcrit juste alors qu'on entend « cha-keu »). Contrôler chaque prise aux phonèmes (`phones.py`), mot par mot, avant de livrer ;
  - (interprétation) « reprenons » : refaire seulement les phrases fautives, avec la même voix et le même débit, puis remonter la vidéo ;
  - dépôts : même méthode d'audit que le 3 déc. (lecture, licence, sécurité, installation choisie).
  - Rangé dans : `2-dossiers/voix-off.md`, `2-dossiers/motion-pro.md`, `2-dossiers/atelier-video.md` (3e lot).

- **Après la Motion 3D v2 : « Bon, un autre style de motion avec la même voix et tout. Pas comme ça. Pas 3D, 3D, 3D, 3D à fond. Hein. Non. Un motion juste pro. »** Retenu :
  - la 3D « à fond » (pièce, bureau, objets qui sortent de l'écran) n'est pas la direction par défaut ; il ne l'a pas validée pour la v2 ;
  - même voix (v9, `audio/s7/voice.json`), autre style : un motion « pro », sobre (interprétation : typographie propre calée sur la voix, vrais écrans, mouvements doux, pas de décor 3D) ;
  - (interprétation) le téléphone `phone()` reste admis, juste incliné, sans scène autour.
  - Rangé dans : `2-dossiers/motion-pro.md`.

## 2026-12-03

- **Retours du soir sur le son, son PC et le téléphone.** Ce qu'il a dit (au plus près) : packs de bruitage « si tu peux arriver à les reproduire, tant mieux, mais si tu n'y arrives pas, laisse tomber » ; clé Freesound « sers-t'en, c'est gratuit, ils autorisent » ; grosse bibliothèque : il va me connecter à son PC pour y télécharger les gros fichiers, « ça viendra pour après » ; il a 3 ou 4 vidéos tournées en studio (400 Mo à 1 Go) que son PC (6 Go de RAM) n'arrive pas à ouvrir ; synthétiseur « ça peut toujours servir » ; téléphone : « comme quand on les mettait avant en 3D, pas celui qui a une forme comme carré ». Retenu :
  - une prudence sur une licence se signale une fois, puis c'est lui qui décide ; ne pas répéter le refus ;
  - j'avais déjà la règle « ne jamais réécrire un téléphone » et je l'ai enfreinte dans la Motion 3D v1 (modèle three.js) : relire `regles.md` (Image) avant toute scène 3D ;
  - ses vidéos de studio sont des fichiers de tiers : jamais dans le dépôt.
  - Rangé dans : `1-essentiel/regles.md` (Son, Image), `2-dossiers/atelier-son.md`.

- **Réponses : PitUp a « une dizaine » de salariés ; After Effects « non non » ; « Quelles pistes ? » ; « Position pour le son ? »** Retenu :
  - plus de 3 salariés : Remotion demande une licence entreprise payante. On ne rend pas avec Remotion ; HyperFrames reste le moteur (ses compétences restent lisibles pour leurs règles de métier) ;
  - pas d'After Effects : la compétence `after-effects` reste non installée ;
  - il ne se souvenait plus des pistes : les redonner en une ligne chacune, sans renvoyer à un fichier ;
  - il attend mon avis sur le son, pas une liste de questions : donner une recommandation pour chaque point en suspens.
  - Rangé dans : `2-dossiers/atelier-video.md` (décision Remotion), `pitup-motion`.

- **Il colle un plan complet « Architecture de production Motion Design » (rédigé pour Windows), avec dépôts, prompt maître et ordre de déploiement.** Retenu :
  - (interprétation) il veut que l'environnement soit monté selon ce plan ; je l'applique dans le conteneur et je dis ce que je n'applique pas et pourquoi (licence absente, outil graphique, Windows) ;
  - ses exigences de méthode : analyser avant de coder, séparer l'observé du supposé, direction artistique avant la construction, prévisualiser puis corriger avant de livrer, garder les sources, documenter les licences, « ne livre pas une production médiocre sous prétexte que le code fonctionne » ;
  - il veut une bibliothèque qui grandit d'un projet à l'autre (styles validés, composants, retours).
  - Rangé dans : compétence `pitup-motion`, `2-dossiers/atelier-video.md` (2e lot), `3-atelier/installer.sh`.

- **7 dépôts vidéo envoyés (Blender, three.js, Remotion, GSAP, claude-remotion-skill, iart-ai motion-design-skills, HyperFrames), et sur le son : « Pour ce qui est du son, je te reviens. Parce que je ne sais même pas comment tu as installé l'histoire en partie. »** Retenu :
  - (interprétation) même travail que pour le son : audit, installation sans rien retirer, test réel de chaque outil, architecture ;
  - il n'a pas compris l'installation « en partie » du son : expliquer sans jargon ce qui est installé, ce qui ne l'est pas et pourquoi, à chaque installation partielle ;
  - les réponses sur le son (licence de ses packs, FSD50K, clé Freesound) sont en attente : ne pas relancer avant son retour.
  - Rangé dans : `2-dossiers/atelier-video.md`, `3-atelier/installer.sh` (module `video`), `3-atelier/outils.md`.

- **Mission « amélioration du système de production audio »** (4 dépôts envoyés). Il demande : analyser chaque son de référence (durée, intensité, enveloppe, spectre, couches, enregistré ou synthétique, calage), chercher d'abord un enregistrement à licence connue, sinon synthétiser ou mélanger, faire plusieurs variantes, contrôler avec earshot et les mesures, documenter licences et crédits, « jamais un son dont les conditions d'utilisation sont inconnues pour un projet commercial », « ne réinvente pas les fonctionnalités déjà disponibles ». Retenu :
  - c'est une nouvelle règle de provenance, qui passe avant « aucun bruitage de banque » (26 nov.) ;
  - (constaté) `real-sound`, déjà installée, faisait déjà l'essentiel et je ne l'utilisais pas : toujours relire les compétences installées avant de bricoler un script ;
  - (constaté) ses packs TikTok/Instagram n'ont pas de licence connue : à lui demander.
  - Rangé dans : `1-essentiel/regles.md` (son), `2-dossiers/atelier-son.md`, compétence `pitup-son`, `3-atelier/outils.md`.

- **Précision sur Motion 3D v1 : « Il y avait cette manière de faire par rapport à la 3D. Mais il y avait d'autres pistes que tu ne les avais pas proposées. Tu m'as juste dit, je peux d'abord essayer avec la 3D. […] je t'ai donné beaucoup de pistes pour que tu puisses faire monter plusieurs vidéos. »** Retenu :
  - ses lots de références sont une réserve de **plusieurs vidéos**, pas une seule direction à corriger. Après un lot, proposer plusieurs pistes distinctes (une par famille de références) et en monter plusieurs ;
  - ne pas réduire la réponse à la dernière idée qu'il a validée (la 3D) ;
  - (interprétation) le meilleur format : un court essai par piste, livrés ensemble, puis la vidéo complète pour celles qu'il choisit.
  - Rangé dans : `2-dossiers/pistes-video.md` (le menu des pistes).

- **Accroche 3D validée : « Ok, fais la vidéo complète dans cette scène. »** Retenu : la vraie 3D (pièce, écran, objets qui sortent de l'écran, caméra à la main) est la direction qu'il accepte après les refus v7-v9. Garder une seule scène continue, un son entier par action. Fait : `PitUp-Motion-3D-v1.mp4`. Rangé dans `2-dossiers/motion-saas.md` (Motion 3D v1).

- **Après l'analyse du lot ig03b, il demande : « Essaye d'abord de faire en 3D toi-même pour voir ce que ça va donner. »** Retenu : il préfère voir un essai concret plutôt que de répondre à une question (filmer son écran). Fait : une accroche de 5,6 s en vraie 3D (three.js), en attente de son avis. Rangé dans `2-dossiers/motion-saas.md` (accroche 3D) et `3-atelier/outils.md`.

- **Motion SaaS v9 refusée : « tu m'as reproduit la même chose au niveau du bruitage […] l'animation, le truc n'était pas très ouf […] c'est bas de gamme. Tu n'as pas répondu au résultat que je voulais. »** Il renvoie 4 reels Instagram (lot `ig03b`) et demande de regarder : l'entrée en matière, la présentation des choses, les hooks visuels, le mouvement, et « chaque bruitage. Pas des bruitages que tu fabriques […] qui tape et qui casse dans l'oreille, mais des bons sons qui apparaissent au bon moment pour représenter les bonnes choses ». Retenu :
  - le problème n'est pas que le son : toute la mise en scène est jugée bas de gamme. Corriger le mixage ne suffit pas, il faut changer la manière de présenter ;
  - un bruitage représente une chose précise à l'écran (son de l'objet ou du geste), il n'est pas un « clic » posé sur un minutage ;
  - (interprétation) mes sons « typing / UI Pop » en boucle sur chaque produit et chaque ligne restent des sons d'interface répétés : c'est ce qu'il entend comme « qui tape et qui casse l'oreille ».
  - Rangé dans : `2-dossiers/references-motion.md` (lot ig03b), `2-dossiers/motion-saas.md`.

- **Motion SaaS v8 refusée : « Tu n'as pas reproduit fidèlement des sons. C'est vraiment autre chose. […] Ne parle même pas de 0 erreur. […] Utilise Earshot pour écouter les sons. »** Retenu :
  - cause mesurée : la couche de bruitages était 6 à 7 dB sous le mixage, masquée par le beat ; le typing était coupé en bouts de 90 ms et l'UI Pop raccourci avec un fondu. Ce n'était donc plus le même son ;
  - règle : poser le son **entier et non retouché** (gain pur seulement), et baisser la musique sous chaque bruitage (9 dB) ;
  - un son clairsemé (clics de clavier) normalisé au pic reste trop faible : régler son gain à part et vérifier **clic par clic** qu'il dépasse voix + musique ;
  - vérifier à l'oreille d'earshot l'extrait du **fichier livré**, comparé à l'original seul, avant de livrer ; ne jamais présenter « 0 erreur » (contrôle de charte) comme une preuve de qualité du son ;
  - (interprétation) « retire les sons de chaque musique, à chaque partie » peut vouloir dire « prends-les tels quels dans tes vidéos » ou « enlève-les » : la v9 est livrée avec et sans bruitage.
  - Rangé dans : `2-dossiers/motion-saas.md` (v9), `1-essentiel/regles.md`.

- **Motion SaaS v7 refusée sur le son : « Tu m'as mis des bruits de marteau, des bruits bizarres […] Le bruitage est fake. Tu l'as très mal réalisé. »** Puis il envoie 4 vidéos et 3 liens TikTok de banques de sons (« SFX pack », « SFX breakdown » : UI Pop, Toggle, typing, Digital Click, Glass Shine, Whoosh…). Retenu :
  - mes extraits de la v7 venaient d'une vidéo finie sur une musique « glitch hop / percussions orchestrales » : j'ai découpé des coups de la musique, pas des bruitages. D'où le « marteau » ;
  - j'ai livré avec mes numéros par défaut sans attendre son choix sur la planche : erreur ;
  - la bonne source : ses banques, où chaque son est joué seul sur un silence total et nommé à l'écran. Pour l'écriture : le son « typing » découpé touche par touche ; pour la goutte : « UI Pop » (une bulle qui éclate).
  Rangé : `regles.md` (Son), `3-atelier/outils.md`, `2-dossiers/motion-saas.md`.
- **« Les photos, utilise celles que j'ai envoyées et implémente certaines du répertoire (tendance jeune). »** Retenu : pour l'accroche de la v7, ses photos de goût passent avant le catalogue ; on y ajoute quelques articles du catalogue pi-tup.com au style jeune (Shox, Balenciaga, Samba…). C'est son choix explicite : exception à la règle « vrais produits de vraies boutiques » pour les images d'ambiance de l'accroche, pas pour les produits présentés avec le nom d'une boutique. Ses photos restent hors dépôt. Rangé : `2-dossiers/images-et-plans.md`.
- **Il envoie 17 photos de goût et 4 vidéos « les bruitages d'ici ».** Retenu : sa palette n'est pas seulement noir-gris-blanc, elle inclut les tons terre (beige, brun, kaki, blé) ; produit seul, photo nette, fond sobre. Pour le son, il répond à ma question en montrant des exemples : je lui renvoie une planche numérotée pour qu'il choisisse à l'oreille, puisque je ne peux pas écouter. Rangé : `2-dossiers/images-et-plans.md`, `3-atelier/outils.md`.
- **Motion SaaS v6 : « quelques petites erreurs de prononciation au début et de fluidité […] la phrase que tu as ajoutée au début part un peu plus rapidement que les autres. » « Certains bruitages, je vois pas pourquoi tu les as mis à ces temps-là […] c'est même pas des bruitages impactants, c'est des bruitages qui servent à rien. Quand il y a des histoires qui s'écrivent, mets un bruitage de texte. On appelle ça le bruitage writing. […] Plusieurs éléments qui arrivent : […] on dirait des sons de gouttes d'eau […] ça sonne hyper bien. Et il n'y avait pas de superflu. Ils mettent pas non plus partout. » « Des articles trop excentrés avec des couleurs bizarres, c'est pas flatteur. […] Un truc très sophistiqué, des baskets clean, propres, des couleurs autour du noir, gris et blanc. Pas non plus que des baskets blanches. » Il envoie des photos.** Retenu :
  - une phrase de voix générée à part n'a pas le même débit que les autres : générer toutes les phrases d'une pub dans le même lot, ou caler le débit (syllabes/s) de la nouvelle phrase sur celui des autres, et réécouter la jonction ;
  - le bruitage suit ce que montre l'image : texte qui s'écrit → « writing » ; éléments qui arrivent → petites gouttes/bulles. Mes 2 whoosh + 1 impact ne suivaient aucun geste visible ;
  - ma règle du 3 déc. « jamais de son pris dans un passage de frappe » était trop large : ce qu'il refusait, ce sont les bruits de plateforme, pas les sons de frappe calés sur un texte qui s'écrit (corrigée dans `regles.md`) ;
  - produits de l'accroche : Jordan bleue, maillot du Barça, Foamposite = trop voyants. Son goût : sneakers propres et sobres, noir, gris, blanc (pas seulement blanc), rendu sophistiqué. Attendre ses photos.
  Rangé : `regles.md` (Son), `2-dossiers/images-et-plans.md`, `2-dossiers/motion-saas.md`.
- **Motion SaaS v6 livrée (en attente de son avis).** Réponse au refus de la v5 : accroche « À Lubumbashi, tout ce que tu cherches, une boutique d'ici l'a déjà » (variante de sa vidéo à 10K vues), 6 vrais articles qui foncent vers la caméra dès la 1re image, musique dès la 1re image, 3 bruitages seulement (2 whoosh, 1 impact) tirés de ses motions r4 et r5, loin de la 1re seconde. (interprétation) Variante plutôt que copie exacte de sa phrase, pour ne pas reposter la même accroche. Rangé : `2-dossiers/motion-saas.md`.
- **Motion SaaS v5 refusé sur le son et l'accroche : « Les bruitages que tu as utilisés, ce n'est pas bon du tout, pas bon du tout, pas bon du tout. Tu as pris les parties liées au petit bruit là de TikTok, de chaque vidéo TikTok. Et tu as pris certains trucs bizarres alors que j'ai envoyé beaucoup de motion. Moi, je voulais juste récupérer et utiliser sagement et utilement leur bruitage à des moments clés. La phrase du début n'est pas une belle phrase, c'est pas un bon hook. […] La vidéo que l'on avait postée, « À Lubumbashi, tu peux trouver tout ce que tu veux » : ça avait matché, plus de 10K vues et presque 850 likes. Maintenant, rien. »** Retenu :
  - j'ai pris les sons d'ouverture des reels (pops et clics de l'intro de r07, les premières 0,1 s) : ce sont les petits bruits de plateforme, pas du sound design. Jamais de son pris dans la première seconde d'un reel ni dans un passage « interface qui tape » ;
  - il a envoyé beaucoup de motions : chercher les bruitages dans **toutes** ses références de motion design, garder les plus propres (whoosh, impact, montée) et les poser **seulement aux moments clés** (3 ou 4), pas 10 ;
  - « Derrière chaque logo, quelqu'un d'ici » n'accroche pas. Une accroche qui marche chez lui : elle nomme **Lubumbashi** et fait une **promesse concrète au spectateur** (« tu peux trouver tout ce que tu veux »). Une phrase poétique ou abstraite ne retient personne ;
  - son repère de résultat : 10K vues / 850 likes. Il juge une vidéo sur ce qu'elle fera en ligne, pas seulement sur sa beauté.
  Rangé : `regles.md` (Son, Structure d'une pub), `2-dossiers/motion-saas.md`.
- **Motion SaaS v4 : « Pour la vidéo je te mets un 6/10, tu peux faire encore mieux que les autres et jouer sur le son (effets sonores) et des animations plus sophistiquées. »** Il envoie 11 reels Instagram avec ce message. Retenu :
  - l'angle « boutiques d'ici » passe (pas de refus du fond) ; le manque est dans la **finition** : le son et la richesse des animations ;
  - il **veut des effets sonores**. Ce n'est pas contradictoire avec le refus de la v2 (« bruitages dégueulasses ») : la v2 collait des touches de clavier et des pops sur chaque lettre. Il veut un sound design de qualité, des sons qui donnent du poids aux gestes (interprétation, à vérifier sur les références) ;
  - « mieux que les autres » : la barre est de dépasser toutes nos vidéos précédentes, pas de corriger la dernière.
  Fait : analyse des 11 reels (son : silence puis chute de la musique, riser, sub, clics seulement sur les gestes) ; v5 livrée avec 10 bruitages tirés de ses références, chacun sur un geste, la musique qui tombe sur « d'ici », caméra 3D sur le mur, logos en orbite, maillot qui sort de l'écran. La règle « au plus un bruitage » (2 déc.) est assouplie par sa demande : plusieurs sons, mais toujours un par geste, jamais un par lettre (interprétation, à confirmer par son retour).
  Rangé : `2-dossiers/motion-saas.md`, `2-dossiers/references-motion.md`, `3-atelier/outils.md`.

## 2026-12-02

- **« Ok »** à la proposition « les boutiques d'ici en vedette ». Il n'a pas donné les quartiers. Retenu (interprétation) : un « Ok » vaut feu vert sur l'angle ; une donnée demandée mais pas fournie se remplace par ce qui est vérifiable, et je le dis à la livraison. Livré : motion SaaS v4. Rangé : `2-dossiers/motion-saas.md`.
- **Motion SaaS v3 refusé : « Je vois pas la plus value de la vidéo franchement. Le téléphone doit toujours être en 3D et pas juste une plaque. »**
  - Téléphone : la règle existait depuis le 17 nov. (`regles.md`), je ne l'ai pas appliquée. J'ai réécrit un téléphone allégé (9 couches, sans boutons, sans rotation) au lieu de reprendre `phone()` de `build_launch3.py`. Retenu : avant chaque rendu, relire la section Motion de `regles.md` et cocher chaque règle.
  - Plus-value (interprétation, à confirmer) : la v3 redit « tu commandes, on te livre, tu paies à la livraison », déjà dit dans au moins 5 vidéos (motion acheteurs, présentateur, SaaS v1, v2, film fierté). Elle n'apporte ni information nouvelle ni l'émotion qu'il a fixée le 28 nov. (fierté congolaise, technologie d'ici, côté pratique). J'ai corrigé la forme (mouvement, son) sans me demander ce que la vidéo apportait de neuf. Retenu : avant d'écrire, dire en une phrase ce que cette vidéo apporte que les précédentes n'apportaient pas.
  Rangé : `regles.md`, `2-dossiers/motion-saas.md`, `fondateur.md`.
- **« Avec sa voix. Raindance. »** Réponse courte à mes deux questions : la voix de la sœur et la même musique, même après 5 usages. Retenu (interprétation) : quand il choisit lui-même la musique, elle passe avant la règle « changer de musique d'une vidéo à l'autre ». Livré : motion SaaS v3 (vraie carte OSM comme fil, vrais logos, vrais produits, aucun bruitage). Rangé : `2-dossiers/motion-saas.md`.
- **« Pas seulement elles mais toutes »** : analyser toutes les vidéos qu'il a envoyées, pas seulement les 7 du jour. Fait sur 56 vidéos dédoublonnées (références, cours, stratégie, nos vidéos qu'il garde). Retenu : le vrai d'abord, la typographie comme vedette, deux régimes de mouvement jamais mélangés, matière et lumière, musique et voix avec du relief (bruitages rares), récit « problème → marque → un parcours ». Retenu sur sa façon de demander : « toutes » veut dire tout l'historique, pas le dernier lot. Rangé : `2-dossiers/references-motion.md` (synthèse croisée), `regles.md` (mouvement, mix).
- **Motion SaaS v2 refusé : « C'est trop mécanique et IA. C'est quoi cette carte 💔. Le son des animations et bruitages vraiment c'est dégueulasse. »** Il renvoie 7 vidéos (nos motions « point », « glass », « survol » et « congolais » v2 avec voix, et trois animations de logo en métal liquide) et demande d'analyser ce qui revient : son, animations, fluidité, qualité, pertinence publicitaire. Retenu tout de suite :
  - le plan de ville dessiné (rues grises, épingles, point qui marche) est refusé : jamais de carte schématique inventée ;
  - les bruitages de `sfx/ref28` (touche, pop) sur chaque lettre et chaque clic sont refusés ;
  - « mécanique » = mouvements au métronome, tout calé sur le temps, gestes d'interface répétés. L'analyse des 7 vidéos dira quoi faire à la place. Rangé : `2-dossiers/motion-saas.md`, `2-dossiers/references-motion.md`.
- **Il envoie « Raindance » (Dave & Tems), sans un mot**, juste après ma proposition « go pour la v2, ou envoie-moi un autre son ». Retenu (interprétation) : un fichier envoyé sans commentaire après une proposition = feu vert avec ce fichier. Il revient à Tems, et cette fois à la chanson chantée, pas à l'instrumental. Livré : motion SaaS v2. Rangé : `2-dossiers/motion-saas.md`.

## 2026-12-01

- **13 reels Instagram (30 nov.) et le dépôt GitHub `billion-context` (1er déc.), envoyés sans commentaire.** Retenu (interprétation) : il veille sur deux sujets, **le motion de produit** (Pulse, CarePath) et **les outils qui rendent Claude meilleur** (skills, mémoire, vidéo en code). Les analyser, trier ce qui sert PitUp, et dire franchement ce qui ne sert pas (`billion-context` : ne pas installer). Rangé : `2-dossiers/references-motion.md`.

## 2026-11-29

- **« Désolé, c'est peut-être moi qui comprends pas ce que veut dire ça. Mais moi, quand je parlais, c'était plus d'une vidéo de motion design. »** Pour lui, « un SaaS » voulait dire **une vidéo dans le style des pubs de SaaS** (interface animée, curseur, texte tapé, pastilles), pas un logiciel à vendre. Retenu : quand un mot technique peut désigner un style de vidéo, le lire d'abord comme un style de vidéo ; et poser la question avec cette option en premier. Livré : motion v1. Rangé : `2-dossiers/motion-saas.md`, `fondateur.md`.
- **Deux références envoyées sans commentaire** (intro de portfolio en motion « Claude & me », conseils de composition BD), juste après le prototype du SaaS. Retenu (interprétation) : elles nourrissent le SaaS motion et la composition des plans ; analyse et pistes rangées, en attente de son choix. Rangé : `2-dossiers/references-motion.md`.
- **« Je veux un SaaS. »** Précisé par ses réponses : SaaS de **vidéo de motion**, livrable « plan + prototype ». Retenu : il veut transformer notre savoir-faire motion en produit ; commencer par un prototype qui marche vraiment et un test de paiement auprès de commerçants avant de coder la suite. Rangé : `2-dossiers/saas-motion.md`.

## 2026-11-28

- **Voix v5 validée : « C'est bon. Maintenant on passe à la vidéo (comble avec des vidéos libres de droits pour les illustrations). »** Retenu : quand il valide le son, la vidéo se monte sur ce son sans le retoucher ; les plans libres de droits (Pexels) comblent ce qu'il n'a pas filmé, un plan par idée, jamais deux fois le même, jamais de fond sombre (même derrière le drapeau). Rangé : `2-dossiers/film-fierte.md`.
- **Ouverture, formulation exacte** : « Dis ceci : en Afrique, beaucoup pensent encore que la technologie n'est que pour les Blancs. » Retenu : quand il dicte une phrase, la reprendre mot pour mot. Rangé : `2-dossiers/film-fierte.md`.
- **Maquette v4 : la phrase d'ouverture.** « En Afrique, on dit souvent que la technologie vient des Blancs… Mais on ne doit pas dire "on dit souvent", on doit dire autre chose. » Retenu : l'ouverture parle de l'Afrique et nomme franchement le préjugé (« vient des Blancs »), sans la tournure « on dit souvent ». Choisi : « En Afrique, beaucoup pensent encore que la technologie vient des Blancs. » Rangé : `2-dossiers/film-fierte.md`.
- **Maquette sonore v3 : « La première phrase ne colle pas avec le ton qui a suivi, qui a fini par se poser et se naturaliser. Je parlais de dynamique, mais pas de pressé. » Et : « À la fin, fièrement lushois, fièrement congolais, PitUp, le commerce, simplement. Ça donnera encore mieux. »**
  Retenu :
  - le bon ton est celui du milieu de la v3 (environ 5 syllabes/s, naturel et posé) ; dynamique ne veut pas dire pressé ;
  - la première phrase doit avoir la même vitesse que la suite ;
  - la voix signe la fin avec « PitUp, le commerce, simplement. » (la signature de marque). C'est la seule phrase qui peut commencer par PitUp, à sa demande.
  Rangé : `regles.md`, `2-dossiers/voix-off.md`, `2-dossiers/film-fierte.md`.
- **Maquette sonore v2 : la voix.** « Certaines ponctuations ne sont pas respectées dans les débuts et les fins de phrases. Il y a certaines phrases qui sont très ralenties… Des fois un peu aléatoire, mais maîtrisé : on sait où ralentir ou accélérer pour donner un effet dynamique, fluide et surtout naturel… La voix ralentit un peu trop, j'ai l'impression qu'elle fait la fille douce. On doit garder cet effet naturel. »
  Mesure : 7,2 syllabes/s sur la 1re phrase, mais 3,9 à 4,5 sur « Et pourtant… », « Tu choisis… », « Et tu paies… », « Fièrement… ». Cause : ma consigne de style « voix posée, débit calme », et les points de suspension.
  Retenu :
  - consigne « voix naturelle, directe et dynamique, débit vif et régulier, bien articulée, avec le sourire » ;
  - pas de points de suspension dans le texte de la voix ;
  - une vitesse cible par phrase (5 à 8 syllabes/s, jamais en dessous de 5) ;
  - les variations sont voulues et placées, pas subies.
  Rangé : `2-dossiers/voix-off.md`, `regles.md`.
- **Maquette sonore du film « fierté » : « Le début, ça va, mais il y a un moment où on perd le fil… Comment est-ce qu'on est arrivé aux commandes ? Il faut un fil explicatif bien expliqué, pas tout d'un coup on arrive aux commandes. »**
  Retenu : chaque phrase doit amener la suivante. Entre « qui a fait PitUp » et « tu commandes », il faut dire ce qu'est PitUp (leur idée) et ce que ça change pour toi. Un texte de film est un récit enchaîné, pas une suite de slogans.
  Rangé : `regles.md`, `2-dossiers/film-fierte.md`.
- **Motion v4 : « C'est un peu un brouhaha, vraiment un brouhaha. Au niveau visuel, au niveau des sons. Tu vas placer des sons n'importe comment. »** Et : « Ce que je veux : un rendu professionnel, cohérence entre ce qui est montré et ce qui est dit… Tu montres une image floue, c'est pour dire quoi ? » Puis le but : susciter une émotion qui fait revenir (patriotisme congolais, soutien aux nouvelles technologies peu reconnues au pays, côté pratique de PitUp), pas convaincre.
  Diagnostic (mes motions du 27 et du 28 nov.) :
  - trop d'idées empruntées aux références empilées dans une seule vidéo (roue, notifications, mot barré, défilé, cartes, formes) ;
  - des bruitages sur presque chaque événement ;
  - des images choisies parce qu'elles étaient disponibles, pas parce qu'elles disaient la phrase ;
  - un texte d'argumentaire (problème, solution, appel) au lieu d'une émotion.
  Retenu :
  - une vidéo = une émotion et une idée ;
  - chaque plan illustre exactement la phrase dite ;
  - aucune image floue ;
  - très peu de sons, chacun justifié par un geste ;
  - l'émotion d'abord, PitUp ensuite.
  Rangé : `fondateur.md`, `regles.md`.
- **Motion v3 : « Déjà on dit : au Golf, au Bel-Air, à la Kenya. »** Retenu : à Lubumbashi, les quartiers se disent avec l'article (« au Golf », « au Bel-Air », « à la Kenya »). Jamais « à Golf », « à Kenya ». Les trois quartiers sont implicitement validés. Rangé : `regles.md`, `2-dossiers/motion-magazine.md`.
- **Motion v3 : « Pour la mise en illustration des images (manière de les présenter), tu peux faire plus pro, fluide et naturel. Et pas rempli de petites imperfections comme sur la dernière. »**
  Imperfections relevées image par image :
  - le haut des mots en attente dépassait du masque ;
  - un mot seul s'affichait décentré en attendant ses voisins ;
  - deux phrases se chevauchaient à deux hauteurs différentes ;
  - les images disparaissaient d'un coup ;
  - de petites photos glissées dans le texte ;
  - des photos de ville trop agrandies.
  Retenu :
  - une phrase entre d'un bloc (léger décalage entre les mots), sort en fondu avant l'arrivée de la suivante, toujours au même endroit ;
  - chaque image entre et sort en douceur, sans coupure brutale ;
  - pas de bricolage (petites photos dans le texte) ;
  - vérifier chaque transition image par image avant de livrer.
  Rangé : `regles.md`, `2-dossiers/motion-magazine.md`.

## 2026-11-27

- **Motion « solo » v1 : « Travaille encore un peu mieux le texte de la fille. Niveau effets sonores ??? »**
  Retenu :
  - le visuel passe (pas de critique) ; le texte doit mieux accrocher ;
  - un motion sans bruitages (seulement le déclic) lui paraît incomplet.
  Réponse :
  - accroche par une douleur concrète de Lubumbashi (soleil, embouteillages, boutique après boutique) ;
  - promesse « les boutiques viennent à toi » ;
  - énumération serrée ;
  - appel à l'action avec un bénéfice ;
  - bruitages tirés de ses références r2 et r5, chacun sur un moment précis.
  Rangé : `2-dossiers/motion-magazine.md`, `3-atelier/outils.md`.
- **Motion « duo » v1 : « C'est très nul visuellement parlant. On dirait que c'est un gosse qui l'a fait. C'est pas pro. Regarde ce que les autres font. »** Et : « On garde une seule voix, celle de la fille. Assure-toi de la fluidité du langage et de l'articulation (ponctuation au début et fin de phrase). »
  Diagnostic, en comparant avec ses références r2 et r5 :
  - mes écrans empilaient des phrases en petit (89 px sur 3 lignes) et une mosaïque de photos aux fonds mélangés ;
  - ses références montrent un seul élément fort : un ou deux mots très grands, remplacés sur place au rythme de la voix ;
  - elles ajoutent des détails éditoriaux discrets, des objets propres sur fond uni, et alternent crème et couleur.

  Retenu :
  - une seule voix, celle de la sœur ;
  - le texte se génère par blocs de deux phrases bien ponctuées, pour que l'intonation soit continue (pas de phrases collées bout à bout) ;
  - jamais de paragraphe à l'écran ;
  - les articles se montrent détourés.

  Rangé : `regles.md`, `2-dossiers/motion-magazine.md`.
- **Motion propre v2 (profondeur) : « C'est trop peu. »** Quatre demandes :
  - Exposer toute la palette d'articles qu'il a envoyés, « que on voit qu'il y a beaucoup ».
  - Faire entendre la voix de la fille, « peut-être même avec le garçon », en mixant les deux voix.
  - Ni fond sombre ni logo « comme en 3D » : « je préfère qu'il soit plat ou directement presque infusé dans le fond… pour que ça n'ait pas le rendu typique IA ».
  - Puiser dans ses références : effets de texte, animations, idées de hook visuel, copywriting qui fait rester, et leurs bruitages pour des passages précis.
  Retenu :
  - l'abondance se montre (beaucoup d'articles à l'écran), elle ne se dit pas ;
  - fond sombre, halo, faisceau et logo en relief = « rendu IA » ;
  - le logo reste plat et fait partie du fond ;
  - une vidéo PitUp a une voix (la sœur, avec le garçon en dialogue) ;
  - les bruitages pris dans ses propres références sont admis pour des moments précis.
  Rangé : `regles.md`, `2-dossiers/motion-magazine.md`.
- **Dépôts d'outils.** Il envoie 4 dépôts sans consigne, puis « Installé le 2 premier » (dicté). Ambigu (sa liste ou mon tableau) : j'ai installé les deux lectures (compétences ElevenLabs + cuelume, et p5.js ; video-shotcraft l'était déjà). Retenu : quand il envoie des dépôts, les étudier puis proposer ; quand sa réponse est ambiguë et que l'action est sans risque, faire les deux et le dire. Rangé : `3-atelier/outils.md`.
- **Précision.** « Non, juste p5.js et video-shotcraft. » Retenu : sur quatre dépôts envoyés, il ne garde que ceux que j'avais jugés utiles pour les vidéos ; ElevenLabs et cuelume désinstallés. Mieux valait poser une seule question que tout installer. Rangé : `3-atelier/outils.md`, `installer.sh`.
- **Motion propre v1 : « Certes mais c'est très plat. »** Il envoie 9 vidéos de référence. Retenu : propre ne veut pas dire plat ; il faut de la profondeur (à analyser dans ses références). Rangé : `2-dossiers/motion-magazine.md`.
- **Du magazine au motion propre.** Sur le magazine v2 : « au lieu de faire sortir ça en journal, tu peux le faire sortir en motion, animation de texte durant des apparitions… un truc propre seulement, un truc très propre. » Retenu : même contenu (fiches article PitUp, promesse), forme motion design épurée dans la DA claire. Rangé : `2-dossiers/motion-magazine.md`.
- **Magazine v1 : volume et fiches PitUp.** « Faut donner du volume au journal. Ressembler chaque page à une page ou fenêtre d'article PitUp. » Avec 11 nouvelles photos d'articles (pulls et polos maille Ralph Lauren, polos zippés, cardigans, New Balance 9060 et 1906R, mocassins daim et cuir, Timberland). Retenu : un magazine doit avoir de l'épaisseur (tranche, couverture rigide) ; une page produit = la fiche article de l'appli PitUp (même mise en page), sans prix. Rangé : `2-dossiers/motion-magazine.md`.
- **Phrase sous le logo plus grande.** « Augmente légèrement la police des petits textes qui s'affichent et qui changent… pour que le regard soit fixé sur eux. » Retenu : la phrase message se lit en premier après le logo ; 68 px (55 × 1,236) ajouté à la charte pour ce rôle. Rangé : `pitup/charte/charte.json`, `2-dossiers/motion-drench.md`.
- **Retour au collage décalé.** Sur la v5 : « Les plans vont s'afficher comme au tout début… tu en prenais deux, l'un du côté gauche, l'autre du côté droit et un peu décalé… tu prends juste deux plans, deux bons plans. » Retenu : pour l'intro ville, deux plans forts en collage décalé sur papier, plutôt qu'un triptyque plein cadre. Rangé : `2-dossiers/motion-drench.md`.
- **Intro trop terne (motion « drench » v4).** « La couleur des plans est devenue beaucoup trop terne. Moi, j'ai besoin de couleur… le color branding… pour que ce soit semblable à tout le reste de la vidéo… là ça forme… couleur dégradée, terne. » Et : « les trois plans doivent remplir l'image… PitUp doit être sur le plan central et le petit mot Lubumbashi doit rester au coin supérieur droit. » Retenu : « color branding » = harmoniser les plans entre eux en gardant des couleurs vives, jamais désaturer ; triptyque plein cadre, logo sur la bande du milieu, mention de lieu en haut à droite. Rangé : `regles.md`, `2-dossiers/motion-drench.md`.
- **Motion « drench » v3 : « tout le reste est parfait ».** Deux corrections : (1) le mot PitUp centré prend la place des articles : « tu peux bouger un peu le mot PitUp, le faire monter légèrement en haut pour que les autres puissent avoir assez d'espace » ; (2) l'intro Lubumbashi ne montre que ses plans filmés dans le taxi : « il faut des visuels… de loin, des bons visuels », repris de la pub « Rejoignez-nous » (v8 et v10, deux intros), « adapter le color branding pour que ce soit visuellement cohérent ». Retenu : logo plus haut, articles dégagés ; pour Lubumbashi, des plans larges nets, étalonnés comme le reste. Rangé : `2-dossiers/motion-drench.md`.
- **Choix des articles raté (motion « drench » v2).** « Le problème reste le choix des articles. » Il envoie 8 exemples : petites robes noires (épurées, fond uni), Air Max 95 grises et Corteiz, Adidas Samba, t-shirts unis oversize (noir, marron, beige, blanc), Rolex Day-Date cadran bleu glacier. Retenu : le goût visé = pièces simples, intemporelles et désirables, couleurs sobres (noir, blanc, gris, beige), photos propres sur fond uni ou matière ; pas d'articles voyants ni de photos de boutique encombrées (Foamposite violette, Shox, maillots, murs de chaussures). Rangé : `2-dossiers/motion-drench.md`, `2-dossiers/images-et-plans.md`.
- **Visuels = articles de l'appli.** Sur le motion « drench » v1 : « Pour les images et les visuels, prendre des images et des visuels qui sont sur l'application. Les chaussures, les maillots… Prends ce qui va faire ressortir ce côté premium, ce côté pro. Ce qui est beau et tendance chez les jeunes. » Retenu : les produits montrés viennent des fiches de pi-tup.com (vraies boutiques PitUp), choisis pour leur beauté et leur côté tendance (baskets, maillots…) ; pas les rushs flous du collaborateur. Rangé : `regles.md`, `2-dossiers/motion-drench.md`.
- **« C'est nul ce que tu as fait »** (motion p5 v1 et motion acheteurs v1). Il renvoie ses références (« drench », « I make things move », « important / pas important », affiches « Cafés de origem » et « Not all dreams », « Style viral étape par étape ») et 8 musiques. Diagnostic : mes motions = grands mots centrés sur fond uni + points ; aucune matière (papier, grain), aucune lumière ni ombre, aucune profondeur ni mouvement de caméra, aucun petit texte éditorial, aucune image. Retenu : le niveau attendu est celui de ses références, pas une présentation animée ; ne jamais livrer un motion « fond uni + texte centré ». Rangé : `2-dossiers/motion-p5.md`, `2-dossiers/motion-acheteurs.md`.

## 2026-11-26

- **Bruitages de banque refusés.** « Le bruitage que tu utilises, il est nul… ça donne IA. Tu utilises des sons de cloche… on en a déjà parlé. » Cause : les vrais sons tirés de ses références (perdus avec la réinitialisation) remplacés en silence par des sons Mixkit (souffle 1491, carillon 2573). Retenu : jamais de son de banque à la place des sons de ses références ; s'ils manquent, ne mettre aucun bruitage et le lui dire. Rangé : `regles.md`.
- **Pas deux fois le même geste.** « Au début… avec ses deux doigts, il augmente la taille du logo… et à la fin… on le voit faire un truc pareil, c'est pas bon. » Et : « les scènes où tu as essayé de combler avec des plans déjà utilisés, enlève-les. » Retenu : un geste fort (main sur l'objectif) une seule fois ; pour combler, montrer l'appli dans un téléphone ou le logo PitUp. Rangé : `regles.md`, `2-dossiers/presentateur-app.md`.
- **Sons de référence renvoyés.** Il renvoie le film de lancement v5, le motion « congolais » v3 et la référence « drench » (16 nov.) : « des bruitages qu'on avait déjà faits… pour un rendu professionnel ». Musique : « What Did I Miss? » (Drake), choisie parmi Tems et Drake. « Fais d'abord, on voit le rendu. » Retenu : les sons du film v5 sont faits par le code de `build_launch3.py` (coup sourd, déclic sec, glissé) + vrai clavier Mixkit 1387 ; c'est cette palette qu'il approuve, pas les sons de banque Mixkit (souffle, carillon). Rangé : `regles.md`, `2-dossiers/presentateur-app.md`.
- **Geste du logo mal compris.** « Là où ses deux doigts touchent l'écran et essaient d'agrandir. C'est là que le logo apparaît et agrandit. Moi j'ai dit ça, je n'ai pas dit ce que tu as fait. » J'avais pris la main qui couvre l'objectif. Retenu : relire le rush image par image pour trouver le geste décrit (pincement puis écartement, G1 23,8–24,05 s) avant d'interpréter. Rangé : `2-dossiers/presentateur-app.md`.
- **Sons du film v5 bannis.** « Il faut des clics, les clics caméra pour passage à un autre plan… ce que tu as mis là, le bruit là, c'est pas ça… je le bannis. » Retenu : déclic photo réel sur chaque changement de plan ; plus aucun son fabriqué par code. Rangé : `regles.md`.
- **Logo du geste : ralentir, centrer, suivre.** « Tu dois ralentir la vidéo… centrer le logo… il doit bien suivre la gestuelle des doigts. » Et : « les clics caméra, tu dois un peu les alterner, pas les mettre qui se suivent. » Retenu : un effet lié à un geste se cale image par image sur le geste (points relevés sur une grille), au ralenti si le geste est rapide ; déclic photo un changement de plan sur deux. Rangé : `regles.md`, `2-dossiers/presentateur-app.md`.
- **Le logo naît de l'écartement, pas avant.** « Il doit suivre l'agrandissement des mains, pas d'abord venir, il est petit quelque part… Quand les mains commencent à se séparer, le logo apparaît entre les deux doigts, il commence à grandir. » Retenu : un objet lié à un geste n'apparaît qu'au début du mouvement qui le crée ; sa taille suit l'écart des doigts ; il reste entre les bouts de doigts. Rangé : `regles.md`, `2-dossiers/presentateur-app.md`.

## 2026-11-25

- **Voix du présentateur ratée.** « La voix n'est pas identique… au timbre de sa voix. Ensuite, dans la prononciation de PitUp… il dit Pito… c'est bizarre… Tu as un peu raté. » Cause (interprétation) : consigne de style qui écrase le timbre + référence trop débruitée ; « PitUp » écrit tel quel est mal lu. Retenu : pour cloner une personne réelle, mode continuation (extrait + texte exact), pas de consigne de style, référence peu traitée, choix des prises par ressemblance mesurée à sa vraie voix ; écrire PitUp de façon à obtenir « pit-ap ». Rangé : `2-dossiers/presentateur-app.md`.
- **Inventaire.** « Pour les outils, ne vérifie pas simplement l'environnement cloud de Claude. Vérifie aussi le dépôt GitHub. » Retenu : avant de dire qu'il manque quelque chose, chercher dans le dépôt (`pitup/`, toutes les branches distantes) et dans le conteneur. Le 25 nov., j'avais déclaré perdus les logos de boutiques et les écrans de l'appli : les logos sont dans le dépôt et les écrans se refont depuis pi-tup.com. Rangé : `regles.md`, `3-atelier/outils.md`.
- **Voix du présentateur v2 : 64 %.** « Je dirais 64 %, [il] est plus énergique dans les débuts de phrases, et j'exige une plus grande fluidité et aisance dans l'articulation des mots (pas entrecouper beaucoup trop les syllabes). » Retenu : une ressemblance mesurée de 0,875 ne veut pas dire « c'est lui » à l'oreille ; viser l'attaque des phrases (énergie dès le premier mot) et le liant des syllabes. Rangé : `2-dossiers/presentateur-app.md`.

## 2026-11-19

- **Cadence de la voix.** « La première phrase… beaucoup trop aigu… Je ne demande pas de changer, je demande de régénérer la voix pour qu'elle suive la même cadence. » Retenu : contrôler hauteur et débit de chaque phrase par rapport au reste du film avant de livrer. Rangé : `2-dossiers/voix-off.md`.
- **Déclic, dosage, musique.** « Le son… caméra… on dirait le son d'une batterie » ; « tu n'es pas obligé de mettre le son à chaque switch… au premier… au quatrième… question de ne pas alourdir » ; « le flash ne doit pas se retrouver partout, et son son non plus » ; musique Central Cee : « elle n'est pas bonne, elle ne va pas avec le truc. Prends une chanson de Tems. » Retenu : effets rares et justes ; Tems pour ce type de vidéo. Rangé : `regles.md`.
- **Trop de sons.** « Tu es retourné dans tes travers, les sons préfabriqués… ça change le truc. » Il garde trois sons : les switches, le son du logo, la caméra qui prend la photo. Musique : « on garde une musique dans le même style, mais on peut changer » puisque la précédente a servi à la dernière vidéo. Retenu : peu de sons, bien choisis ; une musique nouvelle par vidéo. Rangé : `regles.md`.
- **Étalonnage.** « Le colorbranding doit être identique pour tous les rushs. » Retenu : chaque vidéo a un seul rendu de couleur, quels que soient les téléphones et la lumière des rushs. Rangé : `regles.md`.
- **Suivi d'étapes refusé.** « Les 4 étapes écrites en haut de l'écran font IA. » Retenu : pas d'interface de suivi plaquée sur une vidéo ; c'est la même famille que l'« effet liste ». Rangé : `regles.md`.
- **Sons et marque.** « Les sons de SFX que tu ajoutes… c'est tes sons… bas de gamme. Au lieu de t'appuyer sur les autres sons des autres vidéos… de récupérer leurs sons. » Et : « commander en ligne à Lubumbashi… comment il va savoir que c'est PitUp ? En regardant jusqu'à la fin… inclure durant la deuxième ou la troisième PitUp directement. » Retenu : bruitages réels tirés des références ; la marque nommée et visible dès le début. Rangé : `regles.md`.
- **Théorie de design.** Il envoie deux vidéos (échelle typographique au nombre d'or ; quatre styles d'affiche, règle 60-30-10) et une capture « 20 principes d'UX & d'animation ». Sans commentaire : à traiter comme support théorique, comme le 18 nov. Rangé : `3-atelier/outils.md`.
- **« Il manque quelque chose. »** Vidéo commande v2. J'ai proposé : dévoiler l'article du colis ouvert au début, ajouter un appel à l'action avant le logo, et plus tard un visage. Il a choisi « 1 et 2 ». Retenu : une vidéo qui installe une attente doit la récompenser ; une démonstration finit par une invitation claire. Rangé : `2-dossiers/commande-livraison.md`.
- **Ouverture de la vidéo commande.** « Au lieu de la première vidéo avec le sachet blanc qui gêne » (le pantalon dans un sachet plastique). Retenu : un plastique qui cache l'article gêne à l'image. Rangé : `2-dossiers/commande-livraison.md`.

## 2026-11-18

- **Supports théoriques.** Il envoie trois vidéos (stratégie de contenu, galerie d'effets, quatre transitions) : « Utilise-les comme support théorique. J'ai des rushs des vidéos de livraison aussi. » Retenu : des vidéos peuvent servir de cours (méthode, techniques), pas seulement de références visuelles. Rangé : `2-dossiers/commande-livraison.md`.

## 2026-11-17

- **Qui est concerné par chaque phrase.** Sur la phrase « +100 boutiques » : « si tu es en train de parler des boutiques, tu dis plus de 100 boutiques locales nous ont déjà rejoints. Et puis… "et tu payes à la livraison", c'est pour les acheteurs, c'est pas pour les vendeurs. » Retenu : ne jamais mettre dans la même phrase une idée pour les acheteurs et une idée pour les vendeurs ; chaque phrase va dans la partie de son public. Rangé : `regles.md`.
- **Phrase sans verbe.** Film de lancement v4 : « quand tu dis juste plus de 100 boutiques… on comprend pas… il n'y a pas de truc qui relie ou qui termine la phrase de 100 boutiques pour aller vers la phrase qui suit ». La phrase était « Plus de cent boutiques locales, et le paiement à la livraison. » Retenu : chaque phrase dite est complète (sujet + verbe) et ne colle pas deux idées ; un chiffre se dit avec ce qu'il signifie (« nous ont déjà rejoints »). Nouvelle phrase : « Plus de cent boutiques locales nous ont déjà rejoints. Et tu paies à la livraison. » Rangé : `regles.md`.
- **Film de lancement v3 : validé sur le fond.** « La voix très bien faite, très bien réalisée… Même la fluidité dans les textes, c'est vraiment carré. » Changements : musique « What Did I Miss? » de Drake **avec les paroles**, à bas volume pendant tout le film, et « à la fin, quand le son du logo apparaît, le volume réaugmente » ; la carte « Paiement à la livraison » faisait 3D comme l'ancien logo : « ça sort de la DA », la mettre en 2D. Retenu : tout élément graphique (logo, carte, bouton) reste à plat dans la DA ; la musique peut garder ses paroles si elle reste basse sous la voix. Rangé : `regles.md`, `2-dossiers/film-lancement.md`.
- **Film de lancement v2 → v3.** Demandes : musique « Visa » de Sam Recks ; « le logo de PitUp… mets-le en 2D et pas en 3D » ; « pour la vente de téléphone, il n'y a pas vraiment de boutique… ne parle pas de vente de téléphone », dire « des accessoires » et montrer la montre envoyée ; remplacer la paire de baskets par une des siennes ; « il faut détourer les articles… qu'ils se fondent facilement sur le fond blanc ». Règle pour tout : « quand tu fais un motion design et que tu dois introduire un téléphone, il doit être en 3D, comme un vrai téléphone, de manière réaliste ». Rangé : `regles.md`, `2-dossiers/film-lancement.md`.
- **Références = inspiration, pas copie.** Film de lancement v1 (ciel, nuages, cartes en verre) : « Franchement c'est pas vraiment ça. » « Moi je demande, c'est du motion design… tu n'étais pas obligé de mettre un fond avec les nuages… On a notre DA déjà. » « Je vais t'envoyer des vidéos… comme bases d'inspiration pour que toi, en fonction de ce qu'on a déjà fait, qui a marché… sortir de nouvelles idées qui sortent des sentiers battus. » Retenu : une référence donne des idées de mouvement et de rythme ; le décor, les couleurs et la typo restent ceux de PitUp. Rangé : `regles.md`, `fondateur.md`, `2-dossiers/film-lancement.md`.
- **Ce qui retient l'œil** (pourquoi le motion « congolais » marche) : « les effets de transition accordés avec le son et ce qui est montré… Un mot qui arrive, tu lis, ou bien deux, trois mots, tu lis, puis ça disparaît, un autre apparaît directement, il y a des mouvements, des animations, et les sons qui correspondent. » Retenu : 1 à 3 mots à l'écran à la fois, enchaînés sans temps mort, chaque entrée a son mouvement et son son. Rangé : `regles.md`.
- **Texte et son.** Sur le motion « congolais » : « en une fois quand le son est celui d'une caméra qui prend en photo, lettre après lettre quand c'est un bruit de saisie sur clavier, ainsi de suite ». Retenu : la façon dont un texte apparaît suit la nature du son qui l'accompagne. Rangé : `regles.md`, `2-dossiers/motion-congolais.md`.
- **Fin de vidéo.** Il veut « Disponible sur » au-dessus des badges App Store et Google Play. Rangé : `regles.md`.

## 2026-11-15

- **Organisation de la mémoire.** Il a dit : « au lieu qu'à chaque fois dans les sessions, il faut relire, réinstaller les skills… que le truc soit plus simple », « tu m'étudies, pour pouvoir commencer à faire des histoires qui me ressemblent plus et dans ma vision des choses ». Retenu : trois tiroirs, un script de réinstallation, cette compétence. Rangé : `LISEZ-MOI.md`.
- **Description TikTok.** Il demande « le maximum d'informations, d'invitations et de passages à l'acte », la psychologie « pour que les gens restent, commentent et rejoignent ». Retenu : première ligne courte qui accroche, trois profils, appel à commenter facile à répondre. Rangé : `2-dossiers/textes-et-descriptions.md`.

## 2026-11-14

- **Ouverture, lumière.** « Vu qu'il y a une dame qui est en train de vendre dans la journée, le premier plan doit être dans la journée. » Retenu : continuité de lumière entre l'ouverture et le plan suivant. Rangé : `regles.md`.
- **Ouverture, source.** « Je viens de t'envoyer une vidéo avec des plans pour que tu puisses vérifier à l'intérieur et pas me prendre d'autres histoires qui ne sont pas nettes. » Retenu : un fichier renvoyé est une consigne ; « clair » veut dire net. Rangé : `regles.md`, `fondateur.md`.
- **Accroche.** « Un grand truc, poup, un petit truc. Ça fait un hook visuel qui fait rester les gens. » Retenu : un plan large un peu aérien puis un ou deux détails. Rangé : `regles.md`.
- **Plans déjà publiés.** « On a déjà vu et revu ça dans les publications… qui plus est, qui sont floues. » Retenu : ne plus utiliser les plans d'archive. Rangé : `2-dossiers/images-et-plans.md`.
- **Taxis.** « Les taxis là sont pas ceux de Lushi… ça risque de prêter à confusion. Quand je parle d'identité culturelle, c'est aussi par rapport à ça. » Retenu : ne jamais faire passer une autre ville pour Lubumbashi. Rangé : `regles.md`.
- **Drapeau.** « C'est bien si tu arrives à trouver un plan où il y a des personnes avec le drapeau congolais. » Retenu : fin « fièrement congolaise » avec le drapeau. Rangé : `2-dossiers/pub-rejoignez-nous.md`.
- **Vendeurs.** « Pas des petites marchandises de tous les jours… on voit les gens avec des boutiques, habillement, téléphone, électronique. » Rangé : `regles.md`.
- **Identité.** « Les autres plans doivent rappeler l'identité congolaise (culture et réalité) de manière simple. » Rangé : `fondateur.md`.
- **Liste.** « Point 1, point 2, point 3. C'est pas professionnel, ça donne l'effet de liste… Il faut jouer avec l'animation des mots. Le rendu doit être premium. » Rangé : `regles.md`.
- **Écrans de l'appli.** « Tu reprends encore les mêmes visuels… il y a d'autres visuels de l'application, meilleurs et mieux adaptés. » Retenu : varier, préférer les enregistrements d'écran. Rangé : `2-dossiers/images-et-plans.md`.
- **Fièrement congolaise.** « La manière dont tu les mets comme ça [la carte], je n'aime pas. Essaye de voir comment Vodacom, Airtel ou Orange font. » Retenu : pas de carte ; personnes, pagne, couleurs du drapeau. Rangé : `2-dossiers/pub-rejoignez-nous.md`.
- **Voix.** « La voix n'est pas assez claire, je l'aimerais plus humaine et moins robotique », puis, en renvoyant « Motion point » : « Celle-ci, elle est claire… elle humanise vraiment la voix. » Retenu : recette phrase par phrase, voix brute. Rangé : `2-dossiers/voix-off.md`.
- **Pub trop courte.** « Elle présente pas assez l'application… il faut que ce soit intuitif : je suis là pour telle chose, je vais le faire comme ça. » Retenu : qui, quoi, comment. Rangé : `regles.md`.
- **Méthode (interprétation).** Dix versions de la même ouverture en une journée : j'ai proposé trop de substituts au lieu de dire tôt « je n'ai pas de plan net de Lubumbashi, que préfères-tu ? ». Poser cette question dès le premier refus.
