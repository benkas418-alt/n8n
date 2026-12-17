# PitUp — marketing, contenu et règles d'animation

> Notes tirées de 7 publications Instagram envoyées par le fondateur le 21 novembre 2026 (§ 1 à 6), puis de 7 autres le 30 novembre (§ 7).
> Lire avec `pitup/MEMORY.md`. Les règles du fondateur de MEMORY.md passent avant ces conseils.
> Ce qui est marqué **(vidéo)** vient des publications. Ce qui est marqué **(PitUp)** est notre façon de l'appliquer : ce sont des idées à tester, pas des résultats mesurés.

## 1. Cinq notions de marketing (reel De-OcSuiGYe)

| Notion (vidéo) | Ce que ça veut dire | Pour PitUp |
|---|---|---|
| **La vache pourpre** (Seth Godin) | Être remarquable, sinon on est invisible. | Ce qui est remarquable à Lubumbashi : commander dans plus de 100 boutiques depuis son téléphone, se faire livrer et **payer à la livraison**. Le paiement à la livraison doit être dans chaque pub : il lève la peur de payer pour rien. |
| **AIDA** : attention, intérêt, désir, action | L'ordre d'un message qui vend. | Vidéo produit : 1 s d'accroche (« Les sneakers que tout le monde veut… »), puis l'article, puis l'envie (variantes, couleurs), puis l'action (badges des stores, « sur PitUp »). C'est déjà la structure P1 : la garder. |
| **TOFU, MOFU, BOFU** (haut, milieu, bas du tunnel) | Un message différent selon que la personne découvre, compare ou est prête à acheter. | Haut : « PitUp, c'est quoi ? », storytelling, Lubumbashi. Milieu : tutos, vidéos boutiques, « comment ça marche ». Bas : articles précis, nouveautés, Jour PitUp, relance de ceux qui ont l'appli. Publier les trois chaque semaine, pas seulement du haut. |
| **L'effet Lindy** | Une idée qui marche depuis longtemps continuera de marcher. | Préférer les formats éprouvés (avant/après, « 3 pièces pour… », réaction à la livraison) aux effets à la mode. Le concept 3D « Prism » a été rejeté : c'est cohérent avec cette idée. |
| **Product-market fit** | Une offre que les clients adorent et recommandent sans qu'on les pousse. | Le mesurer par les **commandes répétées** et le bouche-à-oreille, pas par les téléchargements. Question à poser aux clientes après la 2e commande : « Comment as-tu connu PitUp ? » |

## 2. Onze biais de l'esprit (reel Df5IXu4he5O)

Règle : s'en servir pour **rendre une vraie offre claire**, jamais pour tromper. Pas de faux compte à rebours, pas de faux « prix barré » (règle du fondateur : jamais de « au lieu de »).

| Biais (vidéo) | Usage honnête pour PitUp |
|---|---|
| **Effet de leurre** | Montrer 3 choix dont un moins intéressant fait choisir le bon. Ex. : 3 sacs côte à côte, le sac mis en avant au milieu. |
| **Ancrage** | Le premier chiffre vu sert de repère. Si un prix est un jour affiché, montrer d'abord l'article le plus cher de la série. |
| **Effet de halo** | Une belle image fait juger tout le reste comme bon. D'où la règle : photos détourées, nettes, au centre. Une seule mauvaise photo abîme toute la vidéo. |
| **Effet projecteur** | Chacun croit être plus observé qu'il ne l'est. Accroche : « Tout le monde remarque tes chaussures. » |
| **Coûts irrécupérables** | On continue ce qu'on a commencé. Côté client : un panier commencé → relance douce. Côté PitUp : ne pas s'acharner sur un format qui ne donne pas de commandes. |
| **Aversion à la perte** | Perdre fait plus mal que gagner fait plaisir. « Plus que 3 en stock » **seulement si c'est vrai** (`stock_quantity` de l'API). |
| **Effet IKEA** | On aime plus ce qu'on a construit soi-même. Faire composer : « Choisis ta tenue en 3 pièces », listes de souhaits. |
| **Dunning-Kruger** | Les débutants surestiment ce qu'ils savent. Pour les boutiques : un tuto simple vaut mieux qu'un long texte (le tuto « Créer sa boutique » va dans ce sens). |
| **Effet Ben Franklin** | Quelqu'un qui nous rend service nous apprécie plus. Demander un avis, une photo de déballage ou un partage à une cliente satisfaite. |
| **Illusion de fréquence** | Une fois qu'on a remarqué un nom, on le voit partout. Répéter le même logo, la même phrase de fin et les mêmes couleurs dans toutes les vidéos. |
| **Loi de la trivialité** | On passe trop de temps sur les petits détails faciles. En réunion : décider d'abord ce qui fait des commandes (offre, boutiques, livraison), la couleur d'un bouton après. |

