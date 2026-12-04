# Motion « juste pro » (4 déc.)

## Demande

Après la Motion 3D v2 : « Bon, un autre style de motion avec la même voix et tout. Pas comme ça. Pas 3D, 3D, 3D, 3D à fond. Hein. Non. Un motion juste pro. »

- Même voix : v9 (`scratchpad/audio/s7/voice.json`), 6 phrases, 25 s.
- Autre style : sobre, pas de pièce ni d'objets 3D.

## Recette (v1)

- Fabrication : `pitup/tools/build_pro1.py` + `pitup/tools/pro1_scene.js`. Projet : `scratchpad/hf/videos/pitup-pro1`.
- Fond blanc, en-tête fixe (logo + « Lubumbashi · +100 boutiques locales ») : la marque est là dès la 1re seconde.
- Texte : chaque mot sort de son propre masque quand la voix le dit (Poppins 700). Un mot clé par idée : boîte bleue (« Lubumbashi », « appli ») ou italique bleu Instrument Serif (« d'ici »). Chaque idée part vers le haut avec un léger flou.
- Images réelles :
  - A : rangée de logos de boutiques + pastille « Boutiques de Lubumbashi » ;
  - B : un produit réel par catégorie dite, avec sa boutique (Soulier d'or, MekorStore, Natty boutique, KY SHOP Accessories) ; les cartes sont aspirées dans le téléphone ;
  - C-D : le téléphone `phone()` de launch3 (via `phone3d.py`), juste incliné ; écran Marché, puis la page du maillot RDC, appui sur « Acheter maintenant » (954,2443), feuille « Commande envoyée à MekorStore » ;
  - « nous » : carte « Livraison en cours, MekorStore → chez toi », le trajet se dessine ;
  - E : carte boutique MekorStore, deux notifications « Nouvelle commande », une courbe de croissance sans chiffre ;
  - F : icône + logo texte, « le commerce, simplement. », badges des stores.
- Son :
  - musique : version instrumentale de LINKEDIN (demucs, 62 premières secondes), calée pour que la reprise (25,30 s du morceau) tombe sur « Aujourd'hui » ; `--musique linkedin:17.08` ;
  - 2 bruitages Mixkit : clic sur l'appui (−4 dB), pop sur « Commande envoyée » (−4 dB) ; musique −7 dB sous chacun ;
  - `MM_DEPTH=-24`, et la musique remonte de 7 dB après la dernière phrase, sous le logo (`OUTRO_DB`).

## Pièges rencontrés

- La voix v9 est dense (presque pas de silences) : la dynamique du mélange plafonne vers 9 dB, quel que soit le creusement sous la voix (−20, −24, −26 : 8,7 à 8,9 dB ; sans suivi du niveau, pire : 7,3 dB). Ce qui la fait passer au-dessus de 10 dB : laisser la musique monter à la fin, sur le logo (+7 dB : 10,1 dB).
- 1er rendu bloqué par la charte : fond de pastille #e6f2fa (pris #e4eef7), textes à 96 et 84 px (échelle 34/55/89/144/233 : tout à 89). À 89 px, « le commerce, simplement. » touche les bords : slogan sur deux lignes.
- Voir aussi `3-atelier/outils.md` : `preview_tl.cjs`, `seek(t, false)`, `y:0` dans les `fromTo`.

## Livraisons

- v1 livrée le 4 déc. : `PitUp-Motion-Pro-v1.mp4`, 25,0 s, 1080×1920, −14,9 LUFS, crête −1,4 dB, dynamique 10,1 dB, charte 0 erreur 0 attention. 10 images du fichier vérifiées (texte calé, produits, téléphone et « Commande envoyée », boutique, logo et badges).
- Description livrée :

> À Lubumbashi, ce que tu cherches est dans une boutique d'ici 👇
>
> 👟 Chaussures, maillots, parfums, lunettes : +100 boutiques locales réunies dans une seule appli.
> 📱 Tu choisis, tu commandes, nous livrons chez toi.
> 🏪 Tu as une boutique ? Chaque commande fait grandir ton commerce. Rejoins-nous.
>
> Une appli créée par des jeunes lushois 🇨🇩
>
> 📲 Télécharge l'appli PitUp sur Play Store ou App Store.
> 💬 Écris en commentaire ce que tu cherches à Lubumbashi.
>
> #Lubumbashi #RDC #Congo #Lushi #PitUp

## v2 (4 déc.) : prononciations corrigées

Retour : « Vérifier les prononciations de mots : chaque,... Si possible reprenons. »
- Contrôle aux phonèmes (`phones.py`) de chaque prise ; whisper ne voit pas ces fautes (il retombe sur le mot attendu).
- « Chaque » (w_1) : « ʃ a k a k o m », une voyelle en trop. Remplacé par `s7/v_12` (même lot, propre : « ʃ a k ɔ m ɑ̃ », 5,9 syll./s, 208 Hz).
- « créée » (v_7) : « k e », sans le r. Nouvelle prise `s8/r_2` (« k ʁ e e », 5,5 syll./s, 218 Hz, comme v_7). Résultat moins net sur une fenêtre courte : la reconnaissance des sons est instable sur 0,5 s.
- « simplement » (w_4) : « s ɑ̃ p l ə m ɑ̃ ». Écrit « sim-plement », VoxCPM donne « s ɛ̃ p l ə m ɑ̃ » (`s8/r_7`), mais whisper entend « Téléchargez » dans cette prise (piège connu). Donc collage dans le silence après « commerce, » : début de w_4 (0–2,40 s) + « simplement » de r_7 (2,86 s à la fin, −3,2 dB, fondu 20 ms) = `s9/fin.wav`, contrôlé « … k o m ɛ ʁ s s ɛ̃ p l ə m ɑ̃ ».
- Voix : `scratchpad/audio/s9/voice.json`. Vidéo 25,4 s, dynamique 12,2 dB.
- Recette : pour un mot mal dit en fin de phrase, après une pause, recoller seulement ce mot plutôt que refaire la phrase.
- Livrée le 4 déc. : `PitUp-Motion-Pro-v2.mp4`, 25,4 s, −14,8 LUFS, crête −1,0 dB, charte 0 erreur 0 attention ; 7 images du fichier vérifiées. Description : la même que la v1.

## v3 (4 déc.) : sans petites cartes

Retour : « tu utilises un point bleu, tu les mets dans une petite carte […] C'est ça qui rend ce côté générique IA. »
- Fabrication : `pitup/tools/build_pro2.py` + `pro2_scene.js` (projet `hf/videos/pitup-pro2`), même voix (`audio/s9/voice.json`) et même son.
- Enlevé : la pastille « Boutiques de Lubumbashi », la grille de 4 cartes produits, la carte « Livraison en cours », la carte boutique et les 2 notifications à point bleu, la feuille « Commande envoyée ».
- À la place : chaque produit seul, détouré, 560 px de haut, sur son mot, avec le nom de sa boutique en petit dessous ; le dernier part dans le téléphone. Le bouton « Acheter maintenant » devient lui-même « Commande envoyée ». La boutique : son logo rond grandit à chaque mot (« commande » puis « grandir ») et une courbe bleue monte derrière, sans carte.
- 1er rendu v3 regardé avant envoi : le logo Ray-Ban se lisait sur les lunettes agrandies (interdit : logo de grande marque visible ; déjà là en petit dans v1-v2). Logo effacé par `cv2.inpaint` dans `assets/prod/rb3.png` du projet pitup-pro2 ; image source de 371 px : lunettes réduites à 420 px de haut pour rester nettes. Un produit sort maintenant 0,3 s avant le mot suivant (le nom de la boutique précédente restait visible sous le suivant).
- Leçon : agrandir un produit = revérifier marques et netteté ; ce qui passe en vignette ne passe plus en grand.
- Livrée le 4 déc. : `PitUp-Motion-Pro-v3.mp4`, 25,4 s, −14,8 LUFS, crête −1,0 dB, charte 0 erreur 0 attention ; 11 images du fichier vérifiées (lunettes sans logo). Description : la même que la v1.

## v4 A et B (4 déc.) : deux accroches

Détail dans `2-dossiers/studio-contenu.md` (section « Accroches proposées »). A : Dubaï barré puis Lubumbashi. B : le marché, la chaussure sur « ta paire ». Même suite que la v3.

## Version retenue (4 déc.)

`PitUp-Motion-Pro-v7-musique.mp4` validée (« C'est bon »). Détail des v4 à v7 dans `2-dossiers/studio-contenu.md`.
