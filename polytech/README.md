# Forge — Bac 2 Métallurgie

Application web installable (PWA) pour comprendre les 17 cours du Bac 2 Métallurgie
(Faculté Polytechnique, programme 2025-2026). Statique, sans étape de construction, fonctionne hors ligne.
Une fonction serveur facultative (`api/ask.js`) donne l'assistant sans clé personnelle.

## Principes

Conçue pour un étudiant qui a du mal à rester concentré :

- **Calme** : fond clair, une seule couleur d'accent, aucune animation en boucle (chaque schéma s'arrête seul),
  respect du réglage « moins d'animations ». Typographie Instrument Sans et Instrument Serif (OFL, dans `fonts/`).
- **Une notion par écran** dans la séance guidée, sans menu (mode concentration).
- **Méthodes qui marchent** (recherche en sciences de l'apprentissage) : une question avant la leçon
  (deviner prépare la mémoire), une question toutes les deux notions (pratique de récupération),
  exemple résolu révélé étape par étape, rappel libre à la fin, cartes revues à intervalles croissants
  (1, 3, 7, 14, 30 jours) et mélangées entre cours.

## Ce qu'elle fait

- **Accueil** : la séance du jour (cours sous 10/20 en premier si l'étudiant a saisi ses cotes), progression,
  programme par unité d'enseignement.
- **Cours** (17) : résumé, notions, schéma interactif (10 cours), exemple résolu, formules, à retenir, quiz.
- **Demander** (façon NotebookLM) : recherche BM25 sur l'appareil dans les cours et les notes ajoutées,
  puis explication par Gemini qui cite ses sources [1], [2].
- **Labo** (lien depuis le cours de métallurgie générale) : installations en 3D (Three.js, MIT, dans `vendor/three/`). Premier : le haut-fourneau (zones à toucher,
  étapes du procédé, vue en coupe, bilan matière simplifié aux formules affichées, quiz). Modèles dessinés en code :
  légers et hors ligne ; Blender viendra pour les machines trop complexes.
- **Réviser** : cartes mémoire espacées.
- **Mes notes** : import de PDF (texte, pas les scans) ou de texte collé (IndexedDB), clé Gemini personnelle,
  cotes (restent sur l'appareil).

## Lancer en local

```bash
cd polytech
python3 -m http.server 8080   # puis ouvrir http://localhost:8080
```

## Tester

```bash
cd polytech
NODE_PATH=$(npm root -g) node test/e2e.mjs   # 82 vérifications, Google et /api/ask sont simulés
```

## Mettre en ligne (Vercel)

Dossier racine du projet : `polytech`. Variable d'environnement `GEMINI_API_KEY` (clé gratuite de
aistudio.google.com) pour l'assistant du site ; sans elle, chacun peut coller sa propre clé dans Mes notes.
`GEMINI_MODEL` est facultatif (par défaut `gemini-2.5-flash`).

## Mise à jour

Changer `VERSION` dans `sw.js` à chaque changement de fichier, sinon les téléphones gardent l'ancienne version.

## Limites connues

- Contenu des 17 cours écrit à partir des intitulés officiels et des notions standard : à confronter
  aux syllabus des professeurs (les importer dans Mes notes).
- Diagramme Fe-C simplifié (lignes droites, zone δ omise).
- La clé Gemini personnelle est stockée sur l'appareil, en clair, dans `localStorage`.
- `api/ask.js` n'a pas de limite de débit : la surveiller si le lien circule largement.
- pdf.js 4.10.38 (Apache-2.0) est copié dans `vendor/pdfjs/`.

## Cours en chapitres

Un long cours peut avoir `chapitres` (liste de titres). Chaque notion, question,
exemple (`exemples`) et carte (3e valeur) porte alors `ch`, le numéro du chapitre.
Une séance couvre un chapitre (`#/s/<cours>/<chapitre>`). `src` sur une notion ou
un exemple indique la source (chapitre, numéro d'exercice). `vizCh` ajoute un schéma
à un chapitre. Premier cours ainsi construit : Thermodynamique appliquée, d'après
le recueil d'exercices de Bac 2 (UNILU 2025-2026).

## Sauvegarde

Forge n'a pas de serveur de données. Dans « Mes notes », « Télécharger ma sauvegarde »
écrit un fichier JSON (progression, cartes, cotes, notes importées ; jamais la clé
Gemini). « Restaurer une sauvegarde » le fusionne : pour chaque cours et chaque carte,
on garde le plus avancé des deux appareils.

## Cours complets

Un cours complet est un long texte balisé dans `js/cours/<id>.js` (`window.FORGE_COURS.<id>`), lu par `js/cours.js` et affiché chapitre par chapitre (`#/cours/<id>/<chapitre>`). Il faut aussi `cours: true` sur le cours dans `js/content.js`, et le fichier dans la liste de `sw.js`.

- Balises : `# ` chapitre, `## ` section, `$…$` et `$$…$$` formules, `**gras**`, `::def Terme | texte`, `::note`, `::retiens`, `::demo Titre` … `::end`, `::ex Énoncé | source` (lignes `- étape`, `= réponse`) … `::end`, `::q Question | a | *b | explication`, `::table` … `::end`.
- Pas de backtick ni de `${` dans le texte.
- Les formules sont affichées par KaTeX 0.16 (licence MIT, `vendor/katex/`). Vérifier qu'elles passent toutes avant de publier.
- Les chapitres lus sont gardés dans `forge_p.r` et passent dans la sauvegarde.
- Les cours complets sont indexés pour l'onglet Demander.
- `::viz nom Légende` insère un schéma interactif dans le texte : un nom de `js/viz.js` (par exemple `transfo`, `cycles`), ou `surface3d` (surface p-v-T en 3D, `js/thermo3d.js`). `surface3d:Tsp` ouvre directement la surface T-s-p.
- Cours complets en ligne : Chimie physique et cinétique (`chimphys`, 8 chapitres) et Thermodynamique appliquée (`thermo`, 11 chapitres, sur le plan du recueil d'exercices UNILU 2025-2026).

## Mes cours, types de problèmes, formules (décembre 2026)

- Au premier passage, l'étudiant choisit ses cours (`forge_p.mine`). L'accueil, la séance du jour et la révision
  ne montrent que ceux-là. On les change dans « Modifier mes cours » (`#/choix`). La sauvegarde garde le choix.
- Cours complet : chaque chapitre commence par ses types de problèmes (`::type … ::fin` : on te demande, ce que
  ça veut dire, ce que tu utilises, la méthode, les pièges, puis les exercices résolus), puis la théorie.
  `#/reco/<cours>` mélange les questions « quel type de problème ? » (`::reco`) de tous les chapitres.
- Formules : `js/math.js` repère les formules écrites en texte (`Q = m·cv·ΔT`) et les fait dessiner par KaTeX,
  chargé dans `index.html`. Le tableau des formules utilise la 3e colonne LaTeX de `formules` dans `content.js`.
