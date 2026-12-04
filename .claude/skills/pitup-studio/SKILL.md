---
name: pitup-studio
description: Chef d'orchestre éditorial de PitUp. À charger en premier pour toute vidéo courte, pub, Reel, TikTok, Short, carrousel ou légende PitUp, avant d'écrire une ligne de script. Dit quelle compétence sert à quelle étape (angle, accroche, histoire, rétention, image, son, appel à l'action, légende, analyse des statistiques) et dans quel ordre, avec les règles de PitUp qui priment sur les compétences génériques.
---

# Studio de contenu PitUp

Ce fichier ne remplace aucune compétence. Il dit laquelle ouvrir, quand, et ce qui l'emporte en cas de désaccord.

## Ce qui prime toujours

1. Les règles du fondateur : `pitup/memoire/1-essentiel/regles.md`, puis `fondateur.md`, puis le dossier de la vidéo dans `2-dossiers/`.
2. Les compétences PitUp : `pitup-content-engine` (stratégie), `pitup-motion` (image), `pitup-son` (son), `pitup-apprentissage` (noter chaque retour).
3. Seulement ensuite les compétences génériques ci-dessous. Elles sont écrites pour des créateurs anglophones : on en garde la méthode, jamais les exemples ni les tics.

Interdits qui annulent un conseil générique : aucun prix ni promo (donc pas de prix barré, de code promo, de compte à rebours de soldes), seul chiffre « +100 boutiques locales », aucune phrase qui commence par « PitUp », pas de « disponible dès maintenant », pas de liste numérotée, de pastilles d'étapes ou de petites cartes à point bleu à l'écran, pas de fausse urgence ni de question artificielle.

## Les étapes et leurs outils

| Étape | Question | Compétences |
|---|---|---|
| 1. Objectif | Qui doit faire quoi après la vidéo (télécharger, commander, inscrire sa boutique) ? | `pitup-content-engine`, `viral-psychology-strategist` |
| 2. Idées et angles | Quel angle concret, tiré de Lubumbashi, que personne n'a encore montré ? | `viral-short-form-ideas`, `ig-viral` (fichier de références classé par rapport à la moyenne du compte), `competitor-research` |
| 3. Accroche (0–3 s) | Image + phrase + texte à l'écran qui arrêtent le pouce | `viral-hooks` (accroche en 3 couches), `hook-formulas` (100 formules), `storytelling-hooks`, `virality` ; juger avec la grille de `viral-hooks` (`ig-reel/hookscore.py` ne lit que l'anglais : inutilisable en français) |
| 4. Histoire | Tension, montée, révélation ; une idée par phrase ; une boucle ouverte qui se ferme à la fin | `storytelling-hooks` (6 leviers), `viral-short-form` (accroche, montée, révélation, appel à l'action) |
| 5. Rythme et rétention | Où le spectateur décroche-t-il ? Rien de plus long que ce qu'il faut | `ig-reel/beats.py` (minutage des phrases), `viral-tiktok-content`, `viral-instagram-reels`, `viral-youtube-shorts`, `short-form-video` |
| 6. Image | Ce que l'on voit dit la moitié du message | `pitup-motion`, puis `motion-art-direction`, `motion-doctrine`, `saas-motion-video`, `product-launch-motion`, `motion-kit`, `atelier-typography-and-layout` |
| 7. Son | Voix, musique, 2 ou 3 bruitages sur de vrais gestes | `pitup-son` |
| 8. Appel à l'action | Une seule demande, facile, qui découle de l'histoire | `conversion-copywriting-engine`, `viral-captions-and-ctas` |
| 9. Légende et publication | Première ligne visible, une demande, mots de recherche | `ig-caption` (`caption.py`), `viral-captions-and-ctas` ; `ig-human` pour retirer les tics de texte généré |
| 10. Contrôle | La vidéo tient-elle ses promesses ? | `atelier-critique`, `livrer.sh`, images du fichier final |
| 11. Après publication | Qu'est-ce qui a marché, qu'est-ce qu'on arrête ? | `ig-audit`, `retention-audit` |

Carrousels : `carousel-narratives`, `ig-carousel`. Pubs payantes : `ad-copy-generator` (sans prix). Calendrier : `ig-plan`, `content-calendar` (on prépare, on ne publie jamais sans son accord).

## Ce qu'aucun outil ne sait

Une note d'accroche, une « formule virale » ou un avis de compétence sont des hypothèses. Les seules preuves sont les statistiques de ses vidéos : durée moyenne de visionnage, taux de complétion, courbe de rétention seconde par seconde, partages, enregistrements, commentaires, et surtout commandes et inscriptions de boutiques. Les lui demander après chaque publication, les ranger dans `pitup/memoire/2-dossiers/statistiques.md` et comparer chaque vidéo à la moyenne de son compte.

## Doublons connus

- Accroches : `viral-hooks` donne le cadre, `hook-formulas` des formules, `storytelling-hooks` la psychologie. Choisir l'accroche avec les trois, la noter une seule fois.
- Format court : `short-form-video` (iart) parle de montage ; `viral-short-form` d'écriture. La version « marketing-skill » (rendu et publication automatiques) n'est pas installée.
- `content-calendar` et `ig-plan` prévoient des publications : rien ne part sans validation.