## 3. Vingt éléments pour le site pi-tup.com (reel DfKl5gIjOcC)

Liste de la vidéo, à vérifier sur pi-tup.com avant d'en parler au développeur :
mode sombre · bandeau cookies (seulement si le site pose des cookies de suivi) · recherche · bouton retour en haut · menu mobile · animations de chargement · effets au survol · barre de progression · boutons copier · version imprimable · header fixe · lien « aller au contenu » · afficher le mot de passe · suivi UTM · message « formulaire envoyé » · messages d'erreur clairs · fenêtres de confirmation · date de mise à jour · FAQ dépliable · bouton contact flottant.

Les plus utiles pour PitUp, dans l'ordre :
1. **Suivi UTM** sur chaque lien de pub (TikTok, Instagram, WhatsApp). Sans lui, on ne sait pas quelle vidéo amène des commandes. Format : `pi-tup.com/?utm_source=tiktok&utm_campaign=noel`.
2. **Bouton contact flottant WhatsApp** (le canal que les clients utilisent déjà).
3. **Barre de progression de la commande** : commandée, préparée, en route, livrée.
4. **FAQ dépliable** : livraison, délais, paiement à la livraison, retours.
5. **Recherche** et **afficher le mot de passe** (beaucoup d'échecs de connexion viennent d'une faute de frappe).

## 4. Idées de design (carrousel Growly, DfewL7EiFpI)

Maquette de tableau de bord par le studio Phenomenon. À reprendre pour **l'espace boutique** de PitUp :
- Un **anneau** avec un seul grand chiffre au centre (ex. : commandes du mois), et autour la part de chaque statut.
- Des **barres de progression** fines plutôt que des tableaux.
- Des **badges** qui récompensent (« 10 commandes livrées », « 0 retard cette semaine ») pour motiver les boutiques.
- Une version téléphone d'abord : la plupart des boutiques gèrent tout depuis leur téléphone.

## 5. Les 18 règles d'animation (reel Dfm1bXkAM6U)

Valables pour l'interface (site, appli) **et** pour le motion design des vidéos (HyperFrames, GSAP).

| # | Règle (vidéo) | Valeur (vidéo) | En GSAP / CSS (PitUp) |
|---|---|---|---|
| 1 | Ce qui **entre** ralentit à la fin | ease-out | `ease: "power2.out"` ; CSS `cubic-bezier(0.2, 0.7, 0.2, 1)` |
| 2 | Menus et petits panneaux rapides | 150 à 250 ms | `duration: 0.2` |
| 3 | Lignes d'une liste en **cascade** | 30 ms entre chaque ligne | `stagger: 0.03` (texte, prix, variantes) |
| 4 | Bouton appuyé légèrement plus petit | `scale(0.97)` | `:active { transform: scale(.97) }` |
| 5 | Ce qui bouge s'**étire** un peu dans le sens du mouvement | 12 % | `scaleX: 1.12` pendant le trajet, retour à 1 à l'arrivée |
| 6 | Trajectoires **en courbe**, pas en ligne droite | — | `motionPath` GSAP ou x et y avec des eases différents |
| 7 | Une **pulsation** confirme une réussite | — | scale 1 → 1.06 → 1 en 300 ms (ex. : badge « Livré ») |
| 8 | Ce qui se **déplace** accélère puis ralentit | ease-in-out | `ease: "power2.inOut"` |
| 9 | Popover qui part de 95 %, jamais de 0 | `scale(0.95) → 1` | avec opacité 0 → 1 |
| 10 | L'élément **sort de son déclencheur** | — | `transform-origin` sur le bouton qui l'ouvre |
| 11 | Il **rentre** dans son déclencheur en se fermant | — | même origine à la fermeture |
| 12 | **Pas de ressort** sur les changements de page | — | pas de `back` ni `elastic` sur les transitions d'écran |
| 13 | Les sorties durent **20 % de moins** que les entrées | entrée 250 ms → sortie 200 ms | — |
| 14 | L'ancien et le nouvel état se **croisent** | en même temps | fondu croisé, pas « l'un puis l'autre » |
| 15 | Les révélations ont du **poids** | masque de révélation | `clip-path: inset()` animé plutôt qu'un changement sec |
| 16 | Une icône en remplace une autre avec **échelle + opacité + flou** | — | `filter: blur(4px)` → 0 avec scale .8 → 1 |
| 17 | **Résistance élastique** en bout de glissement | — | le contenu suit le doigt de moins en moins au-delà du bord |
| 18 | Le **même objet grandit** au lieu d'être remplacé | `layoutId` (Framer Motion) | GSAP Flip (`Flip.getState` / `Flip.from`) |

