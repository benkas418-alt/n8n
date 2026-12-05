# Motion « collage » : l'objet, puis l'appli qui le vend (5 déc.)

Origine : deux liens Instagram envoyés le 5 déc. (MhdLabss et shiro_sns01, analyse dans `references-motion.md`). Il a demandé : « Fais un essai par rapport aux vidéos, et vois ce qu'on peut récupérer dans les dépôts GitHub. »

## Idée (interprétation de la référence MhdLabss)
- Un vrai article de boutique, en relief 3D, posé dans une affiche imprimée (papier crème, bande de texte, trame, scotch). Ensuite, on voit la vraie appli, avec un curseur qui ouvre la boutique et touche « Ajouter au panier ». Enfin, une carte « Vue » passe de « Vitrine » à « Colis » : la photo devient un dessin au trait et entre dans un carton dessiné.
- Sens de chaque partie : l'affiche montre que l'article d'une boutique d'ici mérite une belle mise en page ; l'appli montre où le trouver ; le colis dit la livraison (« Livrée chez toi. ») ; la fin montre la marque.

## Articles (vrais, catalogue pi-tup.com)
- Les vestes en cuir de **GG Business** (Lubumbashi), retrouvées le 5 déc. par la recherche « veste en cuir » (`work/s7/cut/vcuir.png`). Seule boutique nommée, parce qu'elle est vérifiée.
- Les baskets en cuir brun (`cuirbrun.png`, p108) et le jean noir (`jean.png`, « Jeans homme »).
- Captures de l'appli : script `scratchpad/mhd/find2.cjs` (Playwright, téléphone 390 × 844 × 3). Les prix sont masqués dans la page avant la capture (règle : pas de prix). « Ajouter au panier » demande la connexion : le film s'arrête donc sur le clic.

## Fabrication
- Reliefs : `depth_maps.py` + `height_maps.py`, puis `pitup/tools/b3d_relief_turn.py` (relief fermé qui pivote, fond transparent, 16 images de 800 px, environ 11 s par image). Le rendu « Standard » garde les couleurs de la photo (AgX les délavait).
- Page HyperFrames : `scratchpad/hf/videos/pitup-mhd/`. Mouvements « à 12 images par seconde » (`steps()`), petit tremblement de ± 2 px, bord blanc « coupé aux ciseaux » (drop-shadow blancs), trame en `radial-gradient`. Polices de la charte seulement (Poppins 800 pour les bandes ; Anton, plus proche de la référence, n'est pas dans la charte).
- Son : le couplet du remix « Olise » à partir de 39,8 s (le passage qu'il avait choisi le 7 nov.), coupes sur les temps (1,45 / 2,68 / 3,91 / 4,52 / 5,77 / 7,84 / 11,13 s). Bruitages Mixkit : 2 clics (5,14 et 6,58 s) et un « toc » au passage vers le colis (8,67 s), placés de 3 à 8 dB au-dessus de la musique. Le remix a déjà servi dans « Paie à la livraison » (7 nov.) : à lui signaler.

## Dépôts GitHub récupérés (`/home/user/ext/video3`)
- `mg-styles-15` (MIT) : la méthode de travail (idée → images clés → mouvement → son → contrôles → autocritique) et la grille de notation `rubric.md`, utilisées pour cet essai. Le prompt `06-collage.md` a donné les règles du style collage.
- `lemo-opuscar` : code MIT ; guides de style CC BY-NC, avec une permission ajoutée de les suivre pour ses propres films, même commerciaux. Styles utiles : vintage-collage, silkscreen-poster, risograph, living-screencast, glass-product. Le personnage Clawd est exclu.
- `ClaudeAnimationBase` (MIT) : p5.js + p5.brush, rendu peint à la main. Pour plus tard.
- `PDoomVideo` : pas de licence. Lecture seulement, rien réutilisé.
- Recueils de prompts (`awesome-opus5-5-videos` MIT, `awesome-claude-5-5-videos` CC-BY-4.0, `opus-video-prompts` sans licence) : idées seulement.
