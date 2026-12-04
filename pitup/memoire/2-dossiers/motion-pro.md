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
