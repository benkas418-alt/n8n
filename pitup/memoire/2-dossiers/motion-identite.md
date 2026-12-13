# Dossier : motion identitaire « Congolais, … » (10 déc. 2026)

**Demande** : un motion sur l'identité congolaise et son histoire avec la technologie, qui aboutit à PitUp. Voix off, plans et images libres de droit. Style voulu : celui de la pub « Rejoignez-nous » (vrais plans plein écran). Les images doivent refléter l'environnement africain.

**État** : v2 livrée le 10 déc. (33,2 s), **non retenue** le même jour : recette de « Rejoignez-nous » recopiée (mêmes plans), images qui ne s'expliquent pas (feu tricolore, coupure de presse), trop de faits historiques. Le script « robots de circulation » (v3 proposée par écrit) a été refusé : il fallait le passer au crible de ses outils de rétention et ne pas lui demander de valider un brouillon. **v3 « cobalt » (28,6 s, 11 déc.) non livrée** : 6/10 à la relecture indépendante (carte dessinée, fond sombre à halo, logo trop tardif, mots à l'écran trop nombreux, téléphone HTML trop petit). Le fondateur a demandé pourquoi Blender n'était pas utilisé : **v4 Blender livrée le 11 déc.** (28,6 s, même voix, même musique), après relecture indépendante 7/10 puis **8/10**, en attente de son retour. La v1 (motion typographique sur fond clair) n'a jamais été envoyée.

## v6 « le tour du monde, le tour de la ville » (livrée et validée le 13 déc. : « OK la vidéo »)

Relectures indépendantes : 6,5/10 (prix « 0.90$ » sur un panneau, logo dans la zone masquée par TikTok, carton de fin de 4 s, supermarché sur « Tu choisis »), puis 8/10 et 7/10 en rétention après corrections (grille OpenMontage 4/4, accroche virality 5,5/8). Ensuite, le téléphone plat a été remplacé par le téléphone 3D de Blender (plan D de `b3d_identite.py`, fond bleu PitUp) après sa remarque. 21,2 s, −14,5 LUFS, musique Mixkit 614 déjà utilisée dans la v3 (non publiée). Reste perfectible : l'accroche avant 3 s, aucun plan de remise du colis contre paiement, l'archive des mineurs (1,4 à 2,4 s) à faire trancher, la moto à confirmer (interdite dans `regles.md`).

