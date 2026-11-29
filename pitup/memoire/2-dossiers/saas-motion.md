# SaaS de motion vidéo (« Bouge », nom provisoire), 29 nov.

## Demande

- « Je veux un SaaS. » Ses réponses : un SaaS de **vidéo de motion** ; livrable demandé : **plan + prototype**.

## Le produit testé

- Le commerçant écrit son nom, son accroche, son offre, son appel à l'action et son numéro WhatsApp. Il choisit une couleur et peut ajouter son logo.
- Il choisit un style : **Rythme** (un mot par temps), **Aplats** (nom fixe, fonds qui changent), **Points** (des points écrivent son nom). Ces styles viennent des motions PitUp déjà faits (`motion-congolais`, `motion-drench`, `motion-p5`).
- Il voit l'animation tout de suite et télécharge une vidéo 9:16 (MP4 ou WebM selon le navigateur).
- Le rendu se fait **dans le navigateur** (canvas + MediaRecorder) : coût serveur quasi nul par vidéo. Vérifié dans Chromium : 3 styles dessinés, enregistrement réussi, aucune erreur.
- Limites du prototype : vidéo muette (la musique et la voix viendront plus tard) ; pas de compte ni de paiement réel.
- Fichier : `pitup/prototypes/bouge-studio.html`. Artifact privé : https://claude.ai/artifact/GGGCpq6gg2jH5wHqUcCHXF

## Plan (hypothèses à vérifier, aucune n'est prouvée)

- Cible de départ : commerces de Lubumbashi qui publient déjà des statuts WhatsApp (boutiques de mode, restaurants, salons, téléphonie, événements). Les boutiques partenaires de PitUp sont le premier vivier.
- Problème : une vidéo propre coûte du temps ou un graphiste ; Canva et CapCut sont gratuits mais demandent de savoir faire.
- Différence à prouver : vidéo prête en 2 minutes, au style d'ici (quartiers, français parlé), paiement Mobile Money, livraison sur WhatsApp.
- Prix affichés pour le test : 5 $ la vidéo, 15 $ le pack de 4 par mois, 25 $ « faite pour toi » avec voix et musique.
- Risque principal : les commerçants préfèrent l'outil gratuit ou ne paient pas d'avance. D'où un test à la main avant de coder le reste.
- Test proposé (2 semaines) : montrer le prototype à 10 commerçants ; fabriquer leur vidéo ; demander le paiement Mobile Money. Seuil pour continuer : au moins 3 sur 10 paient, et au moins 1 en recommande une autre la semaine suivante.

## État

- 29 nov. (plus tard) : **malentendu**. Il voulait une vidéo de motion façon pub de SaaS (`motion-saas.md`), pas un logiciel. Le prototype reste en réserve ; ne pas le relancer sans sa demande.

- 29 nov. : plan et prototype v1 livrés, en attente de son retour.
