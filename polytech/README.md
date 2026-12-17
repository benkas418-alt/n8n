# Forge — Polytech Métallurgie

Application web installable (PWA) pour comprendre les cours de la Faculté Polytechnique, option métallurgie.
Statique, sans étape de construction, fonctionne hors ligne.

## Ce qu'elle fait

- **Cours** : 5 leçons (cristallographie, diagramme Fe-C, essai de traction, thermodynamique appliquée,
  électrométallurgie du cuivre). Chaque leçon : animation que l'on manipule, explication pas à pas,
  formules, points à retenir, quiz corrigé, lecture à voix haute (voix du téléphone, gratuite).
- **Demander** (façon NotebookLM) : recherche dans les leçons et dans les cours ajoutés (BM25, sur l'appareil).
  Sans clé IA : les passages qui répondent, avec la page. Avec une clé Gemini gratuite : explication simple
  qui cite ses sources [1], [2].
- **Réviser** : cartes mémoire avec répétition espacée (1, 3, 7, 14, 30 jours).
- **Mes cours** : import de PDF (texte, pas les scans) ou de texte collé, gardés dans IndexedDB.

## Lancer en local

```bash
cd polytech
python3 -m http.server 8080   # puis ouvrir http://localhost:8080
```

## Tester

```bash
cd polytech
NODE_PATH=$(npm root -g) node test/e2e.mjs   # 23 vérifications, l'IA est simulée
```

## Mise à jour

Changer `VERSION` dans `sw.js` à chaque changement de fichier, sinon les téléphones gardent l'ancienne version.

## Limites connues

- Le programme officiel du Bac 2 (UNILU) n'a pas été trouvé en ligne : les leçons couvrent les sujets
  standard ; les cours exacts viennent de ce que l'étudiant importe.
- Diagramme Fe-C simplifié (lignes droites, zone δ omise).
- La clé Gemini est stockée sur l'appareil, en clair, dans `localStorage`.
- pdf.js 4.10.38 (Apache-2.0) est copié dans `vendor/pdfjs/`.

## Outils vidéo et idées (17 décembre 2026)

- **Vidéo de cours → texte** : le skill `watchreel` (dans `.claude/skills/`) transcrit une vidéo de cours.
  Coller le texte dans « Mes cours ». Vérifier les chiffres et les unités : la transcription peut se tromper.
- **Sujet → vidéo d'explication** : `Vincentwei1021/anything2explainer` (licence non commerciale :
  permis pour Forge, jamais pour PitUp). Pas installé : sa voix ne parle que chinois ou anglais.
  À cloner à la demande pour une vidéo de cours en anglais.
- **Animations de maths et de physique** : Manim (`ManimCommunity/manim`, MIT, Python) fait des
  vidéos à la façon 3Blue1Brown. Utile pour une courbe de traction ou le diagramme Fe-C animé.
  Les animations de Forge restent en JavaScript dans la page, pour fonctionner hors ligne.
- **Idée vue dans un reel (ahaboard.ai)** : l'étudiant envoie la photo d'un exercice, l'appli dessine la
  solution étape par étape avec la voix. Forge a déjà les animations et la lecture à voix haute ; une
  version « photo d'exercice → solution guidée » avec la clé Gemini gratuite serait la suite logique.
