# Rue de Lubumbashi en 3D (Blender) + montage HyperFrames

Vidéo « toutes les boutiques en même temps » (17 déc. 2026). Le fondateur a validé le plan et demandé un décor
reconnaissable de Lubumbashi, sans noms de boutiques.

## Ce que montre la scène (`rue_lubumbashi.py`)

- Avenue à deux voies, terre-plein central rayé rouge et blanc, grands lampadaires rouges à deux bras.
- Taxis jaunes qui roulent, bâtiments bas à arcades, rideaux métalliques, balcons en fer forgé.
- Toits en tôle rouges, verts et bleus, manguiers, quelques flamboyants et bougainvilliers, palmiers.
- Au bout de l'avenue : le terril noir et la cheminée de l'usine.
- Dans les vitrines : de vrais articles (photos détourées), tournés vers la caméra.

Trajet de la caméra (30 im/s, 376 images) : l'avenue (0 s), vitrine 1 (4,3 s), vitrine 2 (6,2 s),
traversée au-dessus des voitures, vitrine en face (8,2 s), montée en grue sur la ville (9 à 12,5 s).

## Commandes

```bash
# Blender en module Python (download.blender.org est bloqué dans le cloud) : /home/user/ext/bpyvenv
PCT=25 FRAME=130 python rue_lubumbashi.py essai.png 16            # une image d'essai
PCT=15 FRAMES=0-375 STEP=5 python rue_lubumbashi.py prev/p_ 6     # aperçu du trajet
PCT=50 FRAMES=0-375 python rue_lubumbashi.py anim/f_ 20           # rendu (≈ 20 s par image sur 4 cœurs)
```

- Le rendu reprend où il s'est arrêté : les images déjà faites sont sautées.
- Les objets sont créés en données, pas avec `bpy.ops`, sinon la construction prend plus de 10 min.
- Eevee ne marche pas ici (pas de GPU) : utiliser Cycles.
- Ne pas lancer la voix (VoxCPM) pendant un rendu : les deux vont 5 fois moins vite.
  Mettre le rendu en pause avec `kill -STOP <pid>`, puis `kill -CONT <pid>`.

`CUT` pointe vers les articles détourés (rembg, isnet-general-use). Les photos ne sont pas dans le dépôt.

## Montage (`montage.html`)

- 0 à 12,5 s : le film Blender. Ensuite il rétrécit dans l'écran d'un téléphone plat
  (une seule valeur de progression pilote le film et le cadre).
- Puis : la vraie page produit de pi-tup.com, avec les prix masqués ; un appui sur « Acheter maintenant »,
  qui devient « Commande envoyée » ; du bleu qui grandit depuis le bouton ; et la fin signature (`../fin_signature/fin.js`).
- Les temps (`T`) sont calés sur les mots de la voix (whisper).
- Voix : prises v_1, v_3, v_7, v_9, v_13 placées à 0,3 / 3,85 / 8,6 / 12,5 / 15,4 s.
- Musique : Mixkit « Tonight » (n° 841, licence Stock Music Free), à partir de 52 s.
- Mixage : `motion_mix.py` avec `MM_DEPTH=-12 MM_RIDEMAX=10 MM_LAST_DB=-4`.

## v3 (December 2026): festive avenue, items in relief, real 3D phone

- `scene_v3.py`: Blender scene (Cycles, CPU). Items are reliefs built from each cut-out photo and its depth map (`relief_depth.py`, Depth Anything V2 small). `SHOT=phone` renders the 3D phone shot.
- `rendu_v3.sh`: renders both shots (about 3 h on this machine; frames already on disk are skipped, so a restart resumes).
- `finition_v3.sh`: one colour grade for both shots (`grade.py`), HyperFrames montage, mix at -14 LUFS.
- `montage_v3/index.html`: words, logo and ending. Each line carries its own `data-start`/`data-duration`: stacked GSAP fade-outs left words on screen in the HyperFrames render, even though the timeline looked right in a browser.
- Not committed: renders, voice takes, music, product photos.

## v4 : vitrines seules (19/12/2026)

Le fondateur a demandé de quitter la ville : une devanture à trois vitrines pleines, puis les mêmes articles dans l'appli.

- `scene_v4.py` (avec `helpers.py` et `phone_build.py`) : devanture, socles, portant, guirlande, plan rue (`SHOT` vide) et plan téléphone (`SHOT=phone`).
- `captures_v4.cjs` : captures des pages produits (Jacket cuir, Samba, Air Jordan), prix masqués.
- `rendu_v4.sh` puis `finition_v4.sh` : rendu, étalonnage unique (`grade.py`), montage HyperFrames (`montage_v4/`), son à −14 LUFS.
- Les photos, la voix et la musique restent hors du dépôt.

## v5 : niveau réalisme (20/12/2026)

- `realism.py` (chargé par `scene_v5.py`) : objets scannés Poly Haven (plantes, vases, lampes, pouf, CC0), vrais reflets d'une rue de nuit dans la vitre (HDRI réchauffé), traces sur le verre, halo et frange d'objectif.
- Bords des articles : le relief déborde d'une case et l'alpha de la photo découpe le contour exact (plus d'escalier en pleine résolution).
- Sans carte graphique, une image à ce niveau prend ~7 min : `rendu_v5.sh` calcule 7 plans fixes (110 %, 96 échantillons), `montage_v5/` les anime (poussée lente, une seule façon de bouger), `finition_v5.sh` étalonne, monte et ajoute grain et vignette.
