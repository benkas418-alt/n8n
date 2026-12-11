// Thermodynamique appliquée : cours complet (Bac 2 Polytechnique).
// Plan : recueil d'exercices de Thermodynamique appliquée, UNILU 2025-2026 (Prof. W. Kitobo, CT A. Mwamba),
// et polycopié « Thermodynamique appliquée » du Dr M. Beriache (Univ. de Chlef, 2013-2014).
// Texte rédigé pour Forge. Gaz : valeurs usuelles (air : r = 0,287 ; cp = 1,005 ; cv = 0,718 kJ/kg·K).
// Vapeur d'eau : valeurs des tables standard (Çengel), arrondies. Chaque calcul a été refait.
window.FORGE_COURS = window.FORGE_COURS || {};
window.FORGE_COURS.thermo = String.raw`
# I. Notions fondamentales et méthode
La thermodynamique appliquée suit l'énergie qui traverse une machine : un compresseur, une turbine, une chaudière, un moteur, une tuyère, un four. Elle répond à trois questions : combien d'énergie entre et sort (premier principe), dans quel sens les choses peuvent se passer et avec quelles pertes (second principe), et quel débit traverse la machine (continuité). Ce chapitre pose le vocabulaire et les conventions. Sans eux, les calculs des chapitres suivants n'ont pas de sens.

::type Reconnaître le système et poser l'exercice | Recueil : tous les exercices (méthode imposée)
demande: « Calculer… » pour n'importe quelle machine : un cylindre fermé par un piston, une turbine, une chaudière, une tuyère.
sens: Avant tout calcul, le correcteur attend la démarche en 7 points du recueil. Elle évite la moitié des erreurs : mauvais système, mauvaise convention, mauvaise formule.
loi: Système **fermé** (cylindre-piston, réservoir) : $Q + W = \Delta U$. Système **ouvert** (turbine, compresseur, tuyère, échangeur) : $q + w_t = \Delta h + \Delta \tfrac{c^2}{2} + g\,\Delta z$.
etape: Système : fermé (masse $m$ fixe) ou ouvert (débit $\dot m$) ?
etape: État initial et état final : deux grandeurs connues pour chacun.
etape: Nom de chaque transformation : ce qui reste constant ($v$, $p$, $T$, $s$, $h$, ou $pv^n$).
etape: Schéma sur un diagramme $(p, v)$ et $(T, s)$.
etape: Modèle du fluide : gaz parfait, vapeur (tables) ou frigorigène.
etape: Bilans : premier principe, second principe, débit.
piege: Mélanger les conventions de signe. Ici, tout ce que le système **reçoit** est positif. Si ton professeur compte le travail fourni positif, garde sa convention du début à la fin.
piege: Oublier les unités SI : pression en Pa (1 bar = $10^5$ Pa), température en kelvins dans toutes les formules.
::fin
::reco Une turbine reçoit de l'air à 10 bar et le rejette à 1 bar. Quel bilan d'énergie écris-tu ? | $Q + W = \Delta U$ (système fermé) | *$q + w_t = \Delta h + \Delta c^2/2$ (système ouvert) | $\Delta s = 0$ | L'air traverse la turbine en continu : c'est un système ouvert, on écrit le bilan avec l'enthalpie.

## I.1 Système, frontière, milieu extérieur
::def Système | la quantité de matière, ou la région de l'espace, que l'on étudie. Ce qui l'entoure est le **milieu extérieur**. La surface qui les sépare est la **frontière** ; elle peut être réelle (la paroi d'un cylindre) ou fictive (une section d'entrée de turbine).
::table
| Type de système | Matière traverse la frontière | Énergie traverse la frontière | Exemples |
| Fermé | non | oui (chaleur, travail) | gaz dans un cylindre-piston, réservoir rigide |
| Ouvert | oui | oui | turbine, compresseur, tuyère, échangeur, chaudière |
| Isolé | non | non | calorimètre idéal |
::end
En thermodynamique appliquée, on parle souvent de **volume de contrôle** pour un système ouvert : on fixe une région (l'intérieur d'une turbine) et l'on compte ce qui entre et ce qui sort par ses sections.

## I.2 État, variables et grandeurs massiques
L'**état** d'un système est fixé par ses variables d'état : pression $p$, volume $V$, température $T$, énergie interne $U$, enthalpie $H$, entropie $S$.
- Une variable **intensive** ne dépend pas de la quantité de matière : $p$, $T$.
- Une variable **extensive** est proportionnelle à la masse : $V$, $U$, $H$, $S$.
- Une grandeur **massique** (spécifique) est une grandeur extensive divisée par la masse. On l'écrit en minuscule : $v = V/m$ en m³/kg, $u = U/m$, $h = H/m$ en kJ/kg, $s = S/m$ en kJ/(kg·K).
::def Postulat d'état | pour un corps pur simple (un gaz, de la vapeur d'eau), deux variables intensives indépendantes suffisent à fixer l'état. Connaître $p$ et $T$ d'un gaz donne $v$, $u$, $h$ et $s$.
::table
| Grandeur | Unité SI | Unités pratiques | Conversion |
| Pression | Pa = N/m² | bar, kPa, MPa | 1 bar = $10^5$ Pa = 100 kPa |
| Température | K | °C | $T(\text{K}) = t(°\text{C}) + 273{,}15$ |
| Énergie | J | kJ | 1 kJ = 1 000 J |
| Puissance | W = J/s | kW, MW | $\dot{W} = \dot{m}\,w$ |
::end
::note Dans les formules des gaz parfaits, la température est toujours en kelvins et la pression absolue en pascals (ou en kPa avec $r$ en kJ/(kg·K)). Un manomètre donne souvent une pression relative : $p_{abs} = p_{rel} + p_{atm}$.

## I.3 Transformations réversibles et irréversibles
Une **transformation** fait passer le système d'un état d'équilibre 1 à un état 2.
- Elle est **quasi statique** si elle est assez lente pour que le système passe par une suite continue d'états d'équilibre. On peut alors la tracer comme une courbe dans un diagramme $(p, v)$.
- Elle est **réversible** si elle est quasi statique et sans frottement ni écart fini de température ou de pression : on pourrait la parcourir en sens inverse en ramenant exactement le système et l'extérieur à leur état de départ.
- Toute transformation réelle est **irréversible** : frottements, détente brutale, transfert de chaleur entre deux corps de températures différentes, mélange.
Les transformations idéales du cours portent un nom fixé par la variable qui reste constante : **isochore** ($v$), **isobare** ($p$), **isotherme** ($T$), **adiabatique** (pas de chaleur), **isentropique** ($s$, c'est-à-dire adiabatique et réversible), **isenthalpique** ($h$), et **polytropique** ($p\,v^n = \text{cte}$).

## I.4 Fonctions d'état et différentielles
Une **fonction d'état** ne dépend que de l'état, pas du chemin suivi : $U$, $H$, $S$, $p$, $V$, $T$. Sa variation entre deux états est toujours la même : $\Delta U = U_2 - U_1$. Mathématiquement, sa petite variation est une **différentielle totale exacte**.
::def Différentielle totale exacte | pour $z(x, y)$ : $dz = \left(\frac{\partial z}{\partial x}\right)_y dx + \left(\frac{\partial z}{\partial y}\right)_x dy$. Elle est exacte si les dérivées croisées sont égales (théorème de Schwarz) : $\frac{\partial}{\partial y}\left(\frac{\partial z}{\partial x}\right) = \frac{\partial}{\partial x}\left(\frac{\partial z}{\partial y}\right)$.
Le travail et la chaleur ne sont **pas** des fonctions d'état : ils dépendent du chemin. On note leurs petites quantités $\delta W$ et $\delta Q$ (et non $dW$, $dQ$), et l'on écrit $W_{12}$, $Q_{12}$, jamais $\Delta W$ ou $\Delta Q$.
::demo Le volume massique d'un gaz parfait est une fonction d'état
Pour un gaz parfait, $v = rT/p$. Les dérivées partielles sont $\left(\frac{\partial v}{\partial T}\right)_p = \frac{r}{p}$ et $\left(\frac{\partial v}{\partial p}\right)_T = -\frac{rT}{p^2}$.
Donc $dv = \frac{r}{p}\,dT - \frac{rT}{p^2}\,dp$.
Dérivées croisées : $\frac{\partial}{\partial p}\left(\frac{r}{p}\right) = -\frac{r}{p^2}$ et $\frac{\partial}{\partial T}\left(-\frac{rT}{p^2}\right) = -\frac{r}{p^2}$.
Elles sont égales : $dv$ est exacte, $v$ est une fonction d'état. Le même test appliqué à $\delta W = -p\,dv$ échoue : le travail dépend du chemin.
::end

## I.5 Conventions de signe
::retiens Dans ce cours, une énergie **reçue** par le système est **positive** : $W > 0$ si le système reçoit du travail (compression), $Q > 0$ s'il reçoit de la chaleur. Le premier principe s'écrit alors $\Delta U = W + Q$.
Beaucoup d'énoncés demandent « le travail effectué par le gaz » ou « le travail produit ». C'est l'opposé : $W_{produit} = -W$. Une détente produit du travail ($W < 0$, $W_{produit} > 0$). Écris toujours en toutes lettres « reçu » ou « fourni » à côté de ton résultat.
::note Certains cours d'ingénieur utilisent la convention inverse pour le travail ($\Delta U = Q - W$ avec $W$ produit positif). Les deux sont justes si l'on reste cohérent. Suis celle de ton professeur à l'examen ; les résultats de ce cours se convertissent en changeant le signe de $W$.

## I.6 La méthode pour chaque exercice
Le recueil de Bac 2 fixe une démarche à suivre pour tout exercice. En voici le résumé :
- Définir le système (fermé ou ouvert) et la masse ou le débit en jeu.
- Identifier l'état initial (ou d'entrée) : deux variables connues.
- Identifier l'état final (ou de sortie).
- Nommer chaque transformation : isochore, isobare, isotherme, adiabatique, isentropique, isenthalpique, polytropique.
- La tracer sur un diagramme $(p, v)$ et $(T, s)$, parfois $(h, s)$.
- Choisir le modèle du fluide : gaz parfait, vapeur d'eau (tables), fluide frigorigène.
- Appliquer le premier principe, le second principe et la conservation du débit.
::q Un compresseur d'air fonctionne en continu. Quel type de système est-ce ? | Fermé | *Ouvert | Isolé | De l'air entre et sort en permanence : la matière traverse la frontière. On le traite comme un volume de contrôle ouvert.

# II. Le gaz parfait
Presque tous les gaz des machines (air, fumées, azote, dioxyde de carbone) se comportent comme des gaz parfaits tant que la pression reste modérée et la température loin de leur liquéfaction. Ce modèle donne des formules fermées pour $u$, $h$ et $s$ : c'est l'outil de base des chapitres III à VI.

::type Trouver une grandeur d'état (p, V, T ou m) | Recueil : exercices 6, 9 (états initiaux), 4
demande: « Quel volume occupe… », « Quelle masse contient le cylindre… », « Quelle est la température finale… »
sens: Il manque une des quatre grandeurs $p$, $V$, $T$, $m$. L'équation d'état les relie toujours.
loi: $$pV = m\,r\,T \qquad r = \frac{\bar R}{M} = \frac{8\,314}{M}\ \text{J/(kg·K)}$$
loi: Entre deux états de la même masse : $\dfrac{p_1 V_1}{T_1} = \dfrac{p_2 V_2}{T_2}$.
etape: Écrire les données en SI : Pa, m³, K, kg.
etape: Calculer $r$ à partir de la masse molaire $M$.
etape: Isoler l'inconnue dans $pV = m r T$.
etape: Vérifier l'ordre de grandeur : 1 kg d'air à 1 bar et 300 K occupe environ 0,86 m³.
piege: $M$ est en kg/kmol, donc $r = 8\,314 / M$ et pas $8{,}314 / M$.
piege: Les grammes : 0,4 g = $0{,}4\times10^{-3}$ kg.
::ex 0,4 g d'azote ($M$ = 28 kg/kmol) sont pris à 15 °C et 1 bar. Quel volume occupent-ils ? | Exercice 9 du recueil (état initial)
- $r = R/M = 8\,314/28 = 296{,}9$ J/(kg·K).
- $T_1 = 15 + 273{,}15 = 288{,}15$ K, $p_1 = 10^5$ Pa, $m = 0{,}4 \times 10^{-3}$ kg.
- $V_1 = \frac{m\,r\,T_1}{p_1} = \frac{0{,}4\times10^{-3} \times 296{,}9 \times 288{,}15}{10^5}$.
= $V_1 \approx 3{,}42\times10^{-4}$ m³, soit 0,342 litre.
::end
::fin
::type Calculer Δu ou Δh quand cp dépend de T | Cours, § II.3
demande: « Calculer la variation d'enthalpie… avec $c_p = a + bT + cT^2$ », « comparer avec $c_p$ constant ».
sens: Sur un grand écart de température, $c_p$ n'est plus constant. On additionne les petites variations $c_p\,dT$ : c'est une intégrale.
loi: $$\Delta h = \int_{T_1}^{T_2} c_p(T)\,dT \qquad \Delta u = \int_{T_1}^{T_2} c_v(T)\,dT = \Delta h - r\,(T_2 - T_1)$$
etape: Écrire $c_p(T)$ avec les coefficients donnés.
etape: Intégrer terme à terme : $\int (a + bT + cT^2)\,dT = aT + \tfrac{b}{2}T^2 + \tfrac{c}{3}T^3$.
etape: Remplacer par $T_2$ puis $T_1$, et soustraire.
etape: Passer du molaire au massique en divisant par $M$.
piege: Les coefficients sont souvent molaires (kJ/kmol·K) : divise le résultat par $M$ pour avoir des kJ/kg.
::ex Air chauffé de 300 K à 1 000 K. Calculer $\Delta h$ avec $c_p$ variable, et comparer avec $c_p$ constant. Données (molaires, kJ/kmol·K) : $a = 28{,}11$ ; $b = 0{,}1967\times10^{-2}$ ; $c = 0{,}4802\times10^{-5}$ ; $d = -1{,}966\times10^{-9}$. | Exercice d’application
- Terme en $a$ : $28{,}11 \times 700 = 19\,677$ kJ/kmol.
- Terme en $b$ : $\frac{0{,}1967\times10^{-2}}{2}(1\,000^2 - 300^2) = 895$ kJ/kmol.
- Terme en $c$ : $\frac{0{,}4802\times10^{-5}}{3}(1\,000^3 - 300^3) = 1\,557$ kJ/kmol.
- Terme en $d$ : $\frac{-1{,}966\times10^{-9}}{4}(1\,000^4 - 300^4) = -487$ kJ/kmol.
- Somme : $\Delta \bar{h} = 21\,642$ kJ/kmol, soit $\Delta h = 21\,642/28{,}97 = 747$ kJ/kg.
- Avec $c_p$ constant (1,005) : $\Delta h = 1{,}005 \times 700 = 703{,}5$ kJ/kg, soit 6 % de moins. La table de l'air donne 745,9 kJ/kg.
= $\Delta h \approx 747$ kJ/kg. Avec $c_p$ constant, l'erreur atteint environ 6 % sur cet écart de 700 K. Au-dessous de 500 K, $c_p$ constant suffit.
::end
::fin
::type Propriétés d'un mélange de gaz | Cours, § II.4 ; utile aux exercices de combustion 49 à 57
demande: « Masse molaire et constante $r$ du mélange », « pressions partielles ».
sens: Un mélange de gaz parfaits se comporte comme un seul gaz parfait, avec une masse molaire moyenne.
loi: $$M = \sum y_i\,M_i \qquad r = \frac{8\,314}{M} \qquad p_i = y_i\,p$$
etape: Lister les fractions molaires $y_i$ (en volume, c'est pareil pour des gaz parfaits).
etape: Calculer la masse molaire moyenne.
etape: En déduire $r$, puis les autres propriétés.
piege: Fractions **massiques** et fractions **molaires** ne s'additionnent pas de la même façon : convertis avant de calculer $M$.
::ex L'air sec est assimilé à 79 % de N₂ et 21 % d'O₂ (en moles). Retrouver sa masse molaire et sa constante $r$. | Exercice d’application
- $M = 0{,}79 \times 28{,}01 + 0{,}21 \times 32{,}00 = 22{,}13 + 6{,}72 = 28{,}85$ kg/kmol.
- $r = 8\,314 / 28{,}85 = 288{,}2$ J/(kg·K).
= $M \approx 28{,}9$ kg/kmol et $r \approx 288$ J/(kg·K), très proches des valeurs exactes (28,97 et 287) ; l'écart vient de l'argon (0,9 %) négligé.
::end
::fin
::reco « Un cylindre contient 2 kg d'air à 5 bar et 400 K. Quel est son volume ? » Quelle relation utilises-tu ? | *$pV = m r T$ | $\Delta h = \int c_p\,dT$ | $Q + W = \Delta U$ | Une seule inconnue parmi $p$, $V$, $T$, $m$ : l'équation d'état suffit.

## II.1 Équation d'état
Pour $n$ moles, $pV = nRT$ avec $R = 8{,}314$ J/(mol·K) = 8,314 kJ/(kmol·K). En divisant par la masse molaire $M$, on obtient la forme utilisée en ingénierie :
$$p\,V = m\,r\,T \qquad p\,v = r\,T \qquad r = \frac{R}{M}$$
$r$ est la **constante massique** du gaz, en J/(kg·K).
::table
| Gaz | $M$ (kg/kmol) | $r$ (J/kg·K) | $c_p$ (J/kg·K) | $c_v$ (J/kg·K) | $\gamma$ |
| Air | 28,97 | 287 | 1 005 | 718 | 1,40 |
| Azote N₂ | 28,01 | 296,8 | 1 039 | 742 | 1,40 |
| Oxygène O₂ | 32,00 | 259,8 | 918 | 658 | 1,40 |
| CO₂ | 44,01 | 188,9 | 846 | 657 | 1,29 |
| Argon Ar | 39,95 | 208,1 | 520 | 312 | 1,67 |
| Vapeur H₂O (gaz parfait) | 18,02 | 461,5 | 1 872 | 1 410 | 1,33 |
::end

## II.2 Énergie interne, enthalpie et lois de Joule
L'expérience de Joule (détente d'un gaz dans le vide, sans changement de température) montre que l'énergie interne d'un gaz parfait ne dépend que de sa température. C'est la **première loi de Joule** : $u = u(T)$.
L'enthalpie massique est définie pour tout fluide par $h = u + p\,v$. Pour un gaz parfait, $p\,v = rT$, donc $h = u(T) + rT$ ne dépend aussi que de $T$ : c'est la **deuxième loi de Joule**.
On définit les capacités thermiques massiques :
$$c_v = \left(\frac{\partial u}{\partial T}\right)_v \qquad c_p = \left(\frac{\partial h}{\partial T}\right)_p$$
Pour un gaz parfait ces dérivées sont totales : $du = c_v\,dT$ et $dh = c_p\,dT$, **quelle que soit la transformation**, pas seulement à volume ou à pression constants.
::retiens $\Delta u = c_v\,\Delta T$ et $\Delta h = c_p\,\Delta T$ valent pour toute transformation d'un gaz parfait (avec $c_v$, $c_p$ constants). C'est l'erreur la plus fréquente à l'examen : utiliser $c_p$ seulement pour une isobare.
::demo Relation de Mayer et expressions de $c_v$, $c_p$ avec $\gamma$
Pour un gaz parfait, $h = u + rT$. On dérive par rapport à $T$ : $\frac{dh}{dT} = \frac{du}{dT} + r$.
Donc $c_p = c_v + r$, soit $c_p - c_v = r$ (relation de Mayer).
On pose $\gamma = c_p / c_v$ (exposant isentropique). Alors $c_p = \gamma\,c_v$ et $\gamma c_v - c_v = r$.
$$c_v = \frac{r}{\gamma - 1} \qquad c_p = \frac{\gamma\,r}{\gamma - 1}$$
Pour l'air : $c_v = 287/0{,}4 = 717{,}5$ J/(kg·K) et $c_p = 1{,}4 \times 717{,}5 = 1\,004{,}5$ J/(kg·K).
::end
La théorie cinétique donne les ordres de grandeur : $\gamma = 5/3$ pour un gaz monoatomique (argon, hélium), $\gamma \approx 1{,}4$ pour un diatomique (air, N₂, O₂), $\gamma \approx 1{,}3$ pour les gaz polyatomiques (CO₂, vapeur, fumées).

## II.3 Capacités thermiques variables : le calcul intégral
Aux hautes températures (fours, chambres de combustion, turbines à gaz), $c_p$ augmente nettement avec $T$. On l'écrit sous forme de polynôme et l'on intègre :
$$c_p(T) = a + bT + cT^2 + dT^3$$
$$\Delta h = \int_{T_1}^{T_2} c_p(T)\,dT = a(T_2 - T_1) + \frac{b}{2}(T_2^2 - T_1^2) + \frac{c}{3}(T_2^3 - T_1^3) + \frac{d}{4}(T_2^4 - T_1^4)$$
On définit aussi une capacité moyenne : $\bar{c}_p = \Delta h / (T_2 - T_1)$, et l'entropie se calcule par $\Delta s = \int_{T_1}^{T_2} \frac{c_p(T)}{T}\,dT - r\ln\frac{p_2}{p_1}$.

## II.4 Mélanges de gaz parfaits
Un mélange de gaz parfaits (l'air, les fumées) se comporte lui-même comme un gaz parfait.
- **Loi de Dalton** : chaque constituant exerce la pression qu'il aurait s'il occupait seul tout le volume. $p = \sum p_i$ et $p_i = y_i\,p$, où $y_i$ est la fraction molaire.
- Masse molaire du mélange : $M = \sum y_i M_i$. Fraction massique : $w_i = y_i M_i / M$.
- Grandeurs massiques du mélange : $r = \sum w_i r_i$, $c_p = \sum w_i c_{p,i}$, $c_v = \sum w_i c_{v,i}$.

## II.5 Les gaz réels
À forte pression ou près de la liquéfaction, le modèle parfait s'écarte de la réalité. On mesure l'écart par le **facteur de compressibilité** $Z = \frac{p\,v}{r\,T}$ ($Z = 1$ pour un gaz parfait). L'équation de **van der Waals** corrige les deux hypothèses du modèle parfait : le volume propre des molécules ($b$) et leurs attractions ($a$) :
$$\left(p + \frac{a}{\bar{v}^2}\right)(\bar{v} - b) = R\,T$$
avec $\bar{v}$ le volume molaire. La vapeur d'eau des centrales n'est pas un gaz parfait : on utilise ses **tables** (chapitre VII).

## II.6 La surface d'état en 3D
L'équation $p\,v = rT$ relie trois variables : elle définit une **surface** dans l'espace $(v, p, T)$. Chaque état d'équilibre est un point de cette surface, et chaque transformation quasi statique est une courbe tracée dessus. Les diagrammes $(p, v)$ du cours sont des projections de cette surface.
::viz surface3d Surface d'état de l'air en 3D. Choisis une transformation pour la voir sur la surface. Fais glisser pour tourner.
- Une **isotherme** est l'intersection de la surface avec un plan $T = \text{cte}$ : c'est l'hyperbole $p = rT/v$.
- Une **isobare** est horizontale ; une **isochore** monte verticalement.
- Une **isentropique** coupe les isothermes : en se détendant sans chaleur, le gaz se refroidit.
::q Un réservoir rigide d'air passe de 300 K à 600 K. Que devient sa pression ? | Elle reste la même | *Elle double | Elle est divisée par deux | Volume constant : $p/T = r/v$ reste constant. Si $T$ double, $p$ double.

# III. Travail, chaleur et premier principe
Le premier principe est un bilan : l'énergie ne se crée pas et ne se perd pas, elle change de forme. Pour l'appliquer, il faut savoir calculer les deux formes d'échange avec l'extérieur, le travail et la chaleur. Ce chapitre traite les systèmes fermés ; les systèmes ouverts viennent au chapitre VI.

::type Calculer le travail d'une évolution donnée par une loi p(v) | Recueil : exercices 1, 2, 3, 11
demande: « Le gaz se détend suivant la loi $pv^2 = \text{cte}$… calculer le travail », « quel travail faut-il fournir… ».
sens: Le travail des forces de pression est l'aire sous la courbe dans le diagramme $(p, V)$. On l'obtient en intégrant la loi donnée.
loi: $$W = -\int_{V_1}^{V_2} p\,dV$$
loi: Pour $pV^n = \text{cte}$ ($n \ne 1$) : $W = \dfrac{p_2 V_2 - p_1 V_1}{n - 1}$. Pour $n = 1$ : $W = p_1 V_1 \ln\dfrac{V_1}{V_2}$.
etape: Écrire la loi de l'évolution et trouver l'état final ($p_2$ ou $V_2$) avec elle.
etape: Choisir la bonne formule de travail selon $n$.
etape: Calculer avec des pressions en Pa et des volumes en m³ : le résultat est en joules.
etape: Contrôler le signe : compression → $W > 0$ (reçu) ; détente → $W < 0$.
piege: La formule en $n - 1$ marche à pression constante ($n = 0$, elle donne $W = -p\,(V_2 - V_1)$), mais pas pour l'isotherme ($n = 1$) : là, utilise le logarithme.
piege: Le travail dépend du chemin : deux évolutions entre les mêmes états n'ont pas le même travail.
::fin
::type Faire le bilan d'un cycle | Recueil : exercices 1, 2, 3, 7, 8
demande: « Le gaz décrit un cycle de trois transformations… travail net, chaleur nette, rendement ».
sens: Sur un cycle, le gaz revient à son état de départ : son énergie interne ne change pas.
loi: $$\Delta U_{\text{cycle}} = 0 \quad\Rightarrow\quad Q_{\text{net}} = -W_{\text{net}}$$
etape: Calculer tous les états (souvent avec la loi de chaque évolution et $pV = mrT$).
etape: Calculer $W$ de chaque évolution, puis les additionner.
etape: Calculer $Q$ de chaque évolution avec $Q = \Delta U - W$, ou directement $Q_{\text{net}} = -W_{\text{net}}$.
etape: Conclure : $W_{\text{net}} < 0$ → le cycle fournit du travail (moteur).
piege: Garder les signes de chaque étape. Une erreur de signe sur une seule évolution fausse tout le bilan.
::ex Un kilogramme de gaz, sous 20 bar et 50 dm³, se détend selon $p\,v^2 = \text{cte}$ jusqu'à doubler de volume, est refroidi à pression constante jusqu'au volume initial, puis chauffé à volume constant jusqu'à 20 bar. Travail de chaque transformation et du cycle (transformations réversibles) ? | Exercice 2 du recueil
- État 1 : $p_1 = 20$ bar, $V_1 = 0{,}05$ m³. État 2 : $V_2 = 0{,}10$ m³ et $p_2 = p_1 (V_1/V_2)^2 = 20/4 = 5$ bar.
- 1→2 ($n = 2$) : $W_{12} = \frac{p_2V_2 - p_1V_1}{n - 1} = \frac{5\times10^5\times0{,}1 - 20\times10^5\times0{,}05}{1} = -50$ kJ (le gaz fournit 50 kJ).
- 2→3 (isobare à 5 bar, de 0,10 à 0,05 m³) : $W_{23} = -p(V_3 - V_2) = -5\times10^5 \times (-0{,}05) = +25$ kJ (reçu).
- 3→1 (isochore) : $W_{31} = 0$.
- Cycle : $W = -50 + 25 + 0 = -25$ kJ. Le cycle tourne dans le sens horaire.
= Le gaz fournit 25 kJ par cycle : c'est un cycle moteur. L'aire enfermée dans le diagramme $(p, V)$ vaut 25 kJ.
::end
::ex Un fluide de 0,2 kg est chauffé de façon irréversible à 1,2 bar jusqu'à $v = 0{,}11$ m³/kg (il fournit 565 J), comprimé selon $pV = \text{cte}$ jusqu'à 2,4 bar, détendu selon $pV^{1,3} = \text{cte}$, puis chauffé à volume constant jusqu'à l'état initial. Travail total ? | Exercice 1 du recueil
- Isobare : $565 = p\,m\,(v_2 - v_1)$, donc $v_2 - v_1 = \frac{565}{1{,}2\times10^5 \times 0{,}2} = 0{,}0235$ m³/kg et $v_1 = 0{,}0865$ m³/kg. $V_1 = 0{,}0173$ m³, $V_2 = 0{,}0220$ m³.
- Isotherme 2→3 : $V_3 = V_2 \frac{p_2}{p_3} = 0{,}011$ m³. Travail fourni : $p_2V_2\ln\frac{V_3}{V_2} = 1{,}2\times10^5 \times 0{,}022 \times \ln 0{,}5 = -1\,830$ J, donc le gaz **reçoit** 1 830 J.
- Polytropique 3→4 avec $V_4 = V_1 = 0{,}0173$ m³ : $p_4 = 2{,}4\,(0{,}011/0{,}0173)^{1,3} = 1{,}33$ bar. Travail fourni : $\frac{p_3V_3 - p_4V_4}{n - 1} = \frac{2\,640 - 2\,305}{0{,}3} = 1\,117$ J.
- Isochore 4→1 : travail nul.
- Total fourni : $565 - 1\,830 + 1\,117 = -148$ J.
= Le fluide reçoit environ 148 J par cycle : le cycle tourne dans le sens inverse des aiguilles d'une montre (cycle récepteur).
::end
::fin
::reco « Un gaz décrit un cycle et reçoit au total 15 kJ de chaleur. Quel travail net fournit-il ? » Quelle idée te donne la réponse en une ligne ? | Il faut intégrer $p\,dV$ sur chaque évolution | *Sur un cycle, $\Delta U = 0$ donc $W = -Q$ | Il faut l'entropie | Sur un cycle, l'énergie interne revient à sa valeur : le travail fourni vaut la chaleur reçue, 15 kJ.

## III.1 Le travail des forces de pression
Un gaz enfermé dans un cylindre pousse sur un piston de section $A$. Si le piston recule de $dx$ sous la pression extérieure $p_{ext}$, le volume augmente de $dV = A\,dx$ et l'extérieur reçoit le travail $p_{ext}\,A\,dx$. Le gaz reçoit donc :
$$\delta W = -p_{ext}\,dV$$
Pour une transformation quasi statique, la pression du gaz est à chaque instant égale à la pression extérieure, et :
$$W_{12} = -\int_{V_1}^{V_2} p\,dV \qquad w_{12} = -\int_{v_1}^{v_2} p\,dv$$
::retiens Dans le diagramme $(p, V)$, l'**aire sous la courbe** de la transformation vaut la valeur absolue du travail. Détente ($dV > 0$) : le gaz fournit du travail, $W < 0$. Compression : il en reçoit, $W > 0$.
Le travail dépend du chemin. Entre deux mêmes états, une isobare suivie d'une isochore ne donne pas le même travail qu'une isochore suivie d'une isobare : les aires sous les deux chemins sont différentes.
Pour une transformation irréversible à pression extérieure constante (détente brutale contre l'atmosphère, chauffage contre un piston libre), on utilise $W = -p_{ext}(V_2 - V_1)$ même si la pression du gaz n'est pas définie pendant la transformation.

## III.2 Le travail sur un cycle
Un **cycle** ramène le système à son état initial. Le travail total est alors l'**aire enfermée** par le cycle dans le diagramme $(p, V)$.
- Cycle parcouru dans le sens des aiguilles d'une montre : le système fournit du travail net ($W_{cycle} < 0$). C'est un **cycle moteur**.
- Sens inverse : il reçoit du travail net ($W_{cycle} > 0$). C'est un **cycle récepteur** (réfrigérateur, pompe à chaleur).

## III.3 La chaleur
La chaleur est l'énergie échangée à cause d'une différence de température. Pour un corps sans changement de phase, $Q = m\,c\,\Delta T$ ($c$ dépend de la transformation : $c_v$ à volume constant, $c_p$ à pression constante pour un gaz). Lors d'un changement de phase à pression constante, $Q = m\,L$ avec $L$ la chaleur latente (vaporisation de l'eau à 1 bar : 2 258 kJ/kg). Comme le travail, la chaleur dépend du chemin.

## III.4 Le premier principe pour un système fermé
::def Premier principe | pour un système fermé, la variation de son énergie totale est égale à la somme du travail et de la chaleur reçus : $\Delta E = W + Q$, avec $E = U + E_c + E_p$.
Le plus souvent, le système est au repos ($\Delta E_c = \Delta E_p = 0$) :
$$\Delta U = W + Q \qquad dU = \delta W + \delta Q$$
Sur un cycle, $\Delta U = 0$, donc $W_{cycle} = -Q_{cycle}$ : le travail net fourni par un moteur est exactement égal à la chaleur nette qu'il reçoit. C'est l'**équivalence entre chaleur et travail** que l'exercice 7 du recueil fait démontrer.

## III.5 L'enthalpie
::demo À pression constante, la chaleur reçue est la variation d'enthalpie
À pression constante et sans autre travail que celui des forces de pression : $W = -p(V_2 - V_1)$.
Premier principe : $U_2 - U_1 = Q_p - p(V_2 - V_1)$.
On regroupe : $Q_p = (U_2 + pV_2) - (U_1 + pV_1)$.
Avec $H = U + pV$ : $Q_p = H_2 - H_1 = \Delta H$.
À volume constant, $W = 0$ et l'on obtient de même $Q_v = \Delta U$.
::end
L'enthalpie n'est pas « une chaleur » : c'est une fonction d'état, utile parce qu'elle regroupe l'énergie interne et le travail nécessaire pour pousser le fluide ($pV$). Elle devient la grandeur centrale des systèmes ouverts (chapitre VI).
::q Un gaz décrit un cycle et fournit 40 kJ de travail net. Quelle chaleur nette a-t-il reçue ? | 0 kJ | *+40 kJ | −40 kJ | Sur un cycle, $\Delta U = 0$, donc $Q = -W$. Le gaz fournit 40 kJ ($W = -40$ kJ) : il a reçu $Q = +40$ kJ de chaleur nette.

# IV. Les transformations du gaz parfait
C'est le cœur de la première partie du recueil : pour chaque transformation, savoir écrire la loi qui relie $p$, $v$ et $T$, puis calculer par intégration le travail, la chaleur, $\Delta U$, $\Delta H$ et $\Delta S$. Toutes les formules ci-dessous sont démontrées à partir de trois relations : $pv = rT$, $du = c_v\,dT$ et $\delta w = -p\,dv$. Les formules d'entropie viennent du chapitre V (§ V.5).

::type Évolution à volume constant ou à pression constante | Recueil : exercices 8, 9, 17 (vapeur)
demande: « Le gaz est chauffé à volume constant jusqu'à 3 bar… », « refroidi à pression constante… calculer la chaleur, $\Delta U$, $\Delta H$ ».
sens: Volume constant : aucun travail, toute la chaleur change l'énergie interne. Pression constante : la chaleur change l'enthalpie.
loi: Isochore : $W = 0$, $\quad Q = \Delta U = m\,c_v\,(T_2 - T_1)$, $\quad \dfrac{p_2}{p_1} = \dfrac{T_2}{T_1}$.
loi: Isobare : $W = -p\,(V_2 - V_1)$, $\quad Q = \Delta H = m\,c_p\,(T_2 - T_1)$, $\quad \dfrac{V_2}{V_1} = \dfrac{T_2}{T_1}$.
etape: Trouver la température finale avec le rapport des pressions (isochore) ou des volumes (isobare).
etape: Calculer $Q$ avec $c_v$ (isochore) ou $c_p$ (isobare).
etape: Calculer $\Delta U = m c_v \Delta T$ et $\Delta H = m c_p \Delta T$, toujours, quelle que soit l'évolution.
etape: Vérifier : $Q + W = \Delta U$.
piege: $\Delta U = m c_v \Delta T$ vaut pour **toute** évolution d'un gaz parfait, pas seulement l'isochore. Même chose pour $\Delta H = m c_p \Delta T$.
::ex 0,4 g d'azote à 15 °C et 1 bar sont chauffés à volume constant jusqu'à 3 bar, puis refroidis à pression constante jusqu'à la température initiale. Chaleur échangée, $\Delta U$ et $\Delta S$ ? | Exercice 9 du recueil
- Azote : $r = 296{,}9$ J/(kg·K), $\gamma = 1{,}4$, $c_v = 742$ J/(kg·K), $c_p = 1\,039$ J/(kg·K).
- 1→2 isochore : $T_2 = T_1\,p_2/p_1 = 864{,}5$ K. $Q_{12} = m\,c_v\,(T_2 - T_1) = 0{,}4\times10^{-3} \times 742 \times 576{,}3 = +171$ J.
- 2→3 isobare jusqu'à $T_3 = T_1$ : $Q_{23} = m\,c_p\,(T_1 - T_2) = -240$ J.
- $\Delta U = 0$, car $T_3 = T_1$ (l'énergie interne d'un gaz parfait ne dépend que de $T$). Donc $W = -Q = +68$ J reçus.
- $\Delta S = m\,c_v\ln 3 + m\,c_p\ln\frac{1}{3} = -m\,r\ln 3 = -0{,}4\times10^{-3} \times 296{,}9 \times 1{,}099 = -0{,}130$ J/K.
= $Q = -68$ J (chaleur cédée), $\Delta U = 0$, $\Delta S = -0{,}130$ J/K. On retrouve $\Delta S$ d'une compression isotherme de 1 à 3 bar : l'entropie ne dépend que des états.
::end
::fin
::type Évolution isotherme | Recueil : exercices 6, 7
demande: « L'air subit une compression isotherme réversible jusqu'à la moitié de son volume… travail, chaleur ».
sens: La température ne change pas, donc l'énergie interne non plus : toute la chaleur reçue repart en travail, et inversement.
loi: $$W = m\,r\,T\,\ln\frac{V_1}{V_2} = p_1 V_1 \ln\frac{p_2}{p_1} \qquad Q = -W \qquad \Delta U = \Delta H = 0$$
etape: Calculer $p_1 V_1$ (ou $m r T$).
etape: Calculer $W$ avec le rapport des volumes ou des pressions.
etape: En déduire $Q = -W$.
etape: Si on demande l'entropie : $\Delta S = Q/T$.
piege: Le logarithme est népérien ($\ln$), pas décimal.
piege: Compression isotherme → le gaz **cède** de la chaleur ($Q < 0$), même si on « chauffe » rien.
::ex 1 m³ d'air à 0 °C et 1,0325 bar est comprimé de façon isotherme et réversible jusqu'à la moitié de son volume. Masse d'air, travail, chaleur et variation d'entropie ? | D'après l'exercice 6 du recueil (première évolution)
- Masse : $m = \dfrac{pV}{rT} = \dfrac{103\,250 \times 1}{287 \times 273{,}15} = 1{,}317$ kg.
- Travail reçu : $W = p_1 V_1 \ln\dfrac{V_1}{V_2} = 103\,250 \times \ln 2 = 71\,570$ J $\approx 71{,}6$ kJ.
- Température constante : $\Delta U = 0$, donc $Q = -W = -71{,}6$ kJ : l'air cède cette chaleur.
- Entropie : $\Delta S = \dfrac{Q}{T} = \dfrac{-71\,570}{273{,}15} = -262$ J/K.
= $m$ = 1,32 kg ; $W$ = +71,6 kJ (reçu) ; $Q$ = −71,6 kJ (cédé) ; $\Delta S$ = −262 J/K.
::end
::fin
::type Évolution adiabatique ou polytropique | Recueil : exercices 4, 5, 8, 10, 11
demande: « Le gaz est comprimé suivant la loi $pv^{1,3} = \text{cte}$… température finale, travail et chaleur », « comprimé de façon adiabatique et réversible… ».
sens: Adiabatique réversible : aucune chaleur, l'exposant vaut $\gamma$. Polytropique : un exposant $n$ quelconque, et il y a un échange de chaleur.
loi: $$\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{n-1}{n}} \qquad W = \frac{m\,r\,(T_2 - T_1)}{n - 1} \qquad Q = m\,c_v\,\frac{n - \gamma}{n - 1}\,(T_2 - T_1)$$
loi: Adiabatique réversible : $n = \gamma$, donc $Q = 0$ et $W = \Delta U = m\,c_v\,(T_2 - T_1)$.
etape: Trouver $T_2$ avec le rapport des pressions et l'exposant.
etape: Calculer $W$ avec la formule en $n - 1$.
etape: Calculer $\Delta U = m c_v (T_2 - T_1)$, puis $Q = \Delta U - W$.
etape: Interpréter le signe de $Q$ : pour une compression avec $1 < n < \gamma$, le gaz cède de la chaleur.
piege: Pour trouver $n$ à partir de deux états : $n = \dfrac{\ln(p_2/p_1)}{\ln(V_1/V_2)}$.
piege: Les deux formules de $Q$ (avec $c_v$ et $(n-\gamma)/(n-1)$, ou $\Delta U - W$) doivent donner le même résultat : c'est ta vérification.
::ex 0,05 kg de CO₂ ($M$ = 44 ; $\gamma$ = 1,3) occupent 0,03 m³ à 1,025 bar. On les comprime de façon réversible jusqu'à 6,15 bar. Température finale, travail et chaleur : (a) selon $pV^{1,4} = \text{cte}$, (b) isotherme, (c) dans un cylindre parfaitement isolé. | Exercice 4 du recueil
- Données du gaz : $r = 8{,}314/44 = 0{,}1890$ kJ/(kg·K) ; $c_v = r/(\gamma - 1) = 0{,}630$ ; $c_p = 0{,}819$ kJ/(kg·K).
- État initial : $T_1 = \frac{p_1V_1}{m\,r} = \frac{102{,}5 \times 0{,}03}{0{,}05 \times 0{,}189} = 325{,}5$ K. Rapport des pressions : 6.
- (a) $n = 1{,}4$ : $T_2 = 325{,}5 \times 6^{0,4/1,4} = 543$ K. $W = \frac{m\,r\,\Delta T}{n-1} = \frac{0{,}05 \times 0{,}189 \times 217{,}6}{0{,}4} = 5{,}14$ kJ reçus. $\Delta U = 0{,}05 \times 0{,}630 \times 217{,}6 = 6{,}85$ kJ. $Q = 6{,}85 - 5{,}14 = +1{,}71$ kJ.
- (b) Isotherme : $T_2 = 325{,}5$ K. $W = m\,r\,T\ln 6 = 0{,}05 \times 0{,}189 \times 325{,}5 \times 1{,}792 = 5{,}51$ kJ reçus et $Q = -5{,}51$ kJ.
- (c) Isolé et réversible, donc isentropique avec $\gamma = 1{,}3$ : $T_2 = 325{,}5 \times 6^{0,3/1,3} = 492$ K. $Q = 0$ et $W = \Delta U = 0{,}05 \times 0{,}630 \times 166{,}7 = 5{,}25$ kJ reçus.
= (a) 543 K, 5,14 kJ reçus, +1,71 kJ de chaleur reçue (car $n > \gamma$). (b) 325 K, 5,51 kJ reçus, 5,51 kJ cédés. (c) 492 K, 5,25 kJ reçus, aucune chaleur.
::end
::ex 1 kg de gaz est comprimé de 110 kPa et 25 °C jusqu'à 660 kPa selon $pv^{1,3} = \text{cte}$. Travail et chaleur pour l'éthane ($c_p$ = 2 100 J/kg·K, $M$ = 30), puis pour l'argon ($c_p$ = 520 J/kg·K, $M$ = 40). | Exercice 10 du recueil
- Température finale, la même pour les deux gaz : $T_2 = 298{,}15 \times 6^{0,3/1,3} = 450{,}8$ K, soit $\Delta T = 152{,}7$ K.
- Éthane : $r = 277$ J/(kg·K), $c_v = 1\,823$ J/(kg·K), $\gamma = 1{,}15$. $W = \frac{277 \times 152{,}7}{0{,}3} = 141$ kJ reçus ; $\Delta U = 1{,}823 \times 152{,}7 = 278$ kJ ; $Q = +137$ kJ.
- Argon : $r = 207{,}9$ J/(kg·K), $c_v = 312$ J/(kg·K), $\gamma = 1{,}67$. $W = \frac{207{,}9 \times 152{,}7}{0{,}3} = 106$ kJ reçus ; $\Delta U = 0{,}312 \times 152{,}7 = 47{,}7$ kJ ; $Q = -58{,}1$ kJ.
- Interprétation : pour l'éthane, $n = 1{,}3 > \gamma$, il faut chauffer le gaz pendant la compression ; pour l'argon, $n < \gamma$, il faut le refroidir.
= Éthane : 141 kJ reçus et 137 kJ de chaleur reçue. Argon : 106 kJ reçus et 58 kJ de chaleur cédée.
::end
::fin
::type Cycle de plusieurs évolutions | Recueil : exercices 3, 7, 8
demande: « Le gaz est comprimé suivant $pv^n$, chauffé à volume constant, puis détendu… calculer $n$, le travail net, la chaleur ».
sens: On applique une à une les méthodes précédentes, puis on additionne.
loi: Chaque évolution avec sa formule, puis $\sum W + \sum Q = 0$ sur le cycle.
etape: Faire un tableau des états 1, 2, 3 avec $p$, $V$, $T$.
etape: Compléter le tableau avec les lois de chaque évolution.
etape: Calculer $W$ et $Q$ de chaque évolution.
etape: Additionner et vérifier que $\sum W + \sum Q = 0$.
piege: L'exposant $n$ inconnu se calcule avec les états qui ferment le cycle : c'est souvent la première question.
::ex Cycle : 0,09 m³ de gaz à 0,7 bar sont comprimés jusqu'à 3,5 bar ($pv^n = \text{cte}$), chauffés à volume constant jusqu'à 4 bar (alors $v = 0{,}5$ m³/kg), puis détendus selon $pv^2 = \text{cte}$ jusqu'à l'état initial. Masse, $n$ et travail net ? | Exercice 3 du recueil
- La détente 3→1 suit $pV^2 = \text{cte}$ : $V_3 = V_1\sqrt{p_1/p_3} = 0{,}09\sqrt{0{,}7/4} = 0{,}0376$ m³.
- L'isochore donne $V_2 = V_3$. Masse : $m = V_3/v_3 = 0{,}0376/0{,}5 = 0{,}0753$ kg.
- Exposant : $n = \frac{\ln(p_2/p_1)}{\ln(V_1/V_2)} = \frac{\ln 5}{\ln 2{,}39} = 1{,}85$.
- Compression 1→2 : $W = \frac{p_2V_2 - p_1V_1}{n - 1} = \frac{13\,177 - 6\,300}{0{,}847} = +8\,120$ J reçus.
- Isochore : $W = 0$. Détente 3→1 ($n = 2$) : $W = \frac{p_1V_1 - p_3V_3}{2 - 1} = 6\,300 - 15\,060 = -8\,760$ J (fournis).
= $m \approx 0{,}075$ kg, $n \approx 1{,}85$, travail net fourni $\approx 640$ J par cycle.
::end
::fin
::reco « De l'air est comprimé dans un cylindre selon $pv^{1,25} = \text{cte}$ de 1 à 8 bar. Calculer la chaleur échangée. » Quelle formule ? | $Q = 0$ (adiabatique) | *$Q = m c_v \frac{n-\gamma}{n-1}(T_2 - T_1)$ | $Q = m c_p (T_2 - T_1)$ | L'exposant 1,25 n'est pas $\gamma$ = 1,4 : c'est une polytropique, il y a un échange de chaleur.
::reco « 2 kg d'air sont chauffés dans un réservoir rigide de 300 K à 500 K. Quelle chaleur ? » | *$Q = m c_v (T_2 - T_1)$ | $Q = m c_p (T_2 - T_1)$ | $Q = -W$ | Réservoir rigide = volume constant : $W = 0$ et $Q = m c_v \Delta T$.

## IV.1 Transformation isochore ($v$ constant)
Loi : $\frac{p}{T} = \frac{r}{v} = \text{cte}$, donc $\frac{p_2}{p_1} = \frac{T_2}{T_1}$.
- Travail : $dv = 0$, donc $W_{12} = 0$.
- Chaleur : premier principe, $Q_{12} = \Delta U = m\,c_v\,(T_2 - T_1)$.
- Enthalpie : $\Delta H = m\,c_p\,(T_2 - T_1)$.
- Entropie : $\Delta S = m\,c_v \ln\frac{T_2}{T_1}$.
Exemple d'appareil : réservoir rigide chauffé ou refroidi, combustion « à volume constant » du cycle Otto.

## IV.2 Transformation isobare ($p$ constante)
Loi : $\frac{v}{T} = \frac{r}{p} = \text{cte}$, donc $\frac{V_2}{V_1} = \frac{T_2}{T_1}$.
- Travail : $W_{12} = -\int p\,dV = -p\,(V_2 - V_1) = -m\,r\,(T_2 - T_1)$.
- Chaleur : $Q_{12} = \Delta H = m\,c_p\,(T_2 - T_1)$ (§ III.5).
- Vérification : $W + Q = m(c_p - r)\Delta T = m\,c_v\,\Delta T = \Delta U$.
- Entropie : $\Delta S = m\,c_p \ln\frac{T_2}{T_1}$.
Exemple : combustion du cycle Diesel et des turbines à gaz, chaudières, échangeurs.

## IV.3 Transformation isotherme ($T$ constante)
Loi : $p\,V = m\,r\,T = \text{cte}$ (loi de Boyle-Mariotte).
::demo Travail d'une isotherme réversible
Le long de l'isotherme, $p = \frac{m\,r\,T}{V}$ avec $T$ constante.
$W_{12} = -\int_{V_1}^{V_2} \frac{m\,r\,T}{V}\,dV = -m\,r\,T \int_{V_1}^{V_2} \frac{dV}{V}$.
$$W_{12} = -m\,r\,T \ln\frac{V_2}{V_1} = m\,r\,T \ln\frac{p_2}{p_1}$$
Puisque $p_1V_1 = p_2V_2$, on a $V_2/V_1 = p_1/p_2$, d'où la deuxième forme.
::end
- $\Delta U = m\,c_v\,\Delta T = 0$ et $\Delta H = 0$.
- Chaleur : $Q_{12} = -W_{12} = m\,r\,T \ln\frac{V_2}{V_1}$. Une compression isotherme exige d'évacuer de la chaleur en continu.
- Entropie : $\Delta S = \frac{Q_{12}}{T} = m\,r \ln\frac{V_2}{V_1} = -m\,r \ln\frac{p_2}{p_1}$.

## IV.4 Transformation adiabatique réversible (isentropique)
Pas de chaleur ($\delta Q = 0$) et pas de pertes. C'est l'idéal d'un compresseur ou d'une turbine bien isolés.
::demo Loi de Laplace : $p\,v^\gamma = \text{cte}$
Premier principe avec $\delta q = 0$ : $du = \delta w$, soit $c_v\,dT = -p\,dv$.
On remplace $p = rT/v$ : $c_v\,dT = -\frac{rT}{v}\,dv$, donc $\frac{dT}{T} = -\frac{r}{c_v}\,\frac{dv}{v} = -(\gamma - 1)\frac{dv}{v}$.
On intègre : $\ln T + (\gamma - 1)\ln v = \text{cte}$, soit $T\,v^{\gamma - 1} = \text{cte}$.
Avec $T = pv/r$ : $p\,v\cdot v^{\gamma-1} = \text{cte}$, donc $p\,v^\gamma = \text{cte}$.
En éliminant $v$ : $T\,p^{(1-\gamma)/\gamma} = \text{cte}$.
$$p\,v^\gamma = \text{cte} \qquad T\,v^{\gamma-1} = \text{cte} \qquad \frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{\gamma-1}{\gamma}}$$
::end
::demo Travail d'une transformation isentropique
Méthode 1, par le premier principe : $Q = 0$, donc $W_{12} = \Delta U = m\,c_v\,(T_2 - T_1)$.
Méthode 2, par l'intégrale : $p = p_1 V_1^\gamma\,V^{-\gamma}$, donc $W_{12} = -p_1V_1^\gamma \int_{V_1}^{V_2} V^{-\gamma}\,dV = -p_1V_1^\gamma\,\frac{V_2^{1-\gamma} - V_1^{1-\gamma}}{1 - \gamma}$.
Comme $p_1V_1^\gamma V_2^{1-\gamma} = p_2V_2$ : $W_{12} = \frac{p_2V_2 - p_1V_1}{\gamma - 1}$.
Les deux méthodes concordent, car $\frac{p_2V_2 - p_1V_1}{\gamma - 1} = \frac{m\,r\,(T_2 - T_1)}{\gamma - 1} = m\,c_v\,(T_2 - T_1)$.
::end
- $\Delta H = m\,c_p\,(T_2 - T_1)$ et $\Delta S = 0$.
- Exemple : air de 1 bar et 300 K comprimé à 10 bar. $T_2 = 300 \times 10^{0,286} = 579$ K et $w = 0{,}718 \times 279 = 200$ kJ/kg reçus. L'air sort à plus de 300 °C : c'est pourquoi on refroidit entre deux étages de compression.

## IV.5 Transformation polytropique ($p\,v^n = \text{cte}$)
Une transformation réelle n'est ni parfaitement isotherme ni parfaitement adiabatique. On la décrit par la loi polytropique, avec un exposant $n$ mesuré ou donné. Les quatre cas précédents en sont des cas particuliers :
::table
| Exposant $n$ | Transformation |
| $0$ | isobare ($p = \text{cte}$) |
| $1$ | isotherme ($pv = \text{cte}$) |
| $\gamma$ | isentropique ($pv^\gamma = \text{cte}$) |
| $\pm\infty$ | isochore ($v = \text{cte}$) |
::end
::demo Travail, température et chaleur d'une polytropique
Même calcul que pour l'isentropique, avec $n$ à la place de $\gamma$ : $W_{12} = \frac{p_2V_2 - p_1V_1}{n - 1} = \frac{m\,r\,(T_2 - T_1)}{n - 1}$ (pour $n \neq 1$).
Températures : $\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{n-1}{n}} = \left(\frac{V_1}{V_2}\right)^{n-1}$.
Chaleur : $Q_{12} = \Delta U - W_{12} = m\,\Delta T\left(c_v - \frac{r}{n - 1}\right)$.
Avec $r = c_v(\gamma - 1)$ : $Q_{12} = m\,c_v\,\frac{n - \gamma}{n - 1}\,(T_2 - T_1) = m\,c_n\,(T_2 - T_1)$.
$c_n = c_v\,\frac{n-\gamma}{n-1}$ est la **capacité polytropique**. Si $1 < n < \gamma$, $c_n < 0$ : le gaz se réchauffe pendant une compression tout en cédant de la chaleur.
Entropie : $\delta Q = m\,c_n\,dT$ sur un chemin réversible, donc $\Delta S = m\,c_n \ln\frac{T_2}{T_1}$.
::end
Pour trouver l'exposant à partir de deux états mesurés : $n = \frac{\ln(p_2/p_1)}{\ln(V_1/V_2)}$.
::note Pour un compresseur (système ouvert, chapitre VI), refroidir le gaz pendant la compression ($n < \gamma$) réduit le travail. Air de 1 à 10 bar à partir de 300 K : 198 kJ/kg en isotherme, 262 kJ/kg avec $n = 1{,}3$, 281 kJ/kg en isentropique. C'est pourquoi on refroidit les compresseurs et l'on refroidit l'air entre deux étages.

## IV.6 Tableau récapitulatif
Pour une masse $m$ de gaz parfait, avec $W$ le travail reçu et $Q$ la chaleur reçue (transformations réversibles) :
::table
| Transformation | Loi | $W_{12}$ | $Q_{12}$ | $\Delta U$ | $\Delta S$ |
| Isochore | $p/T = \text{cte}$ | $0$ | $mc_v\Delta T$ | $mc_v\Delta T$ | $mc_v\ln(T_2/T_1)$ |
| Isobare | $V/T = \text{cte}$ | $-mr\Delta T$ | $mc_p\Delta T$ | $mc_v\Delta T$ | $mc_p\ln(T_2/T_1)$ |
| Isotherme | $pV = \text{cte}$ | $mrT\ln(p_2/p_1)$ | $-W_{12}$ | $0$ | $-mr\ln(p_2/p_1)$ |
| Isentropique | $pV^\gamma = \text{cte}$ | $mc_v\Delta T$ | $0$ | $mc_v\Delta T$ | $0$ |
| Polytropique | $pV^n = \text{cte}$ | $\frac{mr\Delta T}{n-1}$ | $mc_n\Delta T$ | $mc_v\Delta T$ | $mc_n\ln(T_2/T_1)$ |
::end
Dans tous les cas, $\Delta H = m\,c_p\,\Delta T$.

## IV.7 Voir le travail et la chaleur
Choisis une transformation et fais varier le rapport. À gauche, l'aire sous la courbe dans le diagramme $(p, v)$ est le travail ; à droite, l'aire sous la courbe dans le diagramme $(T, s)$ est la chaleur. Le tableau vérifie à chaque réglage que $Q + W = \Delta U$.
::viz transfo 1 kg d'air partant de 1 bar et 300 K. Valeurs calculées avec les formules du tableau ci-dessus.

::q Pendant une compression polytropique d'air avec $n = 1{,}2$ ($\gamma = 1{,}4$), le gaz… | reçoit de la chaleur | *cède de la chaleur | n'échange pas de chaleur | $Q = m\,c_v\frac{n-\gamma}{n-1}\Delta T$. En compression $\Delta T > 0$, et $\frac{1{,}2 - 1{,}4}{0{,}2} = -1$ : $Q < 0$, le gaz cède de la chaleur.

# V. Le second principe et l'entropie
Le premier principe dit combien d'énergie est échangée, mais pas dans quel sens les transformations se font. Rien en lui n'interdit à une tasse de thé de se réchauffer en refroidissant la pièce, ni à un moteur de transformer toute la chaleur reçue en travail. Le second principe fixe ces limites et introduit une nouvelle fonction d'état, l'entropie.

::type Variation d'entropie d'un gaz parfait | Recueil : exercices 5, 21
demande: « Calculer la variation d'entropie au cours de… », « entre l'état initial et l'état final ».
sens: L'entropie est une fonction d'état : sa variation ne dépend que des deux états, pas du chemin. Choisis la forme qui utilise les grandeurs connues.
loi: $$\Delta s = c_p \ln\frac{T_2}{T_1} - r \ln\frac{p_2}{p_1} = c_v \ln\frac{T_2}{T_1} + r \ln\frac{v_2}{v_1}$$
loi: Isotherme : $\Delta S = Q/T$. Isentropique : $\Delta s = 0$.
etape: Repérer les deux grandeurs connues aux deux états ($T$ et $p$, ou $T$ et $v$).
etape: Choisir la forme de $\Delta s$ qui les utilise.
etape: Multiplier par la masse pour avoir $\Delta S$ en J/K.
etape: Pour un cycle de plusieurs évolutions : additionner les $\Delta S$ de chaque évolution.
piege: Températures en kelvins dans les logarithmes.
piege: Signe de $-r\ln(p_2/p_1)$ : une hausse de pression fait **baisser** l'entropie.
::ex 0,2 g d'azote ($M$ = 28, $\gamma$ = 1,4) à 2 bar et 25 °C sont comprimés de façon adiabatique et réversible jusqu'à tripler leur pression, puis refroidis à volume constant jusqu'à la température initiale. Travail reçu et variation d'entropie ? | Exercice 5 du recueil
- $r = 8\,314/28 = 296{,}9$ J/(kg·K) et $c_v = r/0{,}4 = 742$ J/(kg·K).
- 1→2 isentropique : $T_2 = 298{,}15 \times 3^{0,286} = 408{,}1$ K. $W_{12} = m\,c_v\,(T_2 - T_1) = 0{,}2\times10^{-3} \times 742 \times 109{,}9 = 16{,}3$ J reçus ; $\Delta S_{12} = 0$.
- 2→3 isochore jusqu'à 298,15 K : $W_{23} = 0$ ; $Q_{23} = m\,c_v\,(T_1 - T_2) = -16{,}3$ J.
- $\Delta S_{23} = m\,c_v\ln\frac{T_1}{T_2} = 0{,}2\times10^{-3} \times 742 \times \ln\frac{298{,}15}{408{,}1} = -0{,}0466$ J/K.
- Vérification par les états : $\Delta S_{13} = m\,r\ln\frac{V_3}{V_1}$ avec $V_3/V_1 = 3^{-1/1,4}$, soit $-m\,r\,\frac{\ln 3}{1{,}4} = -0{,}0466$ J/K.
= Le gaz reçoit 16,3 J de travail (le gaz « effectue » −16,3 J). $\Delta S = -0{,}047$ J/K : l'entropie baisse parce que le gaz cède de la chaleur pendant l'isochore.
::end
::fin
::type Réversible ou non ? Rendement isentropique et entropie créée | Recueil : exercices 13, 14, 21, 22, 23
demande: « La détente est-elle réversible ? », « rendement isentropique 0,85 : température de sortie », « entropie créée ».
sens: Dans une machine adiabatique, une évolution réversible garde $s$ constant. Toute perte (frottements, chocs) fait **monter** l'entropie. Le rendement isentropique compare la machine réelle à la machine idéale.
loi: $$\eta_{s,\text{turbine}} = \frac{h_1 - h_2}{h_1 - h_{2s}} \qquad \eta_{s,\text{compresseur}} = \frac{h_{2s} - h_1}{h_2 - h_1}$$
loi: Adiabatique : $s_{\text{créée}} = s_2 - s_1 \ge 0$ ; égal à 0 seulement si c'est réversible.
etape: Calculer l'état idéal $2s$ avec $T_{2s}/T_1 = (p_2/p_1)^{(\gamma-1)/\gamma}$.
etape: Utiliser le rendement pour trouver l'état réel 2 (pour un gaz parfait, $h$ est proportionnel à $T$).
etape: Calculer $\Delta s$ entre 1 et 2 réel.
etape: Conclure : $\Delta s > 0$ → irréversible ; $\Delta s < 0$ dans une machine adiabatique → impossible, l'énoncé ou le calcul est faux.
piege: Turbine et compresseur ont des rendements « à l'envers » : le réel est au numérateur pour la turbine, au dénominateur pour le compresseur.
::ex Un compresseur d'azote aspire à 105 kPa et 28 °C et refoule à 600 kPa. Rendement isentropique : 0,85. Pas de pertes thermiques. Température de sortie et entropie créée ? ($c_p$ = 1,039 kJ/kg·K, $r$ = 0,2968 kJ/kg·K) | Exercice 13 du recueil
- $\frac{\gamma - 1}{\gamma} = \frac{r}{c_p} = 0{,}2857$. Compression idéale : $T_{2s} = 301{,}15 \times (600/105)^{0,2857} = 495{,}5$ K.
- Compression réelle : $T_2 = T_1 + \frac{T_{2s} - T_1}{\eta_s} = 301{,}15 + \frac{194{,}3}{0{,}85} = 529{,}8$ K, soit 256,6 °C.
- Adiabatique : $s_{cr} = \Delta s = c_p\ln\frac{T_2}{T_1} - r\ln\frac{p_2}{p_1} = 1{,}039\ln\frac{529{,}8}{301{,}15} - 0{,}2968\ln\frac{600}{105}$.
- $s_{cr} = 0{,}5869 - 0{,}5173 = 0{,}0695$ kJ/(kg·K).
= $T_2 \approx 257$ °C et $s_{cr} \approx 0{,}070$ kJ/(kg·K). Travail réel : $c_p(T_2 - T_1) = 238$ kJ/kg, contre 202 kJ/kg pour la machine idéale.
::end
::ex Dans une turbine sans échange de chaleur, l'air passe de 680 kPa et 430 °C à 101 kPa et 150 °C. Variation d'entropie ? La détente est-elle réversible ? | Exercice 21 du recueil
- $T_1 = 703{,}15$ K, $T_2 = 423{,}15$ K.
- $\Delta s = c_p\ln\frac{T_2}{T_1} - r\ln\frac{p_2}{p_1} = 1{,}005\ln 0{,}6018 - 0{,}287\ln 0{,}1485$.
- $\Delta s = -0{,}510 + 0{,}547 = +0{,}037$ kJ/(kg·K).
- Pas de chaleur, donc $\Delta s = s_{cr} > 0$.
= $\Delta s \approx +0{,}037$ kJ/(kg·K) > 0 : la détente est irréversible. Une détente réversible jusqu'à 101 kPa aurait fini à $T_{2s} = 703 \times 0{,}1485^{0,286} = 407$ K ; le rendement isentropique vaut $\frac{703 - 423}{703 - 407} \approx 0{,}95$.
::end
::fin
::reco « Une turbine adiabatique détend de l'air ; on connaît les états d'entrée et de sortie. La machine est-elle réversible ? » | Je calcule le travail | *Je calcule $\Delta s$ entre l'entrée et la sortie | Je calcule le débit | Adiabatique : si $\Delta s = 0$ elle est réversible, si $\Delta s > 0$ elle ne l'est pas.

## V.1 Machines thermiques et énoncés du second principe
Une **machine thermique** reçoit la chaleur $Q_c$ d'une source chaude à $T_c$, fournit le travail $W_{net}$ et rejette la chaleur $Q_f$ à une source froide à $T_f$ (en valeurs absolues). Son **rendement** est $\eta = \frac{W_{net}}{Q_c} = 1 - \frac{Q_f}{Q_c}$.
- **Énoncé de Kelvin-Planck** : aucune machine cyclique ne peut produire du travail en échangeant de la chaleur avec une seule source. Il faut toujours rejeter de la chaleur à une source froide : $\eta < 1$.
- **Énoncé de Clausius** : la chaleur ne passe pas spontanément d'un corps froid à un corps chaud. Un réfrigérateur a besoin de travail.
Pour une machine réceptrice : coefficient de performance d'un réfrigérateur $COP_f = \frac{Q_f}{W}$, d'une pompe à chaleur $COP_{pac} = \frac{Q_c}{W} = COP_f + 1$.

## V.2 Le cycle de Carnot
Le cycle de Carnot est le cycle réversible entre deux sources : deux isothermes ($T_c$ et $T_f$) reliées par deux isentropiques.
::demo Rendement de Carnot avec un gaz parfait
Isotherme chaude 1→2 (détente) : $Q_c = m\,r\,T_c\ln\frac{V_2}{V_1}$.
Isotherme froide 3→4 (compression) : chaleur cédée $Q_f = m\,r\,T_f\ln\frac{V_3}{V_4}$.
Isentropiques 2→3 et 4→1 : $T_c V_2^{\gamma-1} = T_f V_3^{\gamma-1}$ et $T_c V_1^{\gamma-1} = T_f V_4^{\gamma-1}$. En divisant : $\frac{V_2}{V_1} = \frac{V_3}{V_4}$.
Donc $\frac{Q_f}{Q_c} = \frac{T_f}{T_c}$, et :
$$\eta_{Carnot} = 1 - \frac{T_f}{T_c}$$
::end
::retiens Aucune machine fonctionnant entre $T_c$ et $T_f$ ne peut dépasser le rendement de Carnot. Entre une flamme à 800 K et l'air ambiant à 300 K : $\eta_{max} = 1 - 300/800 = 62{,}5$ %. Le rendement réel d'un moteur est toujours plus faible, car ses transformations sont irréversibles.

## V.3 Inégalité de Clausius et définition de l'entropie
Pour le cycle de Carnot réversible, $\frac{Q_c}{T_c} - \frac{Q_f}{T_f} = 0$. En découpant n'importe quel cycle réversible en une infinité de petits cycles de Carnot, on obtient $\oint \frac{\delta Q_{rev}}{T} = 0$. Pour un cycle irréversible, le rendement est plus faible et la somme devient négative :
$$\oint \frac{\delta Q}{T} \leq 0 \quad \text{(inégalité de Clausius)}$$
Une intégrale nulle sur tout cycle réversible définit une fonction d'état. C'est l'**entropie** :
$$dS = \frac{\delta Q_{rev}}{T} \qquad \Delta S = S_2 - S_1 = \int_1^2 \frac{\delta Q_{rev}}{T}$$
L'entropie se mesure en J/K (massique : J/(kg·K)). Pour calculer $\Delta S$ entre deux états, on peut toujours imaginer un chemin réversible entre eux, même si la transformation réelle est irréversible : l'entropie est une fonction d'état.

## V.4 Bilan d'entropie et création d'entropie
Pour une transformation quelconque d'un système fermé qui échange de la chaleur avec une paroi à la température $T_{fr}$ :
$$\Delta S = \int \frac{\delta Q}{T_{fr}} + S_{cr} \qquad S_{cr} \geq 0$$
- $\int \delta Q/T_{fr}$ est l'**entropie échangée** : elle suit la chaleur, positive si le système reçoit de la chaleur.
- $S_{cr}$ est l'**entropie créée** par les irréversibilités : frottements, détentes brutales, transferts de chaleur avec écart de température, mélanges. Elle est nulle pour une transformation réversible, positive sinon, jamais négative.
::retiens Pour une transformation adiabatique, $\Delta S = S_{cr} \geq 0$. Si l'on trouve $\Delta S > 0$ sans chaleur échangée, la transformation est irréversible ; $\Delta S < 0$ sans chaleur est impossible. C'est le test demandé dans l'exercice 21 du recueil.

## V.5 L'entropie d'un gaz parfait
::demo Les équations de Gibbs et les trois formes de $\Delta s$
Pour un chemin réversible, $\delta q = T\,ds$ et $\delta w = -p\,dv$. Le premier principe $du = \delta q + \delta w$ devient $T\,ds = du + p\,dv$ (première équation de Gibbs).
Avec $h = u + pv$ : $dh = du + p\,dv + v\,dp$, d'où $T\,ds = dh - v\,dp$ (deuxième équation de Gibbs).
Ces relations ne contiennent que des fonctions d'état : elles valent pour **toute** transformation.
Gaz parfait, première forme : $ds = \frac{c_v\,dT}{T} + \frac{p}{T}dv = c_v\frac{dT}{T} + r\frac{dv}{v}$.
Deuxième forme : $ds = \frac{c_p\,dT}{T} - \frac{v}{T}dp = c_p\frac{dT}{T} - r\frac{dp}{p}$.
On intègre entre 1 et 2 avec $c_v$, $c_p$ constants :
$$\Delta s = c_v\ln\frac{T_2}{T_1} + r\ln\frac{v_2}{v_1} = c_p\ln\frac{T_2}{T_1} - r\ln\frac{p_2}{p_1} = c_v\ln\frac{p_2}{p_1} + c_p\ln\frac{v_2}{v_1}$$
La troisième forme se déduit des deux autres avec $T_2/T_1 = p_2v_2/(p_1v_1)$.
::end
Avec un $c_p$ variable, on garde l'intégrale : $\Delta s = \int_{T_1}^{T_2} c_p(T)\frac{dT}{T} - r\ln\frac{p_2}{p_1}$. Les tables de l'air donnent directement la fonction $s^0(T) = \int c_p\,dT/T$.

## V.6 Le diagramme (T, s)
Puisque $\delta q_{rev} = T\,ds$, l'**aire sous la courbe** d'une transformation réversible dans le diagramme $(T, s)$ est la chaleur reçue : $q_{12} = \int T\,ds$. Pour un cycle, l'aire enfermée est la chaleur nette, donc le travail net.
- Une isotherme est une droite horizontale ; une isentropique, une droite verticale.
- Isochore : $ds = c_v\,dT/T$, donc pente $\left(\frac{dT}{ds}\right)_v = \frac{T}{c_v}$.
- Isobare : pente $\left(\frac{dT}{ds}\right)_p = \frac{T}{c_p}$. Comme $c_p > c_v$, l'isobare est **moins raide** que l'isochore passant par le même point.
- Les isobares sont des exponentielles $T = T_0\,e^{(s - s_0)/c_p}$, décalées vers la gauche quand la pression augmente.
Le cycle de Carnot y est un rectangle : son aire vaut $(T_c - T_f)\,\Delta s$ et la chaleur reçue $T_c\,\Delta s$, d'où $\eta = 1 - T_f/T_c$ d'un coup d'œil.

## V.7 Entropie et enthalpie en 3D
Pour un gaz parfait, $s = c_p\ln\frac{T}{T_0} - r\ln\frac{p}{p_0}$ relie $T$, $s$ et $p$ : c'est une surface dans l'espace $(s, T, p)$. Le diagramme $(T, s)$ est sa vue de face ; chaque isobare du diagramme est la coupe de la surface par un plan $p = \text{cte}$. Comme $h = c_p\,T$ pour un gaz parfait, la surface $(s, h, p)$ a exactement la même forme, à l'échelle $c_p$ près : c'est la base du diagramme de Mollier $(h, s)$.
::viz surface3d:Tsp Surface T-s-p de l'air. Compare les pentes de l'isobare et de l'isochore, puis tourne la surface pour voir les isobares s'empiler.

## V.8 Le diagramme (h, s) et les rendements isentropiques
Le diagramme $(h, s)$, dit de **Mollier**, est l'outil des machines à écoulement : la chute verticale $\Delta h$ entre deux points se lit directement en kJ/kg et vaut, au chapitre VI, le travail d'une turbine ou d'un compresseur adiabatique.
Une machine réelle crée de l'entropie : son point de sortie est à droite du point isentropique. On compare la machine réelle à la machine idéale par le **rendement isentropique** :
$$\eta_{s,\,turbine} = \frac{h_1 - h_2}{h_1 - h_{2s}} \qquad \eta_{s,\,compresseur} = \frac{h_{2s} - h_1}{h_2 - h_1}$$
Pour un gaz parfait à $c_p$ constant, on remplace les $h$ par les $T$ : $\eta_{s,t} = \frac{T_1 - T_2}{T_1 - T_{2s}}$, avec $T_{2s} = T_1\,(p_2/p_1)^{(\gamma-1)/\gamma}$.

::q Dans le diagramme (T, s), comment se compare la pente d'une isobare à celle d'une isochore au même point ? | Elles ont la même pente | L'isobare est plus raide | *L'isochore est plus raide | Pente de l'isochore : $T/c_v$ ; pente de l'isobare : $T/c_p$. Comme $c_v < c_p$, l'isochore est plus raide.

# VI. Les systèmes ouverts en régime permanent
Turbines, compresseurs, pompes, tuyères, vannes, échangeurs et chaudières sont traversés en continu par un fluide. On les étudie comme des volumes de contrôle en **régime permanent** : rien ne change dans le temps en un point donné, même si le fluide, lui, change d'état de l'entrée à la sortie.

::type Puissance d'une turbine ou d'un compresseur | Recueil : exercices 12, 13, 14, 26, 32, 37
demande: « La turbine développe 1 400 kW… pertes thermiques », « température de sortie et puissance ».
sens: Le fluide traverse la machine en continu. On fait un bilan d'énergie par kilogramme, puis on multiplie par le débit.
loi: $$\dot Q + \dot W = \dot m\left[(h_2 - h_1) + \frac{c_2^2 - c_1^2}{2} + g\,(z_2 - z_1)\right]$$
loi: Gaz parfait : $h_2 - h_1 = c_p\,(T_2 - T_1)$. Puissance fournie par une turbine : $-\dot W$.
etape: Écrire le débit en kg/s (kg/h ÷ 3 600).
etape: Calculer $\Delta h$ (gaz parfait ou tables) et, si les vitesses sont données, $\Delta c^2/2$.
etape: Appliquer le bilan et isoler l'inconnue (puissance, chaleur perdue ou état de sortie).
etape: Vérifier l'ordre de grandeur : les pertes thermiques sont petites devant la puissance.
piege: $c^2/2$ est en J/kg et $h$ souvent en kJ/kg : convertis avant d'additionner.
piege: Débit massique et débit volumique : $\dot m = \dfrac{A\,c}{v}$.
::ex Une turbine à gaz développe 1 400 kW. Enthalpies : 1 200 kJ/kg à l'entrée et 360 kJ/kg à la sortie ; vitesses : 60 m/s et 150 m/s ; volume massique à l'entrée : 0,5 m³/kg. L'énoncé donne un débit de 17 kg/s. Énergie évacuée et section d'entrée ? | Exercice 12 du recueil
- Énergie disponible par kg : $(h_1 - h_2) + \frac{c_1^2 - c_2^2}{2} = 840 + \frac{3\,600 - 22\,500}{2\,000} = 840 - 9{,}45 = 830{,}6$ kJ/kg.
- Premier principe : $\dot{Q} = \dot{m}\left[\Delta h + \frac{\Delta c^2}{2}\right] - \dot{W}_t$, avec $\dot{W}_t = -1\,400$ kW (fournis).
- Avec 17 kg/s : $\dot{Q} = 1\,400 - 17 \times 830{,}6 = -12\,719$ kW. La turbine perdrait en chaleur neuf fois ce qu'elle produit : c'est physiquement impossible pour une turbine.
- Avec 1,7 kg/s : $\dot{Q} = 1\,400 - 1{,}7 \times 830{,}6 = -11{,}9$ kW, une perte thermique plausible.
- Section d'entrée : $A_1 = \frac{\dot{m}\,v_1}{c_1}$, soit $\frac{1{,}7 \times 0{,}5}{60} = 0{,}0142$ m² (ou 0,142 m² avec 17 kg/s).
= Avec 1,7 kg/s : environ 11,9 kW évacués et $A_1 \approx 142$ cm². Le débit de 17 kg/s de l'énoncé mène à une perte de 12 700 kW : fais confirmer la donnée par ton assistant.
::end
::ex De l'air entre dans une turbine à 10 bar et 875 °C et en sort à 9 bar. Rendement isentropique : 0,96 ; débit : 2 500 kg/h ; $c_p$ = 1,004 kJ/kg·K. Température de sortie et puissance ? | Exercice 14 du recueil
- Détente idéale : $T_{2s} = 1\,148{,}15 \times (9/10)^{0,286} = 1\,114{,}1$ K.
- Détente réelle : $T_2 = T_1 - \eta_s(T_1 - T_{2s}) = 1\,148{,}15 - 0{,}96 \times 34{,}0 = 1\,115{,}5$ K, soit 842 °C.
- Puissance : $\dot{W} = \dot{m}\,c_p\,(T_1 - T_2) = \frac{2\,500}{3\,600} \times 1{,}004 \times 32{,}7 = 22{,}8$ kW.
= $T_2 \approx 842$ °C et $\dot{W} \approx 22{,}8$ kW. La puissance est faible parce que la chute de pression (1 bar sur 10) est petite.
::end
::fin
::type Mélange ou échangeur (bilan d'enthalpie) | Recueil : exercices 15, 46
demande: « Deux débits d'air entrent dans une chambre de mélange… température de sortie ».
sens: Sans travail ni pertes, l'enthalpie qui entre est égale à l'enthalpie qui sort.
loi: $$\sum_{\text{entrées}} \dot m_i\,h_i = \sum_{\text{sorties}} \dot m_j\,h_j \qquad \dot m_{\text{sortie}} = \sum \dot m_i$$
etape: Bilan de masse : débit de sortie = somme des débits d'entrée.
etape: Bilan d'enthalpie, avec $h = c_p T$ pour un gaz parfait.
etape: Isoler la température de sortie.
piege: Pour le même gaz, $c_p$ se simplifie : $T_s$ est la moyenne des températures pondérée par les débits.
::ex 225 kg/h d'air à 42 °C et 540 kg/h d'air à 15 °C entrent dans une chambre de mélange. Température de sortie ? | Exercice 15 du recueil
- Bilan d'enthalpie (adiabatique, sans travail) : $\dot{m}_1 c_p T_1 + \dot{m}_2 c_p T_2 = (\dot{m}_1 + \dot{m}_2)\,c_p\,T_3$.
- $c_p$ se simplifie : $T_3 = \frac{225 \times 42 + 540 \times 15}{765}$.
= $T_3 \approx 22{,}9$ °C. Les températures en °C suffisent ici, car l'équation est linéaire en $T$.
::end
::fin
::reco « De l'air passe dans une vanne de détente (laminage) de 8 bar à 2 bar, sans travail ni chaleur. Que vaut sa température de sortie ? » | Elle se calcule avec $(p_2/p_1)^{(\gamma-1)/\gamma}$ | *Elle est égale à l'entrée ($h$ constant, gaz parfait) | Elle se calcule avec le rendement isentropique | Laminage : $h_2 = h_1$. Pour un gaz parfait, $h$ ne dépend que de $T$, donc $T_2 = T_1$.

## VI.1 Conservation du débit
Le débit massique à travers une section $A$ où le fluide a la vitesse $c$ et le volume massique $v$ vaut :
$$\dot{m} = \rho\,c\,A = \frac{c\,A}{v} \quad \text{(kg/s)}$$
En régime permanent, ce qui entre ressort : $\dot{m}_e = \dot{m}_s$, soit $\frac{c_1A_1}{v_1} = \frac{c_2A_2}{v_2}$. Avec plusieurs entrées et sorties : $\sum \dot{m}_e = \sum \dot{m}_s$.

## VI.2 Le premier principe pour un système ouvert
::demo Du système fermé au système ouvert : apparition de l'enthalpie
On suit une petite masse $\delta m$ qui traverse la machine. À l'entrée, le fluide qui la suit la pousse dans la machine : il lui fournit le travail $p_1 v_1\,\delta m$ (travail de transvasement). À la sortie, elle pousse le fluide devant elle et fournit $p_2v_2\,\delta m$.
La masse reçoit aussi la chaleur $q\,\delta m$ et le travail utile $w_t\,\delta m$ des parties mobiles (aubes, piston, roue).
Premier principe pour cette masse : $\Delta\left(u + \frac{c^2}{2} + gz\right) = q + w_t + p_1v_1 - p_2v_2$.
On regroupe $u + pv = h$ :
$$q + w_t = (h_2 - h_1) + \frac{c_2^2 - c_1^2}{2} + g(z_2 - z_1)$$
En puissance : $\dot{Q} + \dot{W}_t = \dot{m}\left[\Delta h + \frac{\Delta c^2}{2} + g\Delta z\right]$.
::end
::retiens En système ouvert, c'est l'**enthalpie**, et non l'énergie interne, qui fait le bilan. $w_t$ est le **travail technique** (ou utile) : celui que l'arbre de la machine reçoit ou fournit. Les énergies cinétiques sont en J/kg : une vitesse de 100 m/s ne vaut que 5 kJ/kg.

## VI.3 Le travail technique
Pour une évolution réversible et sans variation d'énergie cinétique ni potentielle, la deuxième équation de Gibbs ($T\,ds = dh - v\,dp$) avec $\delta q = T\,ds$ donne $dh = \delta q + v\,dp$. Le premier principe ouvert ($dh = \delta q + \delta w_t$) donne alors :
$$w_t = \int_1^2 v\,dp$$
Dans le diagramme $(p, v)$, c'est l'aire **à gauche** de la courbe (entre la courbe et l'axe des pressions), alors que le travail du système fermé est l'aire sous la courbe.
::table
| Évolution réversible | Travail technique $w_t = \int v\,dp$ |
| Isobare | $0$ |
| Isotherme | $rT\ln(p_2/p_1)$ (égal au travail en système fermé) |
| Isentropique | $c_p(T_2 - T_1) = h_2 - h_1$ |
| Polytropique | $\frac{n}{n-1}\,r\,(T_2 - T_1) = n \times w_{fermé}$ |
| Liquide incompressible (pompe) | $v\,(p_2 - p_1)$ |
::end

## VI.4 Les machines usuelles
::table
| Machine | Hypothèses usuelles | Bilan |
| Turbine | adiabatique, $\Delta c^2$ souvent négligé | $w_t = h_2 - h_1 < 0$ : elle fournit $h_1 - h_2$ |
| Compresseur | adiabatique | $w_t = h_2 - h_1 > 0$ |
| Pompe | liquide, adiabatique | $w_t \approx v\,\Delta p$ |
| Tuyère | adiabatique, pas de travail | $c_2 = \sqrt{c_1^2 + 2(h_1 - h_2)}$ |
| Diffuseur | inverse de la tuyère | le fluide ralentit, $h$ et $p$ augmentent |
| Vanne de laminage | adiabatique, pas de travail, $\Delta c^2$ négligé | $h_2 = h_1$ (isenthalpique) |
| Échangeur | pas de travail, adiabatique vers l'extérieur | $\dot{m}_A\Delta h_A + \dot{m}_B\Delta h_B = 0$ |
| Chambre de mélange | adiabatique, pas de travail | $\sum \dot{m}_e h_e = \sum \dot{m}_s h_s$ |
::end
Pour un gaz parfait dans une vanne, $h_2 = h_1$ donne $T_2 = T_1$, mais l'entropie augmente : $\Delta s = -r\ln(p_2/p_1) > 0$. Le laminage est l'exemple type d'une transformation irréversible.

## VI.5 Bilan d'entropie d'un système ouvert
En régime permanent, avec une seule entrée et une seule sortie et des échanges de chaleur $\dot{Q}_k$ à travers des parois aux températures $T_k$ :
$$\dot{m}\,(s_2 - s_1) = \sum \frac{\dot{Q}_k}{T_k} + \dot{S}_{cr} \qquad \dot{S}_{cr} \geq 0$$
Pour une machine adiabatique : $s_{cr} = s_2 - s_1$.

::q Dans une vanne de laminage, un gaz parfait passe de 10 bar à 2 bar. Que devient sa température ? | Elle baisse fortement | *Elle ne change pas | Elle augmente | La vanne est isenthalpique : $h_2 = h_1$. Pour un gaz parfait, $h$ ne dépend que de $T$, donc $T_2 = T_1$. L'entropie augmente pourtant de $r\ln 5$.

# VII. La vapeur d'eau
L'eau est le fluide des centrales thermiques, des chaudières industrielles et de nombreux procédés métallurgiques. Elle change de phase dans les machines, et la vapeur des centrales est loin du gaz parfait : on lit ses propriétés dans des **tables** ou sur des diagrammes.

::type Trouver l'état de la vapeur dans les tables | Recueil : exercices 16, 17, 18, 24
demande: « Déterminer la température de cette vapeur et la masse… », « quel est le titre ? », « la vapeur est-elle surchauffée ? ».
sens: La vapeur d'eau n'est pas un gaz parfait. On lit ses propriétés dans les tables, et la première question est toujours : dans quelle zone est-elle ?
loi: Comparer une grandeur connue ($v$, $h$ ou $s$) avec les valeurs de saturation $f$ (liquide) et $g$ (vapeur) à la même pression.
loi: Vapeur humide : $$v = v_f + x\,(v_g - v_f) \qquad h = h_f + x\,h_{fg} \qquad s = s_f + x\,s_{fg}$$
etape: Lire la ligne de saturation à la pression donnée.
etape: Comparer : sous $f$ → liquide ; entre $f$ et $g$ → vapeur humide ; au-dessus de $g$ → surchauffée.
etape: Vapeur humide : calculer le titre $x$, puis les autres grandeurs. Surchauffée : lire la table de vapeur surchauffée.
etape: Pour une masse : $m = V/v$.
piege: « Vapeur saturée sèche » veut dire $x = 1$ : on prend directement les valeurs $g$.
piege: Entre deux lignes de la table, on interpole linéairement.
::ex Un cylindre contient 0,057 m³ de vapeur saturée sèche à 344 kPa. Température et masse de vapeur ? | Exercice 16 du recueil
- Vapeur saturée sèche : $x = 1$, on lit la table de saturation en pression.
- Table : à 325 kPa, $T_{sat} = 136{,}27$ °C et $v_g = 0{,}5620$ m³/kg ; à 350 kPa, $T_{sat} = 138{,}86$ °C et $v_g = 0{,}5242$ m³/kg.
- Interpolation à 344 kPa : fraction $\dfrac{344 - 325}{350 - 325} = 0{,}76$. $T_{sat} = 136{,}27 + 0{,}76 \times 2{,}59 = 138{,}2$ °C ; $v_g = 0{,}5620 - 0{,}76 \times 0{,}0378 = 0{,}5333$ m³/kg.
- Masse : $m = \dfrac{V}{v_g} = \dfrac{0{,}057}{0{,}5333} = 0{,}107$ kg.
= $T$ ≈ 138 °C ; $m$ ≈ 0,107 kg (valeurs de table standard ; ta table peut changer le dernier chiffre).
::end
::fin
::type Détente de vapeur dans une turbine | Recueil : exercices 22, 23, 25, 26
demande: « De la vapeur à 400 °C et 50 bar se détend jusqu'à 1 bar, rendement isentropique 0,8 : puissance, titre à la sortie ».
sens: On cherche d'abord la sortie idéale (même entropie), puis la sortie réelle avec le rendement.
loi: $$s_{2s} = s_1 \qquad h_2 = h_1 - \eta_s\,(h_1 - h_{2s}) \qquad \dot W_{\text{fourni}} = \dot m\,(h_1 - h_2)$$
etape: Lire $h_1$ et $s_1$ dans la table (souvent vapeur surchauffée).
etape: À la pression de sortie, avec $s_{2s} = s_1$ : calculer le titre $x_{2s}$ puis $h_{2s}$.
etape: Appliquer le rendement pour trouver $h_2$, puis le titre réel $x_2$.
etape: Puissance $= \dot m\,(h_1 - h_2)$.
piege: Le titre réel est **plus grand** que le titre idéal : les pertes réchauffent la vapeur.
::ex De la vapeur d'eau à 400 °C et 50 bar se détend dans une turbine jusqu'à 1 bar, avec un rendement isentropique de 0,8. Débit : 5 kg/s. Puissance de la turbine ? | Exercice 22 du recueil
- Entrée (table de la vapeur surchauffée, 5 MPa et 400 °C) : $h_1 = 3\,195{,}7$ kJ/kg, $s_1 = 6{,}6459$ kJ/(kg·K).
- Détente idéale jusqu'à 100 kPa : $s_{2s} = s_1$. $s_1 < s_g = 7{,}3594$ : on est sous la cloche. $x_{2s} = \frac{6{,}6459 - 1{,}3026}{6{,}0568} = 0{,}882$.
- $h_{2s} = 417{,}46 + 0{,}882 \times 2\,258{,}0 = 2\,409{,}5$ kJ/kg. Chute idéale : 786,2 kJ/kg.
- Chute réelle : $0{,}8 \times 786{,}2 = 629{,}0$ kJ/kg. Sortie réelle : $h_2 = 2\,566{,}7$ kJ/kg, soit $x_2 = \frac{2\,566{,}7 - 417{,}46}{2\,258{,}0} = 0{,}952$.
- Puissance : $\dot{W} = 5 \times 629{,}0 = 3\,145$ kW.
= La turbine fournit environ 3,1 MW. La vapeur sort humide, avec 4,8 % d'eau liquide ; une détente idéale en aurait laissé 11,8 %.
::end
::fin
::type Vapeur dans un réservoir rigide | Recueil : exercices 17 (bis), 20
demande: « Une capacité fixe de 0,11 m³ contient de la vapeur à 10 bar et 250 °C. On la refroidit… chaleur, entropie ».
sens: Réservoir rigide : le volume massique $v$ ne change pas. C'est lui qui permet de trouver l'état final.
loi: $v_2 = v_1$, $\quad W = 0$, $\quad Q = m\,(u_2 - u_1)$, $\quad \Delta S = m\,(s_2 - s_1)$.
etape: État 1 dans la table : $v_1$, $u_1$, $s_1$. Masse $m = V/v_1$.
etape: État 2 : à la nouvelle pression, avec $v_2 = v_1$, calculer le titre.
etape: Calculer $u_2$ et $s_2$ avec ce titre.
etape: $Q = m (u_2 - u_1)$ et $\Delta S = m (s_2 - s_1)$.
piege: On utilise $u$ (énergie interne), pas $h$ : le système est fermé.
::ex Un réservoir rigide de 0,11 m³ contient de la vapeur à 10 bar et 250 °C. On le refroidit jusqu'à 3,5 bar. Masse, température finale, chaleur échangée et variation d'entropie ? | Exercice 20 du recueil
- État 1 (1 MPa, 250 °C, surchauffée) : $v_1 = 0{,}2327$ m³/kg, $u_1 = 2\,709{,}9$ kJ/kg, $s_1 = 6{,}9247$ kJ/(kg·K). Masse : $m = 0{,}11/0{,}2327 = 0{,}473$ kg.
- Réservoir rigide : $v_2 = v_1 = 0{,}2327$ m³/kg. À 350 kPa, $v_f = 0{,}001079 < v_2 < v_g = 0{,}5243$ : mélange. $T_2 = T_{sat} = 138{,}9$ °C.
- Titre : $x_2 = \frac{0{,}2327 - 0{,}001079}{0{,}5243 - 0{,}001079} = 0{,}443$.
- $u_2 = u_f + x_2 u_{fg} = 583{,}95 + 0{,}443 \times 1\,965{,}0 = 1\,453{,}8$ kJ/kg. Isochore : $Q = m(u_2 - u_1) = 0{,}473 \times (1\,453{,}8 - 2\,709{,}9) = -594$ kJ.
- $s_2 = 1{,}7275 + 0{,}443 \times 5{,}2130 = 4{,}035$ kJ/(kg·K). $\Delta S = 0{,}473 \times (4{,}035 - 6{,}925) = -1{,}37$ kJ/K.
= $m \approx 0{,}473$ kg, $T_2 \approx 138{,}9$ °C, $Q \approx -594$ kJ (cédés), $\Delta S \approx -1{,}37$ kJ/K. Plus de la moitié de la vapeur s'est condensée.
::end
::fin
::reco « De la vapeur à 30 bar et 400 °C entre dans une turbine adiabatique et en sort à 0,1 bar avec un rendement de 0,85. Puissance ? » Par quoi commences-tu ? | Par $pV = mrT$ | *Par $h_1$, $s_1$ dans la table, puis l'état $2s$ à même entropie | Par $Q = m c_v \Delta T$ | La vapeur n'est pas un gaz parfait : tables, état idéal à $s$ constant, puis rendement.

## VII.1 Les phases et le changement d'état
On chauffe de l'eau à pression constante :
- **Liquide comprimé** (sous-refroidi) : $T < T_{sat}(p)$.
- **Liquide saturé** : début de l'ébullition, à $T_{sat}$. Indice $f$ dans les tables.
- **Mélange liquide-vapeur** (vapeur humide) : $T = T_{sat}$ reste constante pendant toute la vaporisation.
- **Vapeur saturée sèche** : la dernière goutte vient de s'évaporer. Indice $g$.
- **Vapeur surchauffée** : $T > T_{sat}(p)$.
La température de saturation augmente avec la pression : 99,6 °C à 1 bar, 179,9 °C à 10 bar, 264 °C à 50 bar. Au **point critique** (373,95 °C ; 22,06 MPa), liquide et vapeur ne se distinguent plus. Au **point triple** (0,01 °C ; 611,7 Pa), les trois phases coexistent.

## VII.2 Le titre de la vapeur
::def Titre $x$ | la fraction massique de vapeur dans un mélange liquide-vapeur : $x = m_{vapeur}/m_{totale}$. $x = 0$ pour le liquide saturé, $x = 1$ pour la vapeur saturée sèche.
Toute grandeur massique du mélange se calcule par une moyenne pondérée :
$$v = v_f + x\,v_{fg} \qquad h = h_f + x\,h_{fg} \qquad s = s_f + x\,s_{fg}$$
avec $v_{fg} = v_g - v_f$, $h_{fg} = h_g - h_f$ (chaleur latente de vaporisation), $s_{fg} = h_{fg}/T_{sat}$. Inversement, connaissant $h$ ou $s$, on trouve le titre : $x = \frac{s - s_f}{s_{fg}}$.

## VII.3 Les tables de vapeur
Extrait de la table de la vapeur saturée (entrée par la pression) :
::table
| $p$ (kPa) | $T_{sat}$ (°C) | $v_g$ (m³/kg) | $h_f$ | $h_{fg}$ | $h_g$ (kJ/kg) | $s_f$ | $s_{fg}$ | $s_g$ (kJ/kg·K) |
| 10 | 45,81 | 14,674 | 191,83 | 2 392,8 | 2 584,7 | 0,6493 | 7,5009 | 8,1502 |
| 100 | 99,63 | 1,6940 | 417,46 | 2 258,0 | 2 675,5 | 1,3026 | 6,0568 | 7,3594 |
| 200 | 120,23 | 0,8857 | 504,70 | 2 201,9 | 2 706,7 | 1,5301 | 5,5970 | 7,1271 |
| 350 | 138,88 | 0,5243 | 584,33 | 2 148,1 | 2 732,4 | 1,7275 | 5,2130 | 6,9405 |
| 1 000 | 179,91 | 0,1944 | 762,81 | 2 015,3 | 2 778,1 | 2,1387 | 4,4478 | 6,5865 |
| 2 000 | 212,42 | 0,0996 | 908,79 | 1 890,7 | 2 799,5 | 2,4474 | 3,8935 | 6,3409 |
| 5 000 | 263,99 | 0,0394 | 1 154,2 | 1 640,1 | 2 794,3 | 2,9202 | 3,0532 | 5,9734 |
::end
Vapeur surchauffée (quelques états) :
::table
| $p$ | $T$ (°C) | $v$ (m³/kg) | $u$ (kJ/kg) | $h$ (kJ/kg) | $s$ (kJ/kg·K) |
| 1 MPa | 250 | 0,2327 | 2 709,9 | 2 942,6 | 6,9247 |
| 3 MPa | 300 | 0,0811 | 2 750,1 | 2 993,5 | 6,5390 |
| 4 MPa | 400 | 0,0734 | 2 919,9 | 3 213,6 | 6,7690 |
| 5 MPa | 400 | 0,0578 | 2 906,6 | 3 195,7 | 6,6459 |
::end
Entre deux lignes d'une table, on interpole linéairement : $y = y_1 + (y_2 - y_1)\frac{x - x_1}{x_2 - x_1}$.
::note Les valeurs ci-dessus viennent des tables standard et sont arrondies. La table distribuée par ton professeur peut différer sur le dernier chiffre : à l'examen, utilise la sienne.

## VII.4 Les diagrammes (T, s) et (h, s) de la vapeur
Dans le diagramme $(T, s)$, la **courbe de saturation** forme une cloche : à gauche le liquide saturé, à droite la vapeur saturée sèche, au sommet le point critique. Sous la cloche, une isobare est aussi une isotherme : c'est une droite horizontale, et l'aire sous elle vaut la chaleur latente $h_{fg} = T_{sat}\,s_{fg}$. Hors de la cloche, côté vapeur surchauffée, les isobares remontent comme celles d'un gaz.
Le diagramme de **Mollier** $(h, s)$ montre les lignes de titre constant sous la cloche et les isothermes dans la zone surchauffée. Une détente isentropique dans une turbine y est un trait vertical : sa longueur est le travail idéal en kJ/kg.

::q De la vapeur à 100 kPa a une entropie $s$ = 7,0 kJ/(kg·K). Dans quel état est-elle ? | Liquide comprimé | *Vapeur humide | Vapeur surchauffée | À 100 kPa, $s_f = 1{,}30$ et $s_g = 7{,}36$. Comme $s_f < 7{,}0 < s_g$, c'est un mélange : $x = (7{,}0 - 1{,}30)/6{,}06 = 0{,}94$.

# VIII. Les cycles moteurs
Un cycle moteur transforme en travail une partie de la chaleur reçue. On étudie d'abord les **cycles standards à air** (le fluide est de l'air, gaz parfait, et les transformations sont réversibles), puis le cycle à vapeur de Rankine. Les rendements réels sont plus faibles, mais les cycles idéaux montrent sur quels paramètres agir.

::type Cycle à gaz idéal : Otto ou Diesel | Recueil : exercices 33, 34, 35, 36
demande: « Taux de compression 8, début de compression à 0,1 MPa et 15 °C, chaleur absorbée 1,8 MJ/kg : états et rendement ».
sens: Quatre évolutions connues : compression isentropique, apport de chaleur (à $v$ constant pour Otto, à $p$ constant pour Diesel), détente isentropique, rejet à $v$ constant.
loi: $$\eta_{\text{Otto}} = 1 - \frac{1}{r^{\gamma - 1}} \qquad \eta = 1 - \frac{|Q_{\text{cédée}}|}{Q_{\text{reçue}}}$$
etape: État 2 : $T_2 = T_1\,r^{\gamma - 1}$ et $p_2 = p_1\,r^{\gamma}$.
etape: État 3 : $T_3 = T_2 + q/c_v$ (Otto) ou $T_3 = T_2 + q/c_p$ (Diesel).
etape: État 4 par la détente isentropique.
etape: Rendement par la formule, et vérification par $1 - |q_{41}|/q_{23}$.
piege: $r$ est un rapport de **volumes**, pas de pressions.
::ex Cycle Otto standard, taux de compression 8. Début de compression : 0,1 MPa et 15 °C. Chaleur reçue : 1,8 MJ/kg. États et rendement ? (air : $\gamma$ = 1,4 ; $c_v$ = 0,718 kJ/kg·K) | Exercice 33 du recueil
- 1→2 isentropique : $T_2 = 288 \times 8^{0,4} = 662$ K ; $p_2 = 0{,}1 \times 8^{1,4} = 1{,}84$ MPa.
- 2→3 isochore : $T_3 = 662 + \frac{1\,800}{0{,}718} = 3\,169$ K ; $p_3 = 1{,}84 \times \frac{3\,169}{662} = 8{,}80$ MPa.
- 3→4 isentropique : $T_4 = \frac{3\,169}{8^{0,4}} = 1\,379$ K ; $p_4 = \frac{8{,}80}{8^{1,4}} = 0{,}48$ MPa.
- $\eta = 1 - \frac{1}{8^{0,4}} = 0{,}565$. Vérification : $1 - \frac{c_v(T_4 - T_1)}{q_c} = 1 - \frac{0{,}718 \times 1\,091}{1\,800} = 0{,}565$.
= $\eta \approx 56{,}5$ %, $T_{max} \approx 3\,170$ K, $p_{max} \approx 8{,}8$ MPa. Le rendement de Carnot entre 288 K et 3 169 K vaudrait 91 %.
::end
::fin
::type Turbine à gaz (Brayton) avec rendements isentropiques | Recueil : exercices 27 à 32
demande: « T max 760 °C, T min 20 °C, rapport de pressions 7, rendements 0,85 et 0,83 : rendement thermique et rapport des travaux ».
sens: Cycle ouvert : compresseur, chambre de combustion, turbine. Les rendements isentropiques font baisser le travail net.
loi: $$\eta = \frac{w_{\text{turbine}} - w_{\text{compresseur}}}{q_{\text{reçue}}} \qquad \text{rapport des travaux} = \frac{w_{\text{net}}}{w_{\text{turbine}}}$$
etape: Compression : $T_{2s}$ par l'isentropique, puis $T_2$ par le rendement du compresseur.
etape: Détente : $T_{4s}$ par l'isentropique, puis $T_4$ par le rendement de la turbine.
etape: Travaux et chaleur : $c_p \Delta T$ pour chaque machine.
etape: Rendement et rapport des travaux.
piege: Si une turbine entraîne seulement le compresseur (deux turbines en série), son travail est **égal** à celui du compresseur : c'est l'équation qui donne la température intermédiaire.
::ex Cycle Brayton à air : T max 760 °C, T min 20 °C, rapport des pressions 7. Rendements isentropiques : compression 0,85, détente 0,83. Rendement thermique et rapport des travaux ? | Exercice 31 du recueil
- Compression : $T_{2s} = 293 \times 7^{0,286} = 511$ K ; réelle : $T_2 = 293 + \frac{218}{0{,}85} = 550$ K.
- Détente : $T_{4s} = \frac{1\,033}{7^{0,286}} = 593$ K ; réelle : $T_4 = 1\,033 - 0{,}83 \times 440{,}6 = 667$ K.
- Par kg et en divisant par $c_p$ : compresseur $256{,}5$ K, turbine $365{,}7$ K, chaleur reçue $1\,033 - 549{,}6 = 483{,}5$ K.
- $\eta = \frac{365{,}7 - 256{,}5}{483{,}5} = 0{,}226$. Rapport des travaux : $\frac{109{,}2}{365{,}7} = 0{,}30$.
= $\eta \approx 22{,}6$ % (contre 42,6 % en cycle idéal) et rapport des travaux $\approx 0{,}30$ : le compresseur absorbe 70 % du travail de la turbine.
::end
::fin
::type Centrale à vapeur (Rankine) | Recueil : exercices 38 à 46
demande: « Rendement d'un cycle de Rankine, condenseur à 10 kPa, chaudière à 2 MPa », « avec surchauffe », « avec resurchauffe ».
sens: Pompe, chaudière, turbine, condenseur. L'eau change de phase : tout se lit dans les tables.
loi: $$w_{\text{pompe}} = v_f\,(p_2 - p_1) \qquad \eta = \frac{(h_3 - h_4) - w_{\text{pompe}}}{h_3 - h_2}$$
etape: État 1 (sortie du condenseur) : liquide saturé à la basse pression.
etape: État 2 : $h_2 = h_1 + w_{\text{pompe}}$.
etape: État 3 (sortie de chaudière) dans la table ; état 4 à même entropie, avec son titre.
etape: Rendement.
piege: Le travail de la pompe est petit (quelques kJ/kg) mais il faut le compter.
piege: Un titre en sortie de turbine sous 0,88 abîme les aubes : c'est pour ça qu'on surchauffe.
::ex Cycle de Rankine standard : chaudière à 2 MPa (vapeur saturée), condenseur à 10 kPa. Rendement ? | Exercice 38 du recueil
- Entrée turbine (2 MPa, vapeur saturée) : $h_3 = 2\,799{,}5$ kJ/kg et $s_3 = 6{,}3409$ kJ/(kg·K).
- Détente isentropique jusqu'à 10 kPa : $x_4 = \frac{6{,}3409 - 0{,}6493}{7{,}5009} = 0{,}759$ ; $h_4 = 191{,}83 + 0{,}759 \times 2\,392{,}8 = 2\,007$ kJ/kg.
- Turbine : $w_t = 2\,799{,}5 - 2\,007 = 792$ kJ/kg. Pompe : $w_p = 0{,}00101 \times (2\,000 - 10) = 2{,}0$ kJ/kg.
- Chaleur reçue : $q_c = 2\,799{,}5 - (191{,}83 + 2{,}0) = 2\,606$ kJ/kg.
- $\eta = \frac{792 - 2}{2\,606}$.
= $\eta \approx 30{,}3$ %. La vapeur sort de la turbine avec 24 % d'eau : trop pour les aubes. La surchauffe corrige ce défaut.
::end
::ex Même cycle, mais la vapeur quitte la chaudière surchauffée à 4 MPa et 400 °C (condenseur à 10 kPa). Rendement et titre en sortie de turbine ? | Exercice 39 du recueil
- Entrée turbine : $h_3 = 3\,213{,}6$ kJ/kg et $s_3 = 6{,}7690$ kJ/(kg·K).
- $x_4 = \frac{6{,}7690 - 0{,}6493}{7{,}5009} = 0{,}816$ et $h_4 = 191{,}83 + 0{,}816 \times 2\,392{,}8 = 2\,144$ kJ/kg.
- $w_t = 1\,069{,}6$ kJ/kg ; $w_p = 0{,}00101 \times 3\,990 = 4{,}0$ kJ/kg ; $q_c = 3\,213{,}6 - 195{,}9 = 3\,017{,}7$ kJ/kg.
- $\eta = \frac{1\,069{,}6 - 4{,}0}{3\,017{,}7}$.
= $\eta \approx 35{,}3$ % et $x_4 \approx 0{,}82$. La surchauffe et la pression plus élevée font gagner 5 points de rendement.
::end
::fin
::reco « Cycle à air : compression isentropique, apport de chaleur à volume constant, détente isentropique, rejet à volume constant. » Quel cycle ? | Brayton | Diesel | *Otto | Apport de chaleur à volume constant : c'est le cycle Otto (moteur à essence).

## VIII.1 Méthode générale
- Numéroter les états et tracer le cycle en $(p, v)$ et $(T, s)$.
- Calculer $p$, $v$, $T$ (ou $h$, $s$) en chaque point, transformation par transformation.
- Chaleur reçue $q_c$, chaleur cédée $q_f$, travail net $w_{net} = q_c - q_f$.
- Rendement thermique $\eta = \frac{w_{net}}{q_c} = 1 - \frac{q_f}{q_c}$. Le comparer à Carnot entre les températures extrêmes.

## VIII.2 Le cycle Otto (moteur à essence)
Compression isentropique 1→2, apport de chaleur à volume constant 2→3 (combustion très rapide), détente isentropique 3→4, rejet à volume constant 4→1. Le **taux de compression** est $r = V_1/V_2$.
::demo Rendement du cycle Otto
$q_c = c_v(T_3 - T_2)$ et $q_f = c_v(T_4 - T_1)$, donc $\eta = 1 - \frac{T_4 - T_1}{T_3 - T_2}$.
Les deux isentropiques travaillent entre les mêmes volumes : $T_2 = T_1\,r^{\gamma-1}$ et $T_3 = T_4\,r^{\gamma-1}$.
Donc $T_3 - T_2 = r^{\gamma-1}(T_4 - T_1)$, et :
$$\eta_{Otto} = 1 - \frac{1}{r^{\gamma - 1}}$$
::end
Le rendement ne dépend que du taux de compression. On ne peut pas augmenter $r$ indéfiniment : au-delà de 10 à 12, le mélange s'auto-enflamme avant l'étincelle (cliquetis).
::viz cycles Compare les cycles Otto, Diesel et Brayton et fais varier le taux de compression.

## VIII.3 Le cycle Diesel
La chaleur est apportée à **pression constante** 2→3 (injection progressive du gazole). Avec le rapport d'injection $r_c = V_3/V_2$ :
$$\eta_{Diesel} = 1 - \frac{1}{r^{\gamma-1}}\cdot\frac{r_c^{\gamma} - 1}{\gamma\,(r_c - 1)}$$
Le facteur de droite est plus grand que 1 : à taux de compression égal, le Diesel a un rendement plus faible que l'Otto. Mais il fonctionne avec $r$ = 16 à 22 sans cliquetis (on ne comprime que de l'air). Exemple : $r = 18$ et $r_c = 2$ donnent $\eta = 63{,}2$ %, contre 68,5 % pour un Otto à $r = 18$ (impossible en pratique) et 56,5 % pour un Otto réaliste à $r = 8$.

## VIII.4 Le cycle de Brayton (turbine à gaz)
Compresseur (isentropique 1→2), chambre de combustion (isobare 2→3), turbine (isentropique 3→4), rejet isobare 4→1 (cycle ouvert : l'air chaud sort à l'atmosphère). Avec le rapport des pressions $r_p = p_2/p_1$ :
$$\eta_{Brayton} = 1 - \frac{1}{r_p^{(\gamma-1)/\gamma}}$$
Pour $r_p = 7$ : 42,6 % en cycle idéal. En réalité, le compresseur consomme une grande part du travail de la turbine (le **rapport des travaux** $w_{net}/w_{turbine}$ est faible), et ses pertes pèsent lourd. On améliore le cycle par **régénération** (les gaz chauds de sortie préchauffent l'air avant la chambre), par refroidissement intermédiaire de la compression et par réchauffage entre deux turbines.

## VIII.5 Le cycle de Rankine (centrale à vapeur)
Quatre éléments : la **pompe** comprime l'eau liquide (1→2), la **chaudière** la chauffe, la vaporise et éventuellement la surchauffe à pression constante (2→3), la **turbine** détend la vapeur (3→4), le **condenseur** la condense à basse pression (4→1).
$$w_t = h_3 - h_4 \qquad w_p = v_1(p_2 - p_1) \qquad q_c = h_3 - h_2 \qquad \eta = \frac{w_t - w_p}{q_c}$$
Le travail de la pompe est très faible devant celui de la turbine (le liquide a un volume massique mille fois plus petit que la vapeur) : c'est le grand avantage du cycle à vapeur sur la turbine à gaz.
Améliorations : **surchauffe** (cycle de Hirn : rendement plus élevé et vapeur plus sèche en fin de détente), **resurchauffe** entre deux turbines, **soutirage** de vapeur pour réchauffer l'eau d'alimentation, baisse de la pression du condenseur.
::q Pour un cycle Otto idéal, de quoi dépend le rendement ? | De la chaleur reçue | *Du seul taux de compression (et de $\gamma$) | De la température maximale | $\eta = 1 - 1/r^{\gamma-1}$ : la chaleur reçue et $T_{max}$ changent le travail produit, pas le rendement du cycle idéal.

# IX. Les cycles inverses : réfrigération et pompe à chaleur
Un cycle parcouru dans le sens inverse reçoit du travail pour prendre de la chaleur à une source froide et la rejeter à une source chaude. Un **réfrigérateur** sert à refroidir la source froide ; une **pompe à chaleur** sert à chauffer la source chaude.

::type Coefficient de performance d'un cycle frigorifique | Recueil : exercices 47, 48
demande: « Cycle frigorifique standard à air… COP et débit d'air pour une puissance frigorifique donnée ».
sens: Un réfrigérateur dépense du travail pour prendre de la chaleur au froid. Le COP dit combien de chaleur est prise pour 1 kJ de travail.
loi: $$\text{COP}_{\text{froid}} = \frac{q_{\text{froid}}}{w_{\text{net}}} \qquad \text{COP}_{\text{Carnot}} = \frac{T_f}{T_c - T_f}$$
etape: Calculer les températures de chaque point (isentropiques pour les machines).
etape: Chaleur prise au froid : $q = c_p\,(T_1 - T_4)$.
etape: Travail net : compresseur moins turbine de détente.
etape: COP, puis débit $= $ puissance frigorifique $/\,q$.
piege: Le COP peut être plus grand que 1 : ce n'est pas un rendement.
::ex Cycle frigorifique standard à air. L'air entre dans le compresseur à 0,1 MPa et −20 °C et en sort à 0,5 MPa. Il entre dans la turbine de détente à 15 °C. COP et débit d'air pour une puissance frigorifique de 1 kW ? | Exercice 47 du recueil
- Compression isentropique : $T_2 = 253{,}15 \times 5^{0,286} = 400{,}9$ K.
- Détente isentropique depuis 288,15 K : $T_4 = \frac{288{,}15}{5^{0,286}} = 181{,}9$ K.
- Froid produit : $q_f = c_p(T_1 - T_4) = 1{,}005 \times 71{,}2 = 71{,}6$ kJ/kg.
- Travaux : compresseur $1{,}005 \times 147{,}8 = 148{,}5$ kJ/kg ; turbine $1{,}005 \times 106{,}2 = 106{,}7$ kJ/kg ; net $41{,}8$ kJ/kg.
- $COP_f = \frac{71{,}6}{41{,}8} = 1{,}71$. Débit : $\dot{m} = \frac{1}{71{,}6} = 0{,}0140$ kg/s.
= $COP \approx 1{,}71$ et $\dot{m} \approx 0{,}014$ kg/s (50 kg/h). Le cycle à air a un COP faible ; on l'utilise surtout en aviation, où l'air est déjà disponible.
::end
::fin
::reco « Une installation prend 5 kW au froid en recevant 2 kW de travail. » Que calcules-tu en premier ? | *$\text{COP} = 5/2 = 2{,}5$ | $\eta = 2/5$ | $\Delta s$ | Le COP est la chaleur prise au froid divisée par le travail reçu.

## IX.1 Coefficients de performance
$$COP_f = \frac{q_f}{w} \qquad COP_{pac} = \frac{q_c}{w} = COP_f + 1 \qquad COP_{f,\,Carnot} = \frac{T_f}{T_c - T_f}$$
Un COP est souvent supérieur à 1 : ce n'est pas un rendement, car la machine déplace de la chaleur au lieu de la produire.

## IX.2 Le cycle à compression de vapeur
C'est le cycle des réfrigérateurs et des climatiseurs : un fluide frigorigène s'évapore dans l'**évaporateur** en prenant la chaleur de la source froide (isobare et isotherme), est comprimé (isentropique dans le cycle idéal), se condense dans le **condenseur** en rejetant la chaleur, puis traverse un **détendeur** (vanne de laminage, isenthalpique : $h_4 = h_3$).
$$q_f = h_1 - h_4 \qquad w = h_2 - h_1 \qquad COP_f = \frac{h_1 - h_4}{h_2 - h_1}$$
Les enthalpies se lisent dans les tables du fluide (R-134a, ammoniac) ou sur le diagramme $(\log p, h)$.

## IX.3 Le cycle frigorifique à air (Brayton inverse)

# X. La combustion
La combustion fournit la chaleur des fours, des chaudières, des moteurs et des turbines à gaz. Le calcul de combustion répond à trois questions : combien d'air faut-il, quelle est la composition des fumées, et quelle chaleur ou quelle température obtient-on.

::type Air nécessaire et composition des fumées | Recueil : exercices 49 à 55
demande: « On brûle de l'hexane avec un excès d'air de 1,15 : composition des fumées », « rapport stœchiométrique air/combustible ».
sens: On équilibre la réaction : le carbone donne du CO₂, l'hydrogène de l'eau. L'air apporte 3,76 moles d'azote par mole d'oxygène.
loi: $$\mathrm{C_xH_y} + \lambda\left(x + \tfrac{y}{4}\right)(\mathrm{O_2} + 3{,}76\,\mathrm{N_2}) \rightarrow x\,\mathrm{CO_2} + \tfrac{y}{2}\,\mathrm{H_2O} + (\lambda - 1)\left(x + \tfrac{y}{4}\right)\mathrm{O_2} + 3{,}76\,\lambda\left(x + \tfrac{y}{4}\right)\mathrm{N_2}$$
etape: Écrire la combustion complète et calculer l'oxygène stœchiométrique $x + y/4$.
etape: Multiplier par le facteur d'air $\lambda$ ; ajouter l'azote ($\times 3{,}76$).
etape: Compter chaque gaz des fumées et le total.
etape: Fractions en % ; fumées **sèches** = sans l'eau.
piege: « Excès d'air de 1,15 » se lit ici comme un **facteur** d'air $\lambda = 1{,}15$ (15 % d'excès). Vérifie la convention de ton professeur.
piege: Rapport air/combustible en masse : masse d'air (28,97 g/mol) sur masse de combustible.
::ex On brûle de l'hexane C₆H₁₄ avec un facteur d'air de 1,15. Composition des fumées ? | Exercice 49 du recueil
- Oxygène stœchiométrique : $x + y/4 = 6 + 14/4 = 9{,}5$ mol par mol d'hexane.
- Avec $\lambda = 1{,}15$ : O₂ apporté $= 10{,}925$ mol ; N₂ $= 3{,}76 \times 10{,}925 = 41{,}08$ mol.
- Fumées : CO₂ 6 ; H₂O 7 ; O₂ en excès $10{,}925 - 9{,}5 = 1{,}425$ ; N₂ 41,08. Total : 55,50 mol.
- Fractions humides : CO₂ 10,8 % ; H₂O 12,6 % ; O₂ 2,6 % ; N₂ 74,0 %.
- Fumées sèches (sans l'eau, 48,50 mol) : CO₂ 12,4 % ; O₂ 2,9 % ; N₂ 84,7 %.
= Fumées humides : 10,8 % CO₂, 12,6 % H₂O, 2,6 % O₂, 74,0 % N₂. L'analyseur de fumées mesure les fumées sèches : 12,4 % CO₂ et 2,9 % O₂. Rapport air/combustible : 17,5 kg/kg.
::end
::ex Essence assimilée à l'octane C₈H₁₈. (a) Rapport stœchiométrique air/combustible ; (b) avec un facteur d'air de 1,2 : fumées sèches et eau produite. | Exercice 51 du recueil
- (a) $x + y/4 = 8 + 4{,}5 = 12{,}5$ mol d'O₂, soit $12{,}5 \times 4{,}76 = 59{,}5$ mol d'air ($1\,724$ g) pour 114 g d'octane : $A/C = 15{,}1$.
- (b) O₂ apporté : 15 mol ; N₂ : 56,4 mol. Fumées sèches : CO₂ 8 ; O₂ 2,5 ; N₂ 56,4 ; total 66,9 mol.
- Composition sèche : CO₂ 12,0 % ; O₂ 3,7 % ; N₂ 84,3 %.
- Eau : 9 mol de H₂O (162 g) pour 114 g d'octane, soit 1,42 kg d'eau par kg d'essence.
= $A/C = 15{,}1$ kg/kg (18,1 avec $\lambda = 1{,}2$). Fumées sèches : 12,0 % CO₂, 3,7 % O₂, 84,3 % N₂. Eau : 1,42 kg/kg.
::end
::fin
::type Température de flamme adiabatique | Recueil : exercices 56, 57
demande: « Établir l'expression de la température de flamme adiabatique… ».
sens: Sans pertes, toute la chaleur de la réaction chauffe les fumées.
loi: $$\text{PCI} = \sum_{\text{fumées}} n_i\,\bar c_{p,i}\,(T_{ad} - T_0)$$
etape: Écrire la réaction et les moles de fumées.
etape: Égaler la chaleur de réaction aux échauffements des fumées.
etape: Isoler $T_{ad}$.
piege: Plus l'excès d'air est grand, plus la flamme est froide : l'air en trop absorbe de la chaleur.
::fin
::reco « Quel volume d'air faut-il pour brûler 1 kmol de méthane CH₄ avec 20 % d'excès d'air ? » Quelle est la première étape ? | *Équilibrer CH₄ + 2 O₂ → CO₂ + 2 H₂O | Calculer la température de flamme | Appliquer $pV = mrT$ aux fumées | Il faut d'abord l'oxygène stœchiométrique (2 kmol), puis multiplier par 1,2 et par 4,76.

## X.1 L'air de combustion
On assimile l'air à 21 % d'O₂ et 79 % de N₂ en moles, soit 3,76 mol de N₂ par mole d'O₂ ; une mole d'O₂ vient avec 4,76 moles d'air. L'azote ne brûle pas : il traverse le foyer et sort dans les fumées.
Pour un hydrocarbure $C_xH_y$, la réaction **stœchiométrique** (juste assez d'oxygène) est :
$$C_xH_y + \left(x + \frac{y}{4}\right)(O_2 + 3{,}76\,N_2) \rightarrow x\,CO_2 + \frac{y}{2}\,H_2O + 3{,}76\left(x + \frac{y}{4}\right)N_2$$
En pratique, on brûle avec un **excès d'air** $\lambda > 1$ (facteur d'air, ou coefficient d'excès) pour que tout le combustible trouve de l'oxygène. Les fumées contiennent alors de l'O₂ en plus : $(\lambda - 1)(x + y/4)$ moles.
::def Rapport air / combustible | la masse d'air apportée par kilogramme de combustible : $A/C = \frac{\lambda\,(x + y/4) \times 4{,}76 \times 28{,}97}{M_{comb}}$. Méthane : 17,2 kg/kg à la stœchiométrie ; octane : 15,1 kg/kg.

## X.2 Pouvoir calorifique et température de flamme
- Le **pouvoir calorifique** est la chaleur dégagée par la combustion complète d'un kilogramme (ou d'un m³) de combustible, produits ramenés à 25 °C. **PCS** (supérieur) si l'eau des fumées est condensée, **PCI** (inférieur) si elle reste vapeur : $PCS - PCI = m_{eau} \times h_{fg}$. Les chaudières et les fours se calculent sur le PCI.
- La **température de flamme adiabatique** est celle des fumées quand toute la chaleur de combustion sert à les chauffer : $-\Delta H_{comb} = \sum_i n_i \int_{298}^{T_{ad}} c_{p,i}\,dT$, la somme portant sur les produits. Avec des $c_p$ constants : $T_{ad} = 298 + \frac{-\Delta H_{comb}}{\sum n_i\,c_{p,i}}$. L'excès d'air abaisse $T_{ad}$, car il faut chauffer de l'O₂ et du N₂ inutiles ; c'est la logique demandée à l'exercice 57 du recueil.

# XI. Les tuyères
Une tuyère transforme l'enthalpie d'un fluide en énergie cinétique : elle accélère la vapeur avant les aubes d'une turbine, ou les gaz d'éjection d'un réacteur. Un diffuseur fait l'inverse.

::type Sections au col et à la sortie d'une tuyère | Recueil : exercices 58 à 65
demande: « Air à 860 kPa et 190 °C, sortie à 1,03 bar, débit 2 kg/s : section au col et à la sortie ».
sens: Au col, la vitesse égale la vitesse du son et la pression vaut la pression critique. On calcule la vitesse et le volume massique, puis la section par le débit.
loi: $$p^* = p_0\left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma}{\gamma - 1}} \qquad c = \sqrt{2\,c_p\,(T_0 - T)} \qquad A = \frac{\dot m\,v}{c}$$
etape: Pression critique au col (air : $p^* = 0{,}528\,p_0$) ; comparer à la pression de sortie pour choisir la forme.
etape: Au col : $T^*$ par l'isentropique, $c^*$, $v^* = rT^*/p^*$, puis $A^*$.
etape: À la sortie : même méthode avec la pression de sortie.
etape: Si un rendement isentropique est donné : $T_{\text{réelle}} = T_0 - \eta\,(T_0 - T_s)$.
piege: Vapeur d'eau surchauffée : $p^*/p_0 = 0{,}546$ ; vapeur saturée : $0{,}577$.
::ex Air à 860 kPa et 190 °C, tuyère convergente-divergente, sortie à 1,03 bar, débit 2 kg/s, vitesse d'entrée négligeable. Sections au col et à la sortie ? | Exercice 58 du recueil
- Col : $p^* = 0{,}528 \times 860 = 454$ kPa ; $T^* = 463 \times \frac{2}{2{,}4} = 386$ K ; $c^* = \sqrt{1{,}4 \times 287 \times 386} = 394$ m/s ; $v^* = \frac{r\,T^*}{p^*} = 0{,}244$ m³/kg.
- $A^* = \frac{\dot{m}\,v^*}{c^*} = \frac{2 \times 0{,}244}{394} = 12{,}4$ cm².
- Sortie : $T_2 = 463 \times (103/860)^{0,286} = 253$ K ; $c_2 = \sqrt{2 \times 1\,005 \times 210} = 650$ m/s ; $v_2 = \frac{0{,}287 \times 253}{103} = 0{,}704$ m³/kg.
- $A_2 = \frac{2 \times 0{,}704}{650} = 21{,}6$ cm².
= Col $\approx 12{,}4$ cm², sortie $\approx 21{,}6$ cm². L'air sort à environ 650 m/s, soit Mach 2,0.
::end
::fin
::reco « De l'air à 3 bar se détend dans une tuyère jusqu'à 2 bar. » Quelle forme de tuyère ? | *Convergente | Convergente-divergente | Divergente | $p^* = 0{,}528 \times 3 = 1{,}58$ bar, plus bas que 2 bar : on n'atteint pas la vitesse du son, une tuyère convergente suffit.

## XI.1 Vitesse de sortie
Tuyère adiabatique, sans travail, vitesse d'entrée $c_1$ : $c_2 = \sqrt{c_1^2 + 2(h_1 - h_2)}$. Pour une détente isentropique d'un gaz parfait depuis l'état d'arrêt ($c_1 \approx 0$, $p_0$, $T_0$) :
$$c_2 = \sqrt{2\,c_p\,T_0\left[1 - \left(\frac{p_2}{p_0}\right)^{\frac{\gamma-1}{\gamma}}\right]}$$
Le **nombre de Mach** compare la vitesse à celle du son : $M = c/a$, avec $a = \sqrt{\gamma\,r\,T}$ pour un gaz parfait.

## XI.2 Convergente ou convergente-divergente
::demo Relation d'Hugoniot entre section et vitesse
Débit constant : $\ln\rho + \ln A + \ln c = \text{cte}$, donc $\frac{d\rho}{\rho} + \frac{dA}{A} + \frac{dc}{c} = 0$.
Écoulement isentropique : $dh = v\,dp$ et $dh + c\,dc = 0$, donc $\frac{dp}{\rho} = -c\,dc$.
Avec $dp = a^2\,d\rho$ (définition de la vitesse du son) : $\frac{d\rho}{\rho} = -\frac{c\,dc}{a^2} = -M^2\frac{dc}{c}$.
On remplace : $\frac{dA}{A} = (M^2 - 1)\frac{dc}{c}$.
::end
- En subsonique ($M < 1$), accélérer ($dc > 0$) demande une section qui **diminue** : tuyère convergente.
- En supersonique ($M > 1$), accélérer demande une section qui **augmente** : partie divergente.
- $M = 1$ ne peut être atteint qu'au **col**, la section la plus étroite.

## XI.3 Pression critique et débit maximal
Au col d'une tuyère amorcée, la vitesse vaut la vitesse du son. La pression y prend la valeur **critique** :
$$\frac{p^*}{p_0} = \left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma}{\gamma - 1}} \qquad \frac{T^*}{T_0} = \frac{2}{\gamma + 1}$$
::table
| Fluide | $\gamma$ | $p^*/p_0$ |
| Air, gaz diatomiques | 1,40 | 0,528 |
| Vapeur surchauffée | 1,30 | 0,546 |
| Vapeur humide | 1,135 | 0,577 |
::end
Si la pression de sortie est supérieure à $p^*$, une tuyère convergente suffit. Si elle est plus basse, il faut une tuyère convergente-divergente : le débit est alors fixé par le col (débit maximal, ou « bloqué ») et vaut $\dot{m} = \frac{A^*\,c^*}{v^*}$.
::q Une tuyère reçoit de l'air à 6 bar et le détend jusqu'à 1 bar. Quelle forme doit-elle avoir ? | Convergente | *Convergente-divergente | Divergente | $p^* = 0{,}528 \times 6 = 3{,}17$ bar. La sortie (1 bar) est plus basse que $p^*$ : l'écoulement devient supersonique après le col, il faut une partie divergente.
`;