Mise à jour du 12 déc. : accord des créateurs confirmé par le fondateur ; filigranes retirés par recadrage (avenue au crépuscule, « DIRECTED BY DJEUDY ») et reconstruction `demark.py` (« 243 » sur la moto). Voix retenue : t0_0 (accroche écrite « Loubouumbachi » pour la prononciation), s1_2, s2_2, s3_0, s4_0, s5_0, 20,8 s. Montage : 15 plans de 1 à 1,6 s, texte de 1 à 3 mots calé mot à mot, logo dès la première image, carton de fin à 18,7 s, crédits retirés de l'écran (dans la description). Mix −14,2 LUFS.
- Après la relecture 5,5/10 de la v5 (récit d'« exportation » qui ne colle pas à une appli locale, contresens sans le son, plans pas de Lubumbashi), nouveau texte : « Lubumbashi, ton cuivre a fait le tour du monde. / Mais pour une chemise, tu fais encore le tour de la ville. Sauf avec Pit-ap. / Des jeunes d'ici ont mis les boutiques de Lubumbashi dans ton téléphone. / Tu choisis, on te livre, et tu paies à la livraison. / Le cuivre partait. Maintenant, ce sont les boutiques qui viennent à toi. / Pit-ap, le commerce, simplement. » Même ressort que sa vidéo à 1,6 K (interpeller Lubumbashi avec un vrai problème de la ville).
- **Ses rushes de Lubumbashi (12 déc.)** : 5 vidéos envoyées dans le chat, toutes **1024 × 576 (ou 576 × 1024), environ 1 Mb/s**, téléchargées de TikTok : filigranes TikTok et de créateurs (dont « DJEUDY » en plein milieu d'un plan de moto, retiré). Sa consigne : « Uniformise le color grading et sélectionne des plans clairs (haute et bonne résolution) ». Les fichiers ne contiennent aucune image en haute définition : on prend les plus nets (mesure de netteté sur une image toutes les 2 s) et on recadre en vertical, ce qui agrandit environ 3 fois.
- Plans retenus : stade (vue aérienne), terril dans la brume, archive des mineurs au wagonnet (noir et blanc), gare et locomotive, rue (4×4 blanc), magasin de vêtements (allée, puis main qui prend un t-shirt), cathédrale et carrefour vus du ciel, deux jeunes dans la rue, supérette, avenue au coucher du soleil, avenue vue d'en haut au crépuscule.
- Étalonnage : `match_grade.py` sur tous les plans en couleur (même exposition, même balance), puis un seul réglage chaud commun ; l'archive reste en noir et blanc chaud. Scripts : `scratchpad/ident6/cut.sh`.
- **Droits** : ces vidéos appartiennent à des créateurs TikTok. Leur accord est nécessaire avant une publication commerciale (même point ouvert que pour « Rejoignez-nous »).

## v5 « ce qui sort de chez toi » (11 déc. soir, après le refus de la v4)
- **Refus de la v4** (ses mots) : « c'est pas encore ça » ; couleurs et étalonnage, images ; Blender utilisé « pour tout et rien » ; le récit de la voix pas maîtrisé ; toujours mesurer l'indice de rétention et la note de viralité. À sa question, il a choisi : outil = **OpenMontage** (installé dans `/home/user/ext/OpenMontage`, AGPL, ne jamais copier son code dans le dépôt ; le dépôt `Open-Montage/OpenMontage` est un faux) ; ce qui ne va pas dans le récit = **le texte**.
- **Texte v5** (≈ 77 mots, 27 s) : « Toi qui vis à Lubumbashi, le monde entier marche avec ce qui sort de chez toi. / Le cuivre. Le cobalt. Et maintenant, Pit-ap. / Pendant cent ans, nos minerais partaient, et la technologie revenait d'ailleurs. / Aujourd'hui, des jeunes de Lubumbashi la fabriquent eux-mêmes : une appli qui met les boutiques de la ville dans ton téléphone. / Tu choisis, on te livre, et tu paies à la livraison. / Ce qui sort de chez nous, maintenant, c'est aussi la technologie. / Pit-ap, le commerce, simplement. » Prises retenues : s0_1, s1_0, s2_2, s3_2, s4_0, s5_0, s6_0 (3 prises par phrase, VoxCPM2).
- **Plans** : place de Lubumbashi (Thielemans, poussée rapide dès l'image 0) → cuivre en fusion (Pexels 33939016, l'image forte avant 3 s) → minerai de cobalt sur dégradé bleu PitUp → dos du téléphone PitUp (Blender A) → **archive Gécamines : terril et cheminée de Lubumbashi** (Commons, domaine public) → usine (32386621) → les deux jeunes (6986946) **en noir et blanc qui passe en couleur sur « Aujourd'hui »** → jeune au portable (9198421 recadré) → appli et fiche (Blender B) → livreur (7362657) → minerai + téléphone (Blender C) → carton de fin.
- **Étalonnage** : deux réglages seulement. Passé = noir et blanc chaud avec grain ; présent = « cinematic_warm » d'OpenMontage (même chaîne ffmpeg pour tous les plans). Script : `scratchpad/ident5/prep.sh`, `prep2.sh`.
- Blender : 8,4 s sur 30 (téléphone, appli, minerai + téléphone), le reste en vrais plans.
- Son : même musique Mixkit 614 que la v4 (coup sur « Aujourd'hui »), souffle à 2,22 s, pop à 19,2 s ; −14,4 LUFS, crête −1,3 dB. Charte : 0 erreur (« PitUp. » seul a été refusé : fusionné avec « Et maintenant, »).
- Notes : OpenMontage `slideshow_risk` 0/5 (mais il note le plan d'après mes propres étiquettes : faible preuve) ; grille d'accroche du skill `virality` 7,5/8 (l'affirmation « le monde entier… » arrive à 2,3 s, pas vers 1,4 s).
- Wikimedia Commons bloque en 429 l'adresse du proxy après quelques téléchargements : espacer, ou passer par d'autres sources.

## v4 Blender (11 déc.)
- Même voix et même mix que la v3. Trois plans en vraie 3D faits par `pitup/tools/b3d_identite.py` (Cycles CPU, AgX Punchy, fond clair dégradé blanc → bleu PitUp) :
  - **A (0–9,9 s)** : le dos bleu d'un téléphone tourne (−30° → +8°), le capot s'envole sur « téléphone », la batterie « Co · Cobalt · Katanga RDC » apparaît, la caméra plonge dessus ; puis le minerai (photo Commons en relief) monte à côté ; seul, il tourne et sort du cadre sur « on a vendu la pierre » ;
  - **B (15,83–21,5 s)** : le téléphone de face avec le vrai défilement du Marché, puis la vraie fiche de la chemise (Et E.M Kitendi) sur « commandes », puis le colis blanc à ruban bleu et étiquette PitUp qui tombe sur « livre » ;
  - **C (21,5–24,75 s)** : le minerai et le téléphone côte à côte (« Le cobalt vient de chez nous. Maintenant, la technologie aussi. »).
- Entre A et B : l'usine (Pexels 32386614) sans logo par-dessus, la place de Lubumbashi (Thielemans), un **gros plan** sur un jeune homme (Pexels 6986946, recadré dans l'original 4K, aucun décor reconnaissable).
- Texte : 1 à 3 mots à la fois, une ou deux lignes, sans masque à moitié visible ; logo 2D en bas dès la première image ; carton de fin bleu de 3,85 s. Plus de carte.
- Rendu : environ 12 s par image à 66 % (plan A), 15 s à 75 % (plans B et C), soit environ 2 h pour 563 images.
- Limite connue : la voix ne nomme PitUp qu'à la fin (règle « marque dans les 3 premières secondes » tenue seulement par le logo affiché).

## v4 : relecture indépendante 7/10 (11 déc.) et corrections (v4b)
- Relecture : accroche sans image (capot qui part trop tard, batterie qu'on prend pour un écran, « KATANGA » illisible), « il y a » absent du texte, usine floue, jeune homme seul qui ne fait rien, trois étalonnages différents, colis « bon marché », saut d'écran dans l'appli, noms « Polo Ralph Lauren » et « chemise Lacoste » lisibles, logo trop petit au début, téléphone qui touche le texte.
- Corrections : icône PitUp blanche sur le dos bleu (un seul objectif), capot qui part sur « Katanga » (1,6 s), carte électronique verte et batterie argentée avec étiquette « Co / COBALT / KATANGA / RDC » en grand ; texte « il y a du *Katanga* » ; logo 1,8 fois plus grand jusqu'à 2,9 s ; usine nette (Pexels 32386621) ; les deux jeunes devant l'écran (6986946, cadre plus large) ; les trois plans réels passés dans `match_grade.py` ; défilement de l'appli sans les fiches de marques et sans le saut (images 79 à 130, ralenties) ; colis avec bande bleue, ligne de fermeture, chute qui rebondit et ombre douce ; souffle déplacé sur le capot (1,55 s). Mix −13,9 LUFS, crête −1,5 dB.
- Seconde relecture : **8/10**. Ensuite corrigés : défilement de l'appli démarré sur « Pulls / Jeans homme » (plus aucun nom de marque), mots remontés au-dessus de la batterie. Restent : l'usine ne dit pas « ailleurs » (personne à l'image) ; le colis reste un pavé simple.
- Diction : Whisper « medium » entend bien « Congolais, il y a du Katanga dans ton téléphone » ; la voix est gardée.

## v3 « cobalt » (11 déc.)

**Idée** : un seul fait que chacun peut vérifier dans sa poche. Nos téléphones marchent au cobalt du Katanga ; longtemps on a vendu la pierre et d'autres faisaient la technologie ; aujourd'hui, des jeunes de Lubumbashi la font. Fin en écho : « Le cobalt vient de chez nous. Maintenant, la technologie aussi. »

**Voix** (sœur, VoxCPM2, prises c_0 a_1 b_2 c_3 a_4 b_5 b_6, 26,7 s) : « Congolais, il y a du Katanga dans ton téléphone. / Le cobalt de sa batterie vient le plus souvent de chez nous. / Pendant longtemps, on a vendu la pierre. Et la technologie, d'autres la faisaient. / Aujourd'hui, à Lubumbashi, des jeunes la font eux-mêmes. / Ils ont mis les boutiques de la ville dans une appli. / Tu commandes, on te livre, et tu paies à la livraison. / Le cobalt vient de chez nous. Maintenant, la technologie aussi. Pit-ap, le commerce, simplement. » « Katanga » est dit à 1,6 s.

**Faits** : USGS, Mineral Commodity Summaries 2026 : la RDC a extrait environ 73 % du cobalt mondial en 2025 (230 000 t sur 310 000 t) ; le cobalt sert aux batteries lithium-ion des téléphones ; il vient de la ceinture cuprifère du Katanga (Haut-Katanga, Lualaba). Aucun chiffre à l'écran.

**Grille des outils, passée avant fabrication** : `virality` 8 points sur 8 (image qui bouge dès la 1re image, objet reconnaissable, révélation avant 3 s, phrase-choc vers 1,6 s, premier mot avant 0,5 s, compréhensible sans le son, parle du téléphone du spectateur) ; `viral-hooks` : noms concrets, boucle de curiosité, promesse tenue, texte d'accroche court ; `storytelling-hooks` : curiosité, miroir (fierté), conflit, retournement, trois actes, écho final ; `viral-psychology-strategist` : on s'arrête pour un fait identitaire surprenant, on partage pour « c'est nous ». Point faible : la phrase d'accroche dure 2,9 s.

| Temps | Image | Texte |
|---|---|---|
| 0–3,5 s | Téléphone 3D vu de dos qui tourne ; sur « Katanga », la coque part et montre la batterie « Co · cobalt · KATANGA · RDC » | Congolais, / il y a du *Katanga* dans ton téléphone. |
| 3,5–6,5 s | Vrai minerai de cobalt du Katanga (hétérogénite, détourée) | Le *cobalt* de sa batterie / Minerai de cobalt du Katanga, RDC |
| 6,5–10 s | Carte de l'Afrique (Natural Earth), la RDC s'allume, point sur le Katanga ; des pierres partent vers le nord | vient de *chez nous.* / Pendant longtemps, on a vendu *la pierre.* |
| 10–12,5 s | Bras robot d'une usine d'électronique (Pexels 32386614) | Et la technologie, *d'autres* la faisaient. |
| 12,5–14,2 s | Vraie place de Lubumbashi (Katanga-Mousse, 2011) | Aujourd'hui, à *Lubumbashi,* |
| 14,2–15,8 s | Deux jeunes Africains devant un écran (Pexels 6986946) | des jeunes la font *eux-mêmes.* |
| 15,8–21,5 s | Téléphone 3D sur bleu : vraie capture de la place de marché, puis fiche de la chemise | Les boutiques de la ville dans une *appli.* / Tu commandes. On te *livre.* Tu paies à la livraison. |
| 21,5–24,6 s | Le minerai à gauche, puis le téléphone à droite | Le cobalt vient de chez nous. / Maintenant, la technologie *aussi.* |
| 24,6–28,6 s | Écran de fin bleu (logo, signature, badges, crédits) | le commerce, *simplement.* |

**Sources** : minerai : Vassia Atanassova (Wikimedia Commons, CC BY-SA 3.0) ; place de Lubumbashi : T. Thielemans (Commons, CC BY 3.0) ; carte : Natural Earth (domaine public) ; vidéos Pexels 32386614 et 6986946 ; capture de l'appli : la vidéo d'écran déjà utilisée (`pitup-gh/assets/scr/app.mp4`).

**Son** : Mixkit n° 614 (licence gratuite Mixkit), départ à 57,35 s du morceau : son creux suivi d'un coup tombe dans la pause avant « Aujourd'hui ». Bruitages : souffle léger quand la coque part, pop sur la fiche. −13,8 LUFS, crête −1,4 dB. Charte : 0 erreur.

**Fabrication** : projet `hf/videos/pitup-ident3` (dossier de travail, non versionné), voix `ident3/voix.wav`, mix `ident3/mix3.py`. Rendu : `SON=assets/mix.wav bash pitup/tools/livrer.sh <projet> PitUp-Motion-Identite-v3.mp4 --musique mixkit-614:57.35`.

**Sujets à surveiller** : la mine est un sujet sensible en RDC (travail des enfants, entreprises étrangères) ; le texte reste sur la fierté et ne parle pas des conditions d'extraction. Le clip des jeunes est un bureau sans ville nommée, et la ville n'est affichée que sur la vraie photo.

## Texte de la voix (voix de la sœur, VoxCPM2)

« Congolais, l'un des plus vieux outils de calcul du monde a été trouvé chez nous. C'est l'os d'Ishango, gravé il y a plus de vingt mille ans. Plus tard, à Kinshasa, s'allume le premier réacteur nucléaire d'Afrique. Puis une ingénieure congolaise crée des robots qui règlent la circulation, jusqu'à Lubumbashi. Aujourd'hui, à Lubumbashi, des jeunes écrivent la suite. Les boutiques de ta ville sont dans ton téléphone : tu commandes, on te livre, tu paies à la livraison. La technologie, on la fait aussi ici. PitUp, le commerce, simplement. »

Faits vérifiés : os d'Ishango (20 à 25 000 ans, IRSNB, « l'un des plus vieux » car l'os de Lebombo est plus ancien) ; TRICO I, premier réacteur d'Afrique, Lovanium (Kinshasa), 1959 ; robots de Thérèse Izay Kirongozi, Kinshasa 2013, trois livrés à Lubumbashi en 2015.

## Déroulé v2

| Temps | Image | Mots |
|---|---|---|
| 0–1,9 s | Femme en kente qui lève les yeux (Pexels 9690753) | Congolais, |
| 1,9–8 s | Os d'Ishango détouré sur bleu nuit, la caméra vient sur les encoches | l'un des plus vieux outils de calcul / chez nous / 20 000 ans |
| 8–12,1 s | Coupure de presse 1958 (réacteur), en cadre de papier | Kinshasa, 1959 / premier réacteur nucléaire d'Afrique |
| 12,1–15,3 s | Robot de circulation détouré sur bleu | Une ingénieure congolaise / des robots… |
| 15,3–18,6 s | Vraie rue de Lubumbashi (route du Golf, feu tricolore, taxi jaune) | Jusqu'à Lubumbashi / Aujourd'hui, à Lubumbashi |
| 18,6–20,8 s | Écoliers africains sur un ordinateur portable (Pexels 11025564) | des jeunes écrivent la suite |
| 20,8–25,5 s | Vendeuse au marché (27165158), puis l'appli sur fond bleu : barre « chemise », chemise, fiche Et E.M Kitendi | Les boutiques de ta ville… / Tu commandes. On te livre. Tu paies à la livraison. |
| 25,5–27,9 s | Femme souriante au bandeau en pagne (7754484) | La technologie, on la fait aussi ici. |
| 27,9–30,6 s | Main qui lève le drapeau de la RDC (photo Pexels 12371836) | Le commerce, simplement. |
| 30,6–33,2 s | Fin bleue : logo, signature, badges, crédits | |

## Images : sources et licences

- Os d'Ishango : Wikimedia Commons, Ben2, CC BY-SA 3.0 (crédit à l'écran).
- Réacteur : Présence Congolaise 1958, domaine public. Scan granuleux, donc montré en coupure de journal et pas en plein écran.
- Robot : photo de la Maison-Blanche (domaine public), recadrée et détourée pour exclure les personnes.
- Lubumbashi : Commons, Guy GTK, CC BY 4.0 ; le panneau publicitaire est flouté.
- Plans vidéo et drapeau : licence Pexels.
- **Vérifié le 10 déc. : Pexels n'a aucun plan tourné en RDC.** Ses recherches « Kinshasa » et « Lubumbashi » renvoient Lagos, Accra et Kigali. Son « Flag of Congo » est le drapeau du Congo-Brazzaville. Pour le drapeau de la RDC, garder la photo 12371836.
- Plans écartés : rue d'Accra avec motos et fanions (30917019), rue de Kigali (38750427, Kigali déjà refusé), intérieurs neutres sans repère africain (6534153, 7100960).

## Son

Musique Mixkit 31 « Dreaming Big » (licence gratuite Mixkit), départ à 55,99 s du morceau pour que sa montée tombe sur « Aujourd'hui ». Bruitages : frappe au clavier sur « chemise », un pop. −14,1 LUFS, crête −1,2 dB. Charte : 0 erreur.

## Fabrication

Projet `hf/videos/pitup-ident2` dans le dossier de travail de la session (non versionné). Voix et mix : `ident/vox/voice.wav`, `ident/mix.py`. Rendu : `SON=assets/mix.wav bash pitup/tools/livrer.sh <projet> PitUp-Motion-Identite-v2.mp4 --musique mixkit-31:55.99`.

## Points ouverts à lui soumettre

- Chiffres à l'écran : « 20 000 ans » et « 1959 », alors que la règle n'autorise que « +100 boutiques locales ».
- Les plans de personnes viennent d'autres pays africains (pas de RDC sur Pexels). Aucun n'est présenté comme Lubumbashi, sauf les écoliers sous « des jeunes écrivent la suite », juste après « à Lubumbashi ».
- La relecture indépendante (objectif 8/10) n'est pas encore faite.
