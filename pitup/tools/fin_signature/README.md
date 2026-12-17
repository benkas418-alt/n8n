# Fin de vidéo PitUp : le logo signature animé

Règle du fondateur (13 déc., rappelée le 17 déc.) : **toutes** les vidéos PitUp finissent ainsi.

1. Le P plein apparaît.
2. La flèche monte le long de la tige et entre dans le P.
3. Le mot « PitUp », puis « Le commerce, simplement. », puis pi-tup.com.
4. « Disponible sur », puis les badges App Store et Google Play.

Ne jamais remplacer cette fin par un logo qui apparaît d'un bloc.

## Utilisation

```bash
# depuis la racine du dépôt n8n
python3 pitup/tools/fin_signature/logo_split2.py pitup/shared-assets/icon_white.png <projet>/assets/fin
cp pitup/shared-assets/logo_word_white.png pitup/shared-assets/logo_tag_white.png <projet>/assets/fin/
cp pitup/tools/fin_signature/fin.js <projet>/
```

Dans la page HyperFrames (1080 × 1920, GSAP chargé, police Poppins chargée) :

```html
<script src="fin.js"></script>
<script>
  PitUpFin.mount(document.getElementById("root"), { assets: "assets/fin" }); // option : bg: "#0d1b2a"
  const fin = PitUpFin.add(tl, 18.4); // début de la fin ; renvoie le moment où la carte est complète
  tl.set({}, {}, fin + 1.5);          // garder la carte 1,5 s
</script>
```

Son : un souffle doux quand la flèche part (début + 0,5 s), un pop doux quand elle se cale (début + 1,35 s). Pas de whoosh.

## Contrôle avant livraison

```bash
bash pitup/tools/fin_signature/check_fin.sh <projet>/index.html
```

Le contrôle refuse une page sans `PitUpFin.add` (ou sans l'ancien bloc `#cv` avec `arrow_white.png`).
Testé le 17 déc. : rendu HyperFrames 0.8.181 de 4,5 s, images vérifiées une à une.