À retenir pour les vidéos PitUp :
- Entrées de produits : ease-out, 0,4 à 0,6 s en vidéo (plus long que dans une interface, l'œil doit lire), cascade de 30 à 60 ms pour le texte.
- Changements de scène : ease-in-out, **sans rebond** (le fondateur a déjà rejeté ce qui « n'est pas fluide »).
- Une pulsation sur les badges des stores à la fin.
- Garder la règle de MEMORY.md : ne jamais animer `top` et `left`, utiliser x et y.

## 6. Le reste

- **SaaSwave** (reel DcvVp-Qof2x) : publicité pour une formation payante (After Effects, Blender, FL Studio). Rien à reprendre ; les règles du § 5 couvrent l'essentiel.
- **Kitchen de dqnamo** (reel DeO7DugISSR) : composants React et Framer Motion à copier (bouton « maintenir pour supprimer », zone de dépôt magnétique, reçu imprimé). Utile seulement si l'appli PitUp est en React. Lire la licence sur dqnamo.com avant de copier du code. L'idée du **reçu qui s'imprime** ferait une bonne fin de vidéo « ta commande est confirmée ».

## 7. Reels du 30 novembre 2026

### 7.1 Vendre selon le type de produit (reel DgVbOP_zh4S)

| Produit (vidéo) | Ce qu'il faut montrer (vidéo) | Pour PitUp |
|---|---|---|
| Bizarre | Les réactions des gens, pas l'explication. | Filmer la cliente qui ouvre le colis à la livraison. |
| Ennuyeux | Le problème qu'il résout. | La livraison elle-même : « Pas de taxi, pas de file, pas de chaleur au marché. » |
| Personnalisable | À quel point il devient personnel. | Une tenue complète choisie dans 3 boutiques, livrée en une fois. |
| Saisonnier | Pourquoi l'acheter maintenant. | Fêtes de fin d'année, rentrée, Jour PitUp : une date limite claire. |
| Pour un petit public | Que les bonnes personnes se reconnaissent. | Une vidéo par public : étudiantes de l'UNILU, mamans, employés de bureau du centre-ville. |
| Consommable | Pourquoi on y revient. | Les courses de la semaine : montrer la 2ᵉ et la 3ᵉ commande, pas seulement la 1ʳᵉ. |

### 7.2 Quinze accroches visuelles des 2 premières secondes (reel DfPvecTgowd)

Entrer dans le cadre en glissant · zoom arrière rapide · tenir un objet inattendu comme micro ·
retourner l'écran du téléphone vers la caméra · reculer la caméra · parler devant le sujet ·
micro d'écouteurs · rotation de la caméra · plusieurs actions en même temps · un objet comme
métaphore · écran partagé en miroir · compte à rebours · faire autre chose en parlant · parler en
conduisant · marcher vers la caméra en parlant.

**(PitUp)** Les plus simples à tourner avec un téléphone : retourner l'écran (montrer l'appli),
marcher vers la caméra, compte à rebours (« livré en moins d'une heure ? on chronomètre »), et
« parler en conduisant » avec un livreur à moto (casque, à l'arrêt seulement). Une accroche par
vidéo, et changer d'accroche chaque semaine.

### 7.3 Trente-cinq idées de contenu qui créent la confiance (reel Df6h-9GRyuR)

Idée de la vidéo : raconter l'entreprise (pourquoi on l'a lancée, premier client, plus gros échec,
moment où l'on a failli abandonner), les clients (avant et après, vraie conversation, objections
levées, témoignages), les coulisses, l'offre bien expliquée, les idées reçues du secteur.
« Le lien crée la confiance, la confiance fait grandir l'entreprise. »

**(PitUp)** À tourner en premier : la première commande PitUp, une journée d'un livreur, une
boutique partenaire qui explique pourquoi elle a rejoint PitUp, une cliente qui avait peur de payer
en ligne (réponse : paiement à la livraison), et « ce qu'on a raté au début et corrigé ».

### 7.4 Instagram : garder ou jeter (reel DgAsddvMadD)

- **Jeter** : les hashtags (mettre plutôt les mots-clés dans le texte et la légende), les sons à la
  mode pour la portée, l'heure de publication « magique », repartager ses reels en story, faire
  écrire ses accroches et ses scripts par une IA.
- **Garder** : les carrousels (tout se joue sur les 2 premières images), les **reels d'essai** (montrés
  d'abord aux non-abonnés), les stories pour vendre (coulisses, quotidien).
- **(PitUp)** Tester chaque nouvelle vidéo en reel d'essai avant de la publier sur le compte. Mots-clés
  à placer : « livraison Lubumbashi », « boutique en ligne Lubumbashi », « paiement à la livraison ».
  L'IA aide à trouver des idées ; les accroches restent écrites dans la voix de PitUp.

### 7.5 Bons posts de marques (reel DeE9glCs_gK)

Un burger offert contre une capture d'écran (concept qu'on peut répéter à l'infini), une boisson
présentée avec un moment du quotidien (« ceci et un bon livre »), un parfum montré sur une râpe
(un objet inattendu), un menu en jeu de cartes.

**(PitUp)** « Capture d'écran = livraison offerte » : la cliente partage une story PitUp, sa
prochaine livraison est offerte. Mesurer les commandes que ça apporte, pas les vues. « Ta commande
PitUp et… » : un article montré dans un moment de vie à Lubumbashi.

### 7.6 Design et vidéo d'explication (reels DfQBn-BBG1Y et DeOxEFsItr5)

Un tableau de bord qui commence par « Bonjour Sarah » et résume la journée en 4 chiffres, et une
vidéo d'explication en motion design (texte qui entre mot à mot, interface qui se construit à
l'écran). **(PitUp)** Même structure pour une vidéo « PitUp en 20 secondes » : l'écran d'accueil
de l'appli, 3 gestes (chercher, commander, suivre la livraison), puis le prix payé à la livraison.
Les règles du § 5 s'appliquent.

## 8. Les 19 règles d'expérience et d'animation (reel DgtLoz2p3c7, 12 décembre 2026)

Complètent les 18 règles du § 5. Chaque règle avec son usage dans l'appli PitUp.

| # | Règle | Ce que ça veut dire | Pour PitUp |
|---|---|---|---|
| 1 | Chiffres qui roulent | les chiffres défilent vers le haut ou le bas | total du panier, frais de livraison qui changent |
| 2 | Cascade | les éléments arrivent l'un après l'autre | liste des boutiques et des articles (§ 5 règle 3) |
| 3 | Exagération | un retour franc et visible | tout le champ du code tremble si le code est faux |
| 4 | Élément partagé | la même image passe de la carte à la page | photo de l'article, de la liste à sa fiche |
| 5 | Sortir du point touché | l'élément naît là où on a appuyé | menu « filtres » qui s'ouvre depuis son bouton |
| 6 | Morphose | un élément se transforme au lieu d'être remplacé | « Ajouter au panier » qui devient « Dans le panier ✓ » |
| 7 | Arrêt net du carrousel | un glissement s'arrête sur une carte entière | carrousel des boutiques et des promos |
| 8 | Écrasement et étirement | une petite élasticité rend l'objet vivant | icône du panier qui reçoit un article |
| 9 | Bande élastique | au-delà du bord, ça résiste puis revient | fin de liste, « tirer pour actualiser » |
| 10 | Illusion du travail | montrer ce qui se passe pendant l'attente | « On cherche un livreur… », « La boutique prépare ta commande » |
| 11 | Seuil de 0,4 s | répondre en moins de 400 ms | réaction immédiate à chaque appui, même si le serveur est lent (réseau de Lubumbashi) |
| 12 | Anticipation | un petit élan avant l'action | le bouton « Commander » se tasse avant d'envoyer |
| 13 | Squelette de page | des blocs gris à la place d'une roue qui tourne | pages boutique et article pendant le chargement |
| 14 | Loi de Fitts | ce qui compte est grand et près du pouce | « Commander » en bas de l'écran, pleine largeur |
| 15 | Effet de contraste | le choix important ressort | l'option de livraison conseillée se distingue des autres |
| 16 | Aveuglement au changement | animer l'objet jusqu'à sa destination | l'article « vole » jusqu'à l'icône du panier |
| 17 | Mouvement interruptible | on peut annuler une animation en cours | fermer une fiche d'article pendant qu'elle s'ouvre |
| 18 | Règle de la fin | on retient le meilleur moment et la fin | écran « Commande confirmée » avec une petite fête (confettis, reçu qui s'imprime, § 6) |
| 19 | Lancer pour fermer | un geste rapide suffit à fermer | glisser vers le bas pour fermer une fiche, même sur un petit trajet |

À retenir pour PitUp, par ordre d'impact :
- **Règles 10, 11 et 13 d'abord.** Le réseau est souvent lent à Lubumbashi : l'attente doit paraître courte et utile.
- **Règle 18** pour la fin de commande et la livraison reçue : c'est ce que le client retient.
- **Règle 14** : bouton « Commander » en bas, grand (au moins 44 px de haut).
- Garder l'option « réduire les animations » du téléphone, comme sur le site Football Intel.

## 9. Compétences Instagram (12 décembre 2026)

13 commandes pour le compte Instagram de PitUp, dans `.claude/skills/ig-*` (MIT, Jake Schincariol).
Elles écrivent des brouillons ; **elles ne publient jamais**, c'est le fondateur qui poste.

| Commande | Usage pour PitUp |
|---|---|
| `/ig-plan` | la semaine : quoi publier, quel format, quand |
| `/ig-reel` | une idée en reel : 3 accroches notées, script, texte à l'écran, minutage |
| `/ig-caption` | la légende, avec ce qui reste visible avant « … plus » |
| `/ig-carousel` | carrousels 1080 × 1350 (ex. : « 5 boutiques mode à Lubumbashi ») |
| `/ig-story` | les stories du jour et les autocollants (sondage, question) |
| `/ig-profile` | note du profil sur 100 et corrections |
| `/ig-viral` | ce qui marche chez des comptes proches, classé |
| `/ig-audit` | bilan des posts déjà publiés (à partir des statistiques collées) |
| `/ig-reply`, `/ig-comment`, `/ig-dm` | réponses aux commentaires, commentaires chez d'autres, messages privés |
| `/ig-repurpose` | une vidéo longue en plusieurs reels |
| `/ig-human` | enlève les tics d'écriture d'IA |

- Leurs fichiers de travail sont dans `pitup/instagram/` : `voice.md` (déjà rempli depuis MEMORY.md, avec des « À COMPLÉTER »), puis `swipe.md`, `plan.md` et `log.md` quand ils sont créés.
- **Limite** : l'outil `/ig-human` et sa liste de mots sont faits pour l'anglais. En français, ses notes sont indicatives seulement ; relire soi-même.
- Les règles de MEMORY.md (pas de chiffres inventés, pas de prix, badges des stores à la fin) passent avant les conseils de ces commandes.

## 10. Reels du 17 décembre 2026 : outils vidéo et animation

Regardés avec vidIQ. Ce sont des listes d'outils, pas des leçons de marketing.

**Installés dans `.claude/skills/`** (pour les pubs et reels PitUp) :

| Skill | À quoi il sert pour PitUp |
|---|---|
| `watchreel` | Regarder un reel (concurrent ou PitUp) : accroche, coupes, rythme, appel à l'action. Complet sur le PC du fondateur ; dans le cloud, Instagram bloque |
| `business-motion-film` | Pub courte (15–40 s) qui vend un résultat réel : une commande, une boutique partenaire. Règle : ne rien promettre que les boutiques ne tiennent pas |
| `motionmaxxing` | Film promo ou animation de marque « fait par un pro », en HTML/GSAP avec HyperFrames. Voix ElevenLabs facultative |
| `lemo-opuscar` | Bibliothèque d'environ 100 styles de film faits en code (aquarelle, ukiyo-e, éclaté produit…) : choisir un style pour la direction artistique |
| `ffmpeg-skill` | Montage rapide : couper, sous-titrer, passer en vertical, régler le son, exporter pour Reels/TikTok |

**Pas installés, à garder en tête** :
- `alchaincyf/huashu-motion` (MIT) : fait la même chose que motionmaxxing et ajoute par défaut « Made with huashu-motion » à la fin des films.
- `JuneYaooo/rea-video` (Apache-2.0) : décortique une vidéo plan par plan ; `reverse-any-video` et `watchreel` le font déjà.
- `Vincentwei1021/video-talkcraft` et `anything2explainer` : licence **non commerciale**, donc interdits pour PitUp.
- `openfilm/openfilm` : éditeur de film dans le navigateur, une appli entière plutôt qu'un skill.
- `FlashML-org/FreeVideo` : génère des vidéos IA sur le PC, mais il faut une carte graphique d'au moins 8 Go.
- **RePixel** (appli de bureau, gratuite, hors ligne) : agrandit et nettoie les photos. Utile pour les photos produits des boutiques. À installer sur le PC si besoin.
- Pour le site pi-tup.com : **Lenis** (défilement fluide, MIT) et **Vanta.js** (fonds animés 3D, MIT). Le skill `gsap` est déjà là. Garder l'option « réduire les animations ».
- Logiciels d'animation gratuits pour le PC : Motion Canvas (vidéos en code), Friction (graphismes animés), OpenToonz, Synfig, Pencil2D (dessin animé), Natron (effets), FreeMoCap (capture de mouvement avec une webcam).

### 10 bis. Lot du 17 décembre (soir) : 8 vidéos TikTok et la liste « GitHub repositories for video editing »
- Les vidéos montrent ce que d'autres créateurs font avec Claude Code : montage de reels avec sous-titres animés, motion de site produit, salle de sport en Blender, avant/après d'étalonnage, et la pub Higgsfield « /miracle color grading ». Leurs propres skills sont privés (« lien en bio »). Les deux liens vm.tiktok.com ne sont pas lisibles ici (TikTok n'est pas autorisé sur le réseau).
- Le nombre d'étoiles de la liste n'a pas pu être vérifié ici ; il paraît gonflé.
- Installés (hors dépôt, par `pitup/tools/atelier_cloud.sh`) :
  - `browser-use/video-use` (MIT) : montage de rushs filmés (coupes, étalonnage par plan, sous-titres, contrôle du rendu). Il demande une clé ElevenLabs : on la remplace par faster-whisper en local, jamais ElevenLabs.
  - `latent-spaces/brag`, skill `brag-slim` (MIT) : vidéo de lancement à partir d'un site, pour présenter une fonction de l'appli.
  - OpenMontage a déménagé chez `OpenMontageInc` : même projet, remis à jour.
- Déjà là : hyperframes, lemo-opuscar, video-shotcraft, ffmpeg-skill.
- Non installés :
  - `JuneYaooo/rea-video` : doublon, déjà écarté.
  - `zhouxiaoka/autoclip` (MIT) : il découpe de longues vidéos (podcasts, lives) en courts extraits. Il demande une clé d'IA ou Ollama, et PitUp n'a pas de longues vidéos à découper.
  - `nexu-io/openmotion` (Apache-2.0) : ses skills passent par son service en ligne (compte OAuth) et par des générateurs payants. On garde son idée de fiche plan par plan, qui est déjà notre `REFERENCE.md`.
- Étalonnage : `pitup/tools/grade.py` (un seul look pour tout le film) sur chaque vidéo, et les préréglages de `video-use` pour les rushs filmés. Higgsfield « /miracle color grading » est payant : ne pas l'utiliser sans l'accord du fondateur.
- Vidéo « 9 GitHub repos that blew up this month » (17 déc., soir) :
  - installé : `arjun988/blender-skills` (MIT), seulement les 22 fiches utiles au film, renommées `blender-*` (réalisme, lumière, matériaux, décor, caméra, végétation, rendu, compositing, contrôle qualité). Leur partie « MCP » suppose un Blender ouvert sur un PC : ici, on applique les mêmes étapes en script `bpy` ;
  - pas installé : `google-labs-code/stitch-skills` (Apache-2.0). Ils passent par le service Google Stitch avec une clé (`STITCH_API_KEY`), et ne serviraient que pour dessiner les écrans de l'appli PitUp si le fondateur ouvre un compte ;
  - hors sujet ou refusés : Ladybird (navigateur), Cursor plugins, MiniMind (entraîner un petit modèle), awesome-design-md (déjà couvert par nos skills de design), Orca (plusieurs agents de code), homelab-diagram ; ARTEX déjà refusé (outil d'intrusion) ; ffmpeg-skill déjà là.
