# Dossier : film « fierté » (émotion d'abord), à partir du 28 nov.

Origine : retour sur la motion v4 (« brouhaha ») et nouvel objectif (`1-essentiel/fondateur.md`) : susciter une émotion qui fait revenir.
L'émotion visée : patriotisme congolais, soutien aux nouvelles technologies peu reconnues au pays, côté pratique de PitUp.

## Proposition (28 nov.), en attente de ses éléments

| Phrase (voix de la sœur, posée) | Image (vraie, nette) |
|---|---|
| « On nous a souvent dit que la technologie, ça venait d'ailleurs. » | Jeune Congolais à son ordinateur (rush `laptop` du collaborateur) |
| « Et pourtant, ici, à Lubumbashi, des Congolais la construisent. » | Gros plans mains, écran, visage |
| « Avec PitUp, une application née chez nous. » | Logo plat seul sur le bleu |
| « Les boutiques de ta ville, dans ton téléphone. » | L'appli dans une main (vrais écrans de pi-tup.com) |
| « Tu commandes, on te livre, et tu paies à la livraison. » | Livreur qui remet un colis, client qui paie |
| « Chaque commande fait grandir une boutique d'ici. » | Commerçante dans sa boutique |
| « Soutenons ce qui se fait chez nous. » | Logo, « Fait à Lubumbashi », fin trait aux couleurs du drapeau, badges |

Style : plans plein écran, couleurs chaudes, rythme calme, petits sous-titres avec un mot clé en capitales (La Méta), une seule musique, 2 ou 3 sons au plus.

## Décisions du fondateur (28 nov.)

- Les phrases sur l'origine sont **à nuancer**. Sa formulation (28 nov.) : « PitUp : une équipe de jeunes Lushois (qui se sont spécialisés en marketing, développeurs…) ».
- Couleurs du drapeau : **oui, discrètement**, seulement sur la fin (ajoutées à la charte, clé `drapeau_rdc_fin_seulement`).
- Musique : il ne sait pas quoi choisir. Proposé : l'instrumental de Tems « Me & U » (R&B posé, chaleureux, artiste africaine), ou une musique originale générée quand les crédits vidIQ reviennent (30 nov.). Higgsfield n'a que des modèles ElevenLabs (exclus).
- Il renvoie la v8 de « Rejoignez-nous » comme modèle de langage visuel : vraies personnes en plein écran, texte sobre en bas à gauche avec un petit trait bleu, appli dans un téléphone sur le bleu, fin « Fièrement congolaise » avec le drapeau.

## En attente

