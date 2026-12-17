# Passation PitUp : tout ce qu'une nouvelle session doit savoir

Écrit le 9 déc. 2026 pour une session Claude Code lancée sur le PC du fondateur (Remote Control ou application Desktop).
Ce fichier est un point d'entrée : il résume l'essentiel et dit où se trouve le détail. Lis-le en entier avant de produire quoi que ce soit.

## 0. Démarrage en 5 minutes

1. Lis, dans cet ordre : `1-essentiel/regles.md`, `1-essentiel/fondateur.md`, les 60 premières lignes de `1-essentiel/apprentissages.md` (les retours les plus récents sont en haut).
2. Ouvre le dossier de `2-dossiers/` qui correspond à la demande (index dans `LISEZ-MOI.md`). S'il n'existe pas, crée-le.
3. Avant de fabriquer une vidéo : charge la compétence `pitup-motion` (elle donne l'ordre des outils), et `pitup-son` pour le son.
4. Après chaque retour du fondateur : compétence `pitup-apprentissage`. Note le retour le jour même dans `1-essentiel/apprentissages.md` (le plus récent en haut), puis commit et push.
5. Le code et la mémoire vivent dans le dépôt GitHub `benkas418-alt/n8n`, branche `claude/pitup-video-direction-jpjm8l`, dossiers `pitup/` et `.claude/skills/`. Le reste du dépôt (n8n) ne sert pas à PitUp.

## 1. PitUp en bref

- Plateforme de commerce à **Lubumbashi (RDC)** : des clients commandent dans des boutiques partenaires (habillement, chaussures, accessoires), PitUp livre, le client **paie à la livraison**. Vision long terme : relier consommateurs, boutiques, prestataires, freelances, entreprises.
- Site : **pi-tup.com**. Applis sur App Store et Google Play.
- Couleur **#1f88c9**, texte bleu nuit #0d1b2a, fond crème #efe9dd. Polices : **Poppins** (principale), **Instrument Serif italique** (1 ou 2 mots d'accent, en bleu). Échelle de tailles : 34 / 55 / 89 / 144 / 233 px.
- Signature : « **PitUp, le commerce, simplement.** » (seule phrase autorisée à commencer par « PitUp »).
- Le but d'une vidéo (ses mots) : susciter une émotion qui fait revenir le spectateur, puis commander. Émotions visées : fierté congolaise, soutien à la technologie d'ici, côté pratique.

## 2. Le fondateur

- Travaille depuis son téléphone, dicte ses messages (mots déformés : « Pita/Pitap » = PitUp, « Bombashi » = Lubumbashi, « collier » = colis). Lire le sens.
- Juge à l'œil et à l'oreille, pas sur les chiffres. Commence par ce qui va, puis donne **le** point qui ne va pas : c'est la vraie demande.
- Veut du professionnel, net, premium (références : pubs Airtel, Vodacom, Orange, Amazon), rien qui « fasse IA ».
- Corrige **seulement** ce qu'il demande ; ne touche pas à ce qui est validé.
- Veut une note de **8/10** du relecteur indépendant (grille `mg-styles`) avant livraison, mais le relecteur ne juge pas le goût du son : lui, oui.

## 3. Les règles qui reviennent le plus (détail : `1-essentiel/regles.md`)

- Français, direct, résultat vérifié. Dire ce qui a été contrôlé et ce qui ne l'a pas été. Ne jamais inventer un chiffre.
- Chaque vidéo livrée avec sa **description prête à copier** (simple, sans question artificielle, sans jeu de mots).
- Aucun prix. Seul chiffre permis : « +100 boutiques locales ». Ne pas écrire « disponible dès maintenant ». Acheteurs et vendeurs jamais mélangés dans une phrase.
- Accroche dans les 3 premières secondes, qui nomme Lubumbashi et dit au spectateur ce qu'il gagne. Marque visible dès le début. Durée cible 20–25 s.
- **Rien au hasard** : chaque élément à l'écran a un sens. Pas de grille de « petites cartes », pas de liste numérotée, pas de pastilles d'étapes.
- Logo et éléments graphiques **à plat** ; seuls le téléphone et les produits ont du relief. Téléphone = le vrai téléphone 3D de `phone()` (`pitup/tools/build_launch3.py`), jamais une plaque.
- Vrais articles des boutiques (photos de pi-tup.com, détourées), **jamais les mêmes d'une vidéo à l'autre**. Vraies captures de l'appli, prix masqués.
- Fin : logo, « Disponible sur », badges officiels App Store et Google Play.
- Son : 2 ou 3 bruitages discrets au plus, types validés = **pop, clic doux, frappe**. Pas de whoosh de transition. Musique audible (10–15 dB sous la voix). Master **−14 LUFS ±1, crête vraie ≤ −1 dBTP**. Changer de musique à chaque vidéo (`musiques_deja_utilisees` dans `pitup/charte/charte.json`). Jamais d'amapiano. Jamais un son dont la licence est inconnue.
- **Jamais ElevenLabs.** Une seule voix : celle de sa sœur (clone VoxCPM, recette `2-dossiers/voix-off.md`).
- Dépôt **public** : ni voix, ni musique, ni vidéo de tiers, ni capture de vrais utilisateurs, ni nom du collaborateur, ni son adresse e-mail. Demander avant toute dépense ou publication.

## 4. Méthode de fabrication

- Moteur : **HyperFrames 0.8.181** (HTML + GSAP), composition 1080 × 1920, timeline `window.__timelines.main`.
- Toujours livrer par `SON=<mix.wav> bash pitup/tools/livrer.sh <projet> <Nom.mp4> --musique <nom>:<début>` : rendu, contrôle de charte (`charte_lint.py`, couleurs, tailles, textes interdits), copie dans `livrables/` seulement si 0 erreur.
- Images clés : `node pitup/tools/preview_tl.cjs <projet> <préfixe> t1 t2 …`, à regarder avant de rendre.
- Musique : mesurer les temps (filtre 30–150 Hz pour les grosses caisses) et caler chaque scène sur une mesure.
- Mix : script Python (musique + bruitages), puis master ffmpeg (`volume`, `alimiter` à 192 kHz), test d'encodage AAC 256k avant rendu.
- Détourage : rembg `isnet-general-use`, une image par processus.
- Captures de l'appli : Playwright en vue mobile 390 × 844, échelle 4, prix masqués.
- Outils et pièges : `3-atelier/outils.md`. Réinstallation : `bash pitup/memoire/3-atelier/installer.sh tout` (écrit pour Linux ; sous Windows, passer par WSL ou Git Bash).
- Liste des compétences et de leurs dépôts GitHub : `3-atelier/skills-et-depots.md`.


## 5 bis. Mise à jour du 17 déc. (à lire avant la section 5)

- **Motion identitaire v6 « ton cuivre a fait le tour du monde » : validée et publiée le 13 déc.** Fiche : `2-dossiers/motion-identite.md`. Statistiques TikTok demandées, pas encore reçues : les ranger dans `2-dossiers/performances-tiktok.md`.
- **Retour après publication : « les plans sont flous ».** Les rushes de Lubumbashi étaient des copies TikTok en 576p. Règle : aucune source sous 1080p, demander les fichiers originaux aux créateurs (accord déjà obtenu). Une v6 nette sera refaite avec les originaux, même montage.
- **Fin de toutes les vidéos = logo signature animé** : le P apparaît, la flèche entre dans le P, puis « PitUp », la signature, « Disponible sur » et les badges, pi-tup.com. Pièces : `python3 pitup/tools/logo_split2.py pitup/shared-assets/icon_white.png <assets>` ; montage : bloc `#cv` de la v6 (ou `pitup/tools/build_rj2.py`), avec `icon_final.png` affiché quand la flèche se cale.
- **Les marques ne sont pas interdites** (seuls les prix et les chiffres à l'écran le sont). **L'appli va toujours dans un vrai téléphone 3D Blender.**
- Compte Instagram : `pitup.rdc` (à reporter dans `pitup/instagram/voice.md`, fichier sur la branche principale).

## 5. Où en sont les vidéos (9 déc.)

| Dossier | État |
|---|---|
| `motion-shopping.md` | Essai 1 livré le 5 déc. (24 s, sans voix, musique Mixkit « Stylz »). Pas encore relu (8/10). En attente de son retour. |
| `motion-chaussures.md` | Essai 1 livré le 5 déc. (22,2 s, sans voix, Mixkit « Head Bang »). Pas encore relu. En attente. |
| `motion-collage.md` | Essai 3 révision 11 **validé** (« c'est très bien ») ; voix off v3 (son texte, cible « Toi qui vis à Lubumbashi ») livrée. |
| `motion-produit3d.md` | v3 avec tablette et PC, sans figurine, livrée le 5 déc. ; retour sur la netteté des écrans traité. |
| `motion-pro.md` | v7 validée le 4 déc. |
| `carrousel-acheteurs.md` | 5 carrousels 1080 × 1440 livrés le 4 déc., en attente. |
| `motion-probleme.md` | v1 « plutôt bof ». |
| Autres | voir l'index de `LISEZ-MOI.md`. |

Points ouverts : badges des stores en français, nouvelle musique à recevoir de lui, un message coupé (« C'est toujours les mêmes… »).

## 6. Ce qui n'est pas dans le dépôt (probablement sur son PC)

- Voix de sa sœur : `audio/soeur/ref.wav` (21,3 s), `audio/soeur/full.wav` (99 s), référence de la « jumelle ».
- Musiques fournies (Tems « Me & U », OLISE, Doechii « Anxiety », BALOTELLI, LINKEDIN, etc.) ; les musiques Mixkit se retéléchargent.
- Ses photos d'articles (`work/s7/`), ses vidéos de référence, plans de Lubumbashi, kit média (archive du 13 nov.).
- Banques de bruitages découpées (`sfx/`), dont ses packs TikTok/Instagram `s8`, `s10` : **licence inconnue, ne pas les publier**.
Sur son PC, chercher ces fichiers dans le dossier partagé avant de les lui redemander.

## 7. Échanges récents (9 déc.)

- Voicebox (studio de voix local, MIT) : https://github.com/jamiepine/voicebox. Le moteur OmniVoice est non commercial.
- Liste des compétences livrée en PDF (`PitUp-Skills-et-depots-GitHub.pdf`).
- Connexion à son PC : l'ajout d'un dossier dans Remote Control n'a pas abouti ; solutions proposées : session Claude Code lancée depuis l'appli Desktop sur le dossier PitUp, ou envoi des fichiers (1 Go) par un lien Google Drive.