- Sa formulation exacte de ce que PitUp est (qui l'a fondé, où, qui le développe).
- La musique.
- Les rushs : équipe au travail, main qui fait défiler l'appli, livreur qui remet un colis, client qui paie, commerçante partenaire, rue de Lubumbashi de jour. Filmés au téléphone, nets, verticaux, envoyés « en document ».

## Texte de la voix (v1, 28 nov.)

- « On dit souvent que la technologie, ça vient d'ailleurs. »
- « Et pourtant, à Lubumbashi, une équipe de jeunes Lushois a créé PitUp. »
- « Des développeurs, des passionnés de marketing… qui croient en leur ville. »
- « Les boutiques de ta ville, dans ton téléphone. Tu commandes, on te livre, et tu paies à la livraison. »
- « Chaque commande fait grandir une boutique d'ici. »
- « Fièrement lushois. Fièrement congolais. »

Style VoxCPM : « voix posée, chaleureuse et fière, débit calme, bien articulée ».

## Images : pourquoi pas de stock

Les plans Pexels trouvés (livraison, équipe au travail, argent liquide) viennent de Lagos, des États-Unis ou d'Europe. Pour un film sur la fierté lushoise, une image d'ailleurs le contredit. Les rushs du collaborateur sont faits à la maison, en selfie, et ont déjà servi. Décision : ne pas monter de version « approximative ». Préparer voix, musique, écrans de l'appli et fin, puis monter dès que ses plans arrivent.

## Liste de plans demandée (au téléphone, vertical, 1080p ou 4K, 30 i/s, de jour, objectif nettoyé, téléphone appuyé, envoyé « en document »)

1. L'équipe au travail : 2 ou 3 jeunes autour d'un ordinateur. Plans serrés : mains sur le clavier, écran, visages concentrés. Près d'une fenêtre. 5 s par plan.
2. Un membre de l'équipe regarde l'objectif et sourit (plan serré, 3 s).
3. Une main fait défiler pi-tup.com dans un téléphone, dehors, la rue floue derrière.
4. Le livreur PitUp remet un colis : de près, les mains qui se passent le colis.
5. Le client paie au livreur : les mains et les billets seulement (aucun prix lisible).
6. Une commerçante partenaire dans sa boutique, qui range ou sourit (avec son accord).
7. Une rue de Lubumbashi animée, de jour, plan fixe de 10 s (taxis jaunes si possible).
8. Si possible : un vrai drapeau de la RDC qui flotte (sinon, drapeau dessiné à plat).

## Maquette sonore (28 nov.)

- Livrée : `PitUp-Fierte-maquette-sonore.m4a`, 29,4 s, −14,1 LUFS. Voix et musique seulement, pour valider l'émotion avant le tournage.
- Prises : b0_3, b1_3, b2_3, b3_3, b4_2, b5_2. Silences entre phrases : 0,55 à 0,95 s (rythme calme).
- Piège de prononciation : « lushois » est lu « lu-ssois » ou « ly-chois ». Écrire **« louchois »** dans le texte donné à VoxCPM ([luʃwa], comme à Lubumbashi). Vérifié avec `phones.py`.
- Musique : instrumental de Tems « Me & U » (voix retirées par demucs), à partir de 36,5 s. Le morceau s'étoffe vers 40 s, donc la montée arrive sur « Et pourtant, à Lubumbashi… ». −18 dB sous la voix, −8 dB après la dernière phrase.

## Maquette sonore v2 (28 nov.) : le fil explicatif

- Retour sur la v1 : « on perd le fil… comment est-ce qu'on est arrivé aux commandes ? »
- Texte v2 (constat → qui → leur idée → ce que ça change pour toi → comment → ce que ça apporte → fierté) :
  - « On dit souvent que la technologie, ça vient d'ailleurs. »
  - « Et pourtant, à Lubumbashi, une équipe de jeunes Lushois a créé PitUp. »
  - « Des développeurs, des passionnés de marketing… qui croient en leur ville. »
  - « Leur idée est simple : réunir les boutiques de Lubumbashi dans une seule application. »
  - « Pour que toi, tu puisses tout trouver depuis ton téléphone. »
  - « Tu choisis ce qui te plaît, tu commandes, et on te livre chez toi. »
  - « Et tu paies seulement à la livraison. »
  - « Chaque commande fait grandir une boutique d'ici… et une technologie d'ici. »
  - « Fièrement lushois. Fièrement congolais. »
- Prises : c0 = b0_3, c1 = b1_3, c2 = b2_3 (de la v1), c3_0, c4_1, c5_2, c6_1, c7_0, c8 = b5_2.
- Silences : 0,3 à 0,35 s dans une même idée, 0,75 à 0,95 s entre deux idées.
- Livrée : `PitUp-Fierte-maquette-sonore-v2.m4a`, 37,5 s, −14,0 LUFS. Whisper entend tout le texte.
- Plans à prévoir pour les deux nouvelles phrases : « réunir les boutiques… » (plusieurs boutiques partenaires, ou l'écran des boutiques de l'appli) ; « tout trouver depuis ton téléphone » (main qui fait défiler l'appli).

## Maquette sonore v3 (28 nov.) : voix naturelle et régulière

- Retour sur la v2 : ralentissements (« fait la fille douce »), ponctuation mal respectée en début et fin de phrase, vitesse irrégulière.
- Calibrage : avec le même calcul (syllabes / durée de la phrase), ta sœur parle en vrai à 5,1 syllabes/s en médiane (4,2 à 5,6), mesuré sur sa vidéo TikTok. L'ancien repère de « 6 à 8 » venait d'un autre calcul. Le défaut de la v2 était l'écart entre les phrases (7,2 puis 3,9 à 4,5).
- Recette :
  - consigne « voix naturelle, directe et dynamique, débit vif et régulier, bien articulée, avec le sourire » ;
  - pas de points de suspension ;
  - 5 à 11 prises par phrase ;
  - plages de vitesse par phrase dans `audio/fi3/script.json` (environ 5 à 6,5) ;
  - contrôle des phonèmes avec `phones.py`.
- Prises : c0_1, c1_1 ([luʃwa] ; c1_0 disait « lu-swa »), c2_3, c3_1, c4_6, c5_10, c6_1 (« seulement à la » net ; c6_4 avalait le « l »), c7_1, c8_0 ([luʃwa]).
- Silences resserrés : 0,25 à 0,6 s, 0,8 s avant « Fièrement ».
- Livrée : `PitUp-Fierte-maquette-sonore-v3.m4a`, 34,8 s, −14,1 LUFS ; Whisper entend tout le texte.

## Maquette sonore v4 (28 nov.) : première phrase posée, signature

- Retour sur la v3 : première phrase « pressée » par rapport au reste ; ajouter « PitUp, le commerce, simplement » après « Fièrement… ».
- Première phrase : c0_0 (5,3 syllabes/s, finit sur un point net) au lieu de c0_1 (6,8). c0_3 écartée : elle finit en suspens.
- Signature : seule, « Pit-ap, le commerce, simplement. » rate son premier mot dans 6 prises sur 6 (« Étape », « qui tapent »). Générée **enchaînée** : « Fièrement louchois. Fièrement congolais. Pit-ap, le commerce, simplement. » → correcte dans 5 prises sur 8. Retenue : c9_2 ([luʃwa] et [pitap] complets, la plus fluide). Leçon : un nom propre en tout début de génération est mal dit, il faut le mettre au milieu d'un souffle.
- Livrée : `PitUp-Fierte-maquette-sonore-v4.m4a`, 37,7 s, −14,1 LUFS ; Whisper entend tout, signature comprise.

## Maquette sonore v5 (28 nov.) : ouverture « Afrique »

- Ouverture demandée par le fondateur, mot pour mot : « En Afrique, beaucoup pensent encore que la technologie n'est que pour les Blancs. » (il a d'abord refusé « on dit souvent », puis corrigé ma proposition « vient des Blancs »).
- Prise : c0_2 (5,1 syllabes/s, 201 Hz, comme le reste). Autres prises inchangées : c1_1, c2_3, c3_1, c4_6, c5_10, c6_1, c7_1, c9_2.
- Livrée : `PitUp-Fierte-maquette-sonore-v5.m4a`, 39,2 s, −14,1 LUFS ; Whisper entend tout le texte.

## Film v1 (28 nov.) : la voix v5 illustrée avec des plans libres de droits

- Demande : « Maintenant on passe à la vidéo (comble avec des vidéos libres de droits pour les illustrations) », après validation de la v5 (« C'est bon »).
- Script : `pitup/tools/build_fierte.py` (rendu par `livrer.sh … --musique tems:36.6`). 39,55 s, 0 erreur de charte.
- Plans (Pexels, licence gratuite avec usage commercial, téléchargés par `pexels.com/download/video/ID/`) ; chaque plan montre ce que dit la voix, et aucun plan n'est utilisé deux fois :

  | Voix | Plan |
  |---|---|
  | « En Afrique, beaucoup pensent… » | 40401159, ville africaine vue du ciel |
  | « …une équipe de jeunes lushois… » (légende « Une équipe de jeunes **Lushois.** ») | 9365197, l'équipe autour d'un ordinateur |
  | « Des développeurs… » | 9365197 en gros plan (zoom 1,45) |
  | « …des passionnés de marketing… » | 7534592, post-it « Marketing plan » |
  | « …qui croient en leur ville. » | 27165160, femme dans la rue |
  | « Leur idée est simple : réunir les boutiques de Lubumbashi » | 37409117, couturière à sa machine |
  | « …dans une seule application » | fond bleu + téléphone sur la page d'accueil de pi-tup.com |
  | « …tout trouver depuis ton téléphone » | 9305514, une femme tend son téléphone ; la vraie appli est incrustée sur l'écran suivi (`work/screen_track.json`) |
  | « Tu choisis… tu commandes » | fond bleu + téléphone : boutique, puis fiche produit au mot « commandes » |
  | « …et on te livre chez toi » | 8992550, livreur |
  | « …et tu paies seulement à la livraison » | carte « Paiement à la livraison. Tu paies quand tu reçois ta commande. » |
  | « Chaque commande fait grandir une boutique d'ici… » | 34717919, commerçante à son étal |
  | « …et une technologie d'ici. » | 9365192, jeune développeur souriant |
  | « Fièrement lushois. Fièrement congolais. » | drapeau de la RDC dessiné à plat, qui flotte et **remplit tout l'écran** (pas de bande sombre autour) |
  | « PitUp, le commerce, simplement. » | carte de fin bleue : icône, mot, slogan, trait aux couleurs du drapeau, « Fait à Lubumbashi », « Disponible sur », badges, pi-tup.com |

- Étalonnage commun (chaud, léger vignettage) et lente avancée de 1,00 à 1,06 sur chaque plan, pour que les images de sources différentes aillent ensemble.
- Son : voix v5, Tems « Me & U » instrumental à partir de 36,6 s (déjà utilisé dans commande-livraison et motion acheteurs : à signaler), un seul bruitage (sub) sur la carte de fin.
- Corrections faites avant livraison : légende de l'appli qui passait derrière le téléphone (supprimée) ; couturière et équipe montrées deux fois (remplacées par 34717919 et 9365192) ; drapeau posé sur un fond bleu nuit (contraire à la règle « pas de fond sombre », agrandi pour remplir l'écran).
- Limites dites au fondateur : plans de stock pas tournés à Lubumbashi ; vrais noms de boutiques visibles dans les captures de l'appli ; droits de la musique si la vidéo est sponsorisée. Ses propres plans restent préférables.
