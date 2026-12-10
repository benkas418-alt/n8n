// Thermodynamique chimique et cinétique : cours complet.
// Plan suivi : cours « Thermodynamique et cinétique chimique » du Dr A. Fasla (USTO-MB, 2020-2021),
// et le recueil d'exercices corrigés de thermodynamique chimique de K. Nabih, A. Rhalib Kniazeva et F. Cherkaoui El Moursli.
// Le texte est rédigé pour Forge ; les données numériques sont des valeurs standard (tables NIST / CRC) et chaque calcul a été refait.
window.FORGE_COURS = window.FORGE_COURS || {};
window.FORGE_COURS.chimphys = String.raw`
# I. Notions de base et outils mathématiques
La thermodynamique étudie les échanges d'énergie (chaleur et travail) entre un système et son extérieur, et prévoit dans quel sens une transformation peut se faire. Elle ne dit rien de la **vitesse** : c'est le rôle de la cinétique (chapitres VII et VIII). Ce premier chapitre fixe le vocabulaire et l'outil mathématique dont tout le reste dépend : la différentielle totale exacte.

## I.1 Système, extérieur, univers
::def Système | la portion de matière que l'on étudie, délimitée par une frontière réelle ou fictive. Tout le reste est le **milieu extérieur** ; système et extérieur forment l'**univers**.
On classe les systèmes selon ce qui traverse leur frontière :
::table
| Système | Matière échangée | Énergie échangée | Exemple |
| Ouvert | oui | oui | four à cuve alimenté en continu, turbine |
| Fermé | non | oui | gaz dans un cylindre à piston, autoclave scellé |
| Isolé | non | non | calorimètre idéal ; l'univers lui-même |
::end
Un système est **homogène** s'il ne contient qu'une phase (un mélange de gaz, une solution aqueuse), **hétérogène** s'il en contient plusieurs (un minerai en suspension dans une pulpe, de la glace dans l'eau). Une **phase** est une région où toutes les propriétés intensives varient continûment.
::q Une cuve de lixiviation, fermée, où l'on n'ajoute ni ne retire rien pendant l'essai, mais qui est chauffée : quel type de système ? | Ouvert | *Fermé | Isolé | Pas de matière échangée, mais de la chaleur entre : système fermé.

## I.2 Variables d'état, grandeurs intensives et extensives
L'état d'un système à l'équilibre est décrit par un petit nombre de **variables d'état** : pression $P$, volume $V$, température $T$, quantités de matière $n_i$. Elles ne sont pas indépendantes : une **équation d'état** les relie. Pour un gaz parfait :
$$PV = nRT \qquad R = 8{,}314\ \mathrm{J\,mol^{-1}\,K^{-1}} = 0{,}082\ \mathrm{L\,atm\,mol^{-1}\,K^{-1}}$$
- Une grandeur **extensive** est proportionnelle à la quantité de matière : $V$, $m$, $n$, $U$, $H$, $S$, $G$. Si l'on réunit deux systèmes identiques, elle double.
- Une grandeur **intensive** n'en dépend pas : $P$, $T$, masse volumique, fraction molaire, toute grandeur **molaire** ($V_m = V/n$).
Le rapport de deux grandeurs extensives est intensif. C'est pourquoi les tables donnent des grandeurs molaires : $\Delta_f H^\circ$ en kJ/mol, $S^\circ$ en J/(mol·K).
::note Toujours travailler en unités SI cohérentes : $P$ en Pa, $V$ en m³, $T$ en K. Avec $R = 0{,}082$, il faut $P$ en atm et $V$ en L. Conversions : $1\ \mathrm{atm} = 101\,325\ \mathrm{Pa}$, $1\ \mathrm{bar} = 10^5\ \mathrm{Pa}$, $1\ \mathrm{cal} = 4{,}184\ \mathrm{J}$, $1\ \mathrm{L} = 10^{-3}\ \mathrm{m^3}$.

## I.3 Mélanges gazeux : loi de Dalton
Dans un mélange de gaz parfaits, chaque gaz se comporte comme s'il occupait seul tout le volume. Sa **pression partielle** est
$$P_i = \frac{n_i RT}{V} = x_i\,P \qquad x_i = \frac{n_i}{\sum_j n_j} \qquad \sum_i P_i = P$$
où $x_i$ est la fraction molaire. C'est l'outil de base pour les fumées de combustion, les atmosphères de four et les équilibres en phase gazeuse (chapitre V).
::ex Un four contient 2 mol de N₂, 0,5 mol de O₂ et 0,5 mol de CO₂ à 1 000 K dans 250 L. Pression totale et pressions partielles ? | Exercice d’application
- Quantité totale : $n = 2 + 0{,}5 + 0{,}5 = 3$ mol.
- $P = nRT/V = 3 \times 8{,}314 \times 1000 / 0{,}250 = 99\,768\ \mathrm{Pa} \approx 0{,}998$ bar.
- Fractions molaires : $x_{N_2} = 2/3$, $x_{O_2} = x_{CO_2} = 1/6$.
- $P_{N_2} = 0{,}665$ bar ; $P_{O_2} = P_{CO_2} = 0{,}166$ bar.
= $P \approx 1{,}00$ bar ; $P_{N_2} \approx 0{,}67$ bar ; $P_{O_2} = P_{CO_2} \approx 0{,}17$ bar.
::end

## I.4 Équilibre et transformations
Un système est **en équilibre** quand ses variables d'état ne changent plus et qu'aucun flux (de chaleur, de matière) ne le traverse. Une **transformation** le fait passer d'un état d'équilibre initial à un état final.
- **Quasi-statique** : une suite continue d'états d'équilibre, infiniment lente.
- **Réversible** : quasi-statique **et** sans frottement ni gradient fini ; on peut l'inverser en changeant infiniment peu les contraintes. C'est un cas limite idéal.
- **Irréversible** : toute transformation réelle (détente brusque, mélange, réaction rapide, transfert de chaleur entre corps de températures différentes).
Vocabulaire : **isotherme** ($T$ constante), **isobare** ($P$ constante), **isochore** ($V$ constant), **adiabatique** (aucun échange de chaleur), **monotherme** (contact avec une seule source à $T_{ext}$ fixe), **cycle** (état final = état initial).

## I.5 Fonctions d'état et différentielle totale exacte
Une **fonction d'état** ne dépend que de l'état du système, pas du chemin suivi : $U$, $H$, $S$, $G$, $V$… Sa variation entre deux états est toujours la même : $\Delta F = F_2 - F_1$, et sur un cycle $\oint dF = 0$. En revanche la chaleur $Q$ et le travail $W$ **dépendent du chemin** : on note leurs petites quantités $\delta Q$ et $\delta W$, jamais $dQ$.
Mathématiquement, $F(x,y)$ est une fonction d'état si sa différentielle est **totale exacte** :
$$dF = \left(\frac{\partial F}{\partial x}\right)_y dx + \left(\frac{\partial F}{\partial y}\right)_x dy$$
Critère de Schwarz : une forme $\delta f = M(x,y)\,dx + N(x,y)\,dy$ est une différentielle exacte si et seulement si
$$\left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y$$
::ex Pour une mole de gaz parfait, montrer que $\delta W_{rév} = -P\,dV$ n'est pas une différentielle exacte en variables $(T, V)$, alors que $dV$ l'est. | D'après Fasla, ch. I
- Avec $P = RT/V$ : $\delta W = 0 \cdot dT - \dfrac{RT}{V}\,dV$, donc $M = 0$ et $N = -RT/V$.
- $(\partial M/\partial V)_T = 0$ mais $(\partial N/\partial T)_V = -R/V \neq 0$.
- Le critère de Schwarz n'est pas vérifié : le travail dépend du chemin.
= $\delta W$ n'est pas exacte (le travail n'est pas une fonction d'état). $dV$ l'est trivialement ($M = 0$, $N = 1$).
::end
::retiens Fonction d'état : la variation ne dépend que des états initial et final, donc on peut la calculer sur **n'importe quel chemin**, même imaginaire, qui relie ces états. C'est l'astuce de presque tous les exercices des chapitres III et IV.

## I.6 Le principe zéro et la température
Si A est en équilibre thermique avec C, et B avec C, alors A et B sont en équilibre thermique entre eux. Ce principe fonde la mesure de la température : le thermomètre est le corps C. L'échelle absolue est le kelvin : $T(\mathrm{K}) = \theta(^\circ\mathrm{C}) + 273{,}15$. Toute formule de thermodynamique s'écrit avec $T$ en kelvins.

# II. Premier principe : énergie, travail, chaleur
Le premier principe est un principe de conservation : l'énergie d'un système isolé est constante. Pour un système fermé, il relie trois grandeurs : la variation d'énergie interne $\Delta U$, le travail $W$ et la chaleur $Q$ échangés avec l'extérieur.

## II.1 Convention de signe
Dans ce cours (convention « égoïste », celle de la chimie) : tout ce que le système **reçoit** est compté positivement. $W > 0$ : le système reçoit du travail (compression). $Q > 0$ : il reçoit de la chaleur (réaction endothermique, chauffage).
::note Certains cours de thermodynamique appliquée comptent positif le travail fourni par la machine. Repère la convention de ton professeur au début de chaque cours et ne la change jamais au milieu d'un calcul.

## II.2 Le travail des forces de pression
Un gaz enfermé par un piston de section $A$ subit de l'extérieur la force $F = P_{ext} A$. Quand le piston avance de $dx$ vers l'intérieur, le volume diminue de $dV = -A\,dx$ et le gaz reçoit :
$$\delta W = -P_{ext}\,dV \qquad W = -\int_{V_1}^{V_2} P_{ext}\,dV$$
C'est toujours la pression **extérieure** qui compte. Elle n'est égale à la pression du gaz que pour une transformation réversible. Sur le diagramme de Clapeyron $(P, V)$, $|W|$ est l'aire sous la courbe ; sur un cycle, $|W|$ est l'aire du cycle.
::demo Travail réversible pour un gaz parfait (n moles)
Isochore : $dV = 0$, donc $W = 0$.
Isobare : $W = -P(V_2 - V_1) = -nR(T_2 - T_1)$.
Isotherme réversible : $P_{ext} = P = nRT/V$, donc $W = -\int_{V_1}^{V_2} \frac{nRT}{V}dV = -nRT\ln\frac{V_2}{V_1} = nRT\ln\frac{P_2}{P_1}$.
Adiabatique réversible : $W = \Delta U = nC_v(T_2 - T_1) = \dfrac{P_2V_2 - P_1V_1}{\gamma - 1}$ (démontré en II.7).
::end
::demo Travail irréversible (monotherme, contre une pression extérieure constante)
La pression extérieure passe brusquement de $P_1$ à $P_2$ et reste égale à $P_2$ : $W = -P_2(V_2 - V_1)$.
Pour un gaz parfait revenu à la même température : $W = -P_2\left(\frac{nRT}{P_2} - \frac{nRT}{P_1}\right) = nRT\left(\frac{P_2}{P_1} - 1\right)$.
::end
::ex Comprimer 1 mol de gaz parfait à 300 K de 1 bar à 10 bar : (a) de façon réversible isotherme ; (b) brutalement, avec $P_{ext} = 10$ bar constante, en revenant à 300 K. Comparer les travaux. | D'après Nabih et al., ch. I A
- (a) $W_{rév} = nRT\ln(P_2/P_1) = 8{,}314 \times 300 \times \ln 10 = 5\,743$ J.
- (b) $V_1 = RT/P_1 = 24{,}94$ L ; $V_2 = 2{,}494$ L ; $W_{irr} = -P_2(V_2 - V_1) = -10^6 \times (0{,}002494 - 0{,}02494) = 22\,448$ J.
- Le gaz reçoit environ 4 fois plus de travail dans la compression brutale, pour le même état final.
= $W_{rév} \approx 5{,}7$ kJ ; $W_{irr} \approx 22{,}4$ kJ. La transformation réversible est celle qui demande le **moins** de travail pour comprimer, et qui en **fournit le plus** en détente.
::end

## II.3 La chaleur : capacités thermiques et calorimétrie
Quand un corps reçoit $\delta Q$ sans changer d'état, sa température monte de $dT$ : $\delta Q = C\,dT$, où $C$ (J/K) est la capacité thermique. Rapportée à la masse ou à la quantité de matière : $\delta Q = m\,c\,dT = n\,C_m\,dT$. Pour l'eau liquide, $c = 4{,}18\ \mathrm{J\,g^{-1}\,K^{-1}}$ ($C_m = 75{,}3$ J/(mol·K)).
Au changement d'état (fusion, vaporisation), la température reste constante et la chaleur reçue est la **chaleur latente** : $Q = n\,\Delta_{fus}H$ ou $n\,\Delta_{vap}H$. Eau : $\Delta_{fus}H = 6{,}01$ kJ/mol à 0 °C ; $\Delta_{vap}H = 40{,}66$ kJ/mol à 100 °C.
::def Valeur en eau d'un calorimètre | la masse d'eau $\mu$ qui aurait la même capacité thermique que le calorimètre et ses accessoires. On l'ajoute à la masse d'eau dans les bilans.
Dans un calorimètre isolé et à pression constante, la somme des chaleurs échangées est nulle : $\sum_i Q_i = 0$.
::ex Un calorimètre de valeur en eau 20 g contient 200 g d'eau à 20 °C. On y verse 100 g d'eau à 80 °C. Température d'équilibre ? | D'après Nabih et al., ch. I B
- Bilan : $(200 + 20)\,c\,(T_e - 20) + 100\,c\,(T_e - 80) = 0$ ; $c$ se simplifie.
- $220\,T_e - 4\,400 + 100\,T_e - 8\,000 = 0$, donc $320\,T_e = 12\,400$.
= $T_e = 38{,}75$ °C (sans le calorimètre, on trouverait 40 °C : il absorbe une partie de la chaleur).
::end

## II.4 Énergie interne et premier principe
L'énergie interne $U$ est la somme des énergies microscopiques (agitation des molécules, liaisons, interactions). Elle est une **fonction d'état** et une grandeur extensive. Pour un système fermé :
$$\Delta U = W + Q \qquad dU = \delta W + \delta Q$$
Conséquences immédiates :
- Système isolé : $W = Q = 0$, donc $\Delta U = 0$.
- Cycle : $\Delta U = 0$, donc $W = -Q$ : un moteur ne fournit du travail que s'il reçoit autant de chaleur.
- Isochore sans autre travail : $W = 0$, donc $\Delta U = Q_V$. La chaleur mesurée dans une **bombe calorimétrique** est $\Delta U$.

## II.5 L'enthalpie
Les réactions se font le plus souvent à l'air libre, donc à pression constante. On définit la fonction d'état **enthalpie** :
$$H = U + PV$$
::demo Pourquoi $Q_P = \Delta H$
À $P$ constante (et $P_{ext} = P$), $W = -P(V_2 - V_1)$.
$\Delta U = Q_P - P(V_2 - V_1)$, donc $Q_P = (U_2 + PV_2) - (U_1 + PV_1) = H_2 - H_1$.
::end
::retiens Volume constant : $Q_V = \Delta U$. Pression constante : $Q_P = \Delta H$. Ce sont les deux seuls cas où une chaleur est égale à la variation d'une fonction d'état.

## II.6 Gaz parfait : loi de Joule, capacités molaires, relation de Mayer
**Loi de Joule** : l'énergie interne et l'enthalpie d'un gaz parfait ne dépendent que de la température. On définit
$$C_V = \left(\frac{\partial U}{\partial T}\right)_V \qquad C_P = \left(\frac{\partial H}{\partial T}\right)_P \qquad dU = nC_{V,m}\,dT \qquad dH = nC_{P,m}\,dT$$
et ces deux dernières relations valent pour **toute** transformation d'un gaz parfait, pas seulement isochore ou isobare.
::demo Relation de Mayer
$H = U + PV = U + nRT$ pour un gaz parfait.
On dérive par rapport à $T$ : $nC_{P,m} = nC_{V,m} + nR$.
$$C_{P,m} - C_{V,m} = R \qquad \gamma = \frac{C_{P,m}}{C_{V,m}}$$
::end
Valeurs utiles : gaz monoatomique (He, Ar) $C_{V,m} = \tfrac32 R$, $\gamma = 5/3$ ; diatomique (N₂, O₂, air) à température ordinaire $C_{V,m} = \tfrac52 R$, $\gamma = 1{,}4$.

## II.7 Transformation adiabatique réversible : loi de Laplace
::demo Établir $PV^\gamma = $ constante
Adiabatique : $\delta Q = 0$, donc $dU = \delta W$, soit $nC_{V,m}\,dT = -P\,dV$.
Avec $P = nRT/V$ : $C_{V,m}\dfrac{dT}{T} = -R\dfrac{dV}{V}$.
On divise par $C_{V,m}$ et on utilise $R/C_{V,m} = \gamma - 1$ : $\dfrac{dT}{T} + (\gamma - 1)\dfrac{dV}{V} = 0$.
On intègre : $TV^{\gamma - 1} = $ constante. Avec $T = PV/nR$ : $PV^\gamma = $ constante, et aussi $T^\gamma P^{1-\gamma} = $ constante.
::end
::table
| Transformation (gaz parfait) | $W$ reçu | $Q$ reçue | $\Delta U$ | $\Delta H$ |
| Isochore | $0$ | $nC_{V,m}\Delta T$ | $nC_{V,m}\Delta T$ | $nC_{P,m}\Delta T$ |
| Isobare | $-nR\Delta T$ | $nC_{P,m}\Delta T$ | $nC_{V,m}\Delta T$ | $nC_{P,m}\Delta T$ |
| Isotherme réversible | $nRT\ln(P_2/P_1)$ | $-W$ | $0$ | $0$ |
| Adiabatique réversible | $nC_{V,m}\Delta T$ | $0$ | $nC_{V,m}\Delta T$ | $nC_{P,m}\Delta T$ |
::end
::q Dans une détente adiabatique réversible, la température d'un gaz parfait… | augmente | *diminue | reste constante | Q = 0 et le gaz fournit du travail (W < 0), donc ΔU = W < 0 : T baisse.
::ex 1 mol d'air ($\gamma = 1{,}4$) à 300 K et 1 bar est comprimée de façon adiabatique et réversible jusqu'à 10 bar. Température finale et travail reçu ? | Exercice d’application
- $T^\gamma P^{1-\gamma} = $ cte donne $T_2 = T_1 (P_2/P_1)^{(\gamma-1)/\gamma} = 300 \times 10^{0{,}2857}$.
- $T_2 = 300 \times 1{,}931 = 579$ K.
- $W = nC_{V,m}(T_2 - T_1) = \tfrac52 \times 8{,}314 \times 279$.
= $T_2 \approx 579$ K (306 °C) ; $W \approx 5{,}8$ kJ reçus. C'est pourquoi un compresseur chauffe.
::end

# III. Thermochimie
La thermochimie applique le premier principe aux réactions chimiques. Elle permet de calculer, **sans mesurer**, la chaleur dégagée ou absorbée par n'importe quelle réaction, à n'importe quelle température. En métallurgie, c'est ce qui fixe le bilan thermique d'un four, la température d'une flamme ou l'autonomie thermique d'un grillage.

## III.1 Chaleurs de réaction à volume et à pression constants
Pour une réaction qui va de l'état initial (réactifs) à l'état final (produits) à la même température :
$$Q_V = \Delta_r U \qquad Q_P = \Delta_r H$$
::demo Relation entre $\Delta_r H$ et $\Delta_r U$
$\Delta_r H = \Delta_r U + \Delta(PV)$.
Les volumes des solides et liquides sont négligeables devant ceux des gaz ; pour les gaz parfaits $PV = n_g RT$.
À $T$ constante : $\Delta(PV) = \Delta n_g\,RT$, où $\Delta n_g = \sum \nu_{\text{gaz produits}} - \sum \nu_{\text{gaz réactifs}}$.
$$\Delta_r H = \Delta_r U + \Delta n_g\,RT$$
::end
::ex La combustion du méthane en eau liquide, $\mathrm{CH_4(g) + 2\,O_2(g) \to CO_2(g) + 2\,H_2O(\ell)}$, a $\Delta_r H^\circ = -890{,}3$ kJ/mol à 298 K. Que mesurerait une bombe calorimétrique ? | Exercice d’application
- $\Delta n_g = 1 - (1 + 2) = -2$ (l'eau est liquide).
- $\Delta_r U = \Delta_r H - \Delta n_g RT = -890{,}3 - (-2)(8{,}314 \times 10^{-3})(298)$.
- $\Delta_r U = -890{,}3 + 4{,}96$.
= $\Delta_r U \approx -885{,}3$ kJ/mol. L'écart est faible (0,6 %) mais il faut savoir le calculer.
::end

## III.2 État standard et enthalpie de formation
::def État standard | pour un gaz : gaz parfait pur sous $P^\circ = 1$ bar ; pour un liquide ou un solide : corps pur sous 1 bar ; pour un soluté : 1 mol/L. La température n'est **pas** fixée par la définition ; les tables sont données à 298,15 K.
::def Enthalpie standard de formation $\Delta_f H^\circ$ | variation d'enthalpie de la réaction qui forme **une mole** du composé à partir des **corps simples** dans leur état standard de référence (forme la plus stable à 298 K et 1 bar).
Par définition, $\Delta_f H^\circ = 0$ pour tout corps simple dans son état de référence : $\mathrm{O_2(g)}$, $\mathrm{H_2(g)}$, $\mathrm{N_2(g)}$, $\mathrm{C(graphite)}$, $\mathrm{Fe(s)}$, $\mathrm{Cu(s)}$, $\mathrm{Al(s)}$. Mais $\Delta_f H^\circ(\mathrm{C,\ diamant}) = +1{,}9$ kJ/mol et $\Delta_f H^\circ(\mathrm{O_3}) = +142{,}7$ kJ/mol.
::table
| Composé | $\Delta_f H^\circ_{298}$ (kJ/mol) | Composé | $\Delta_f H^\circ_{298}$ (kJ/mol) |
| CO₂(g) | −393,5 | Fe₂O₃(s) | −824,2 |
| CO(g) | −110,5 | Al₂O₃(s) | −1 675,7 |
| H₂O(ℓ) | −285,8 | ZnO(s) | −350,5 |
| H₂O(g) | −241,8 | ZnS(s) | −206,0 |
| CH₄(g) | −74,8 | SO₂(g) | −296,8 |
| NH₃(g) | −46,1 | CaCO₃(s) | −1 206,9 |
| NaCl(s) | −411,2 | CaO(s) | −635,1 |
::end
::note Certains polycopiés donnent ces valeurs en kcal/mol, parfois avec des coquilles (H₂O liquide et gazeuse inversées, par exemple). Contrôle toujours : $\Delta_f H^\circ(\mathrm{H_2O,\ \ell})$ est plus négatif que celle de la vapeur, de la valeur de $\Delta_{vap}H$ (44 kJ/mol à 25 °C).

## III.3 Loi de Hess
Puisque $H$ est une fonction d'état, la variation d'enthalpie d'une réaction ne dépend pas des étapes intermédiaires. On peut donc passer par les corps simples : décomposer les réactifs en éléments, puis former les produits.
$$\Delta_r H^\circ = \sum_{\text{produits}} \nu_i\,\Delta_f H^\circ_i - \sum_{\text{réactifs}} \nu_i\,\Delta_f H^\circ_i$$
Corollaires : inverser une réaction change le signe de $\Delta_r H$ ; multiplier ses coefficients par $k$ multiplie $\Delta_r H$ par $k$ ; on peut additionner des équations comme des équations algébriques (méthode des combinaisons linéaires).
::ex Réaction aluminothermique (soudure des rails) : $\mathrm{2\,Al(s) + Fe_2O_3(s) \to Al_2O_3(s) + 2\,Fe(s)}$. Calculer $\Delta_r H^\circ_{298}$. | Exercice d’application
- Corps simples : $\Delta_f H^\circ(\mathrm{Al}) = \Delta_f H^\circ(\mathrm{Fe}) = 0$.
- $\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{Al_2O_3}) - \Delta_f H^\circ(\mathrm{Fe_2O_3}) = -1\,675{,}7 - (-824{,}2)$.
= $\Delta_r H^\circ = -851{,}5$ kJ par mole de Fe₂O₃ : assez pour fondre le fer produit (température d'environ 2 500 °C).
::end
::ex Grillage de la blende : $\mathrm{ZnS(s) + \tfrac32\,O_2(g) \to ZnO(s) + SO_2(g)}$. Le grillage est-il autogène (il se chauffe tout seul) ? | Exercice d’application
- $\Delta_r H^\circ = (-350{,}5) + (-296{,}8) - (-206{,}0) - 0$.
- $\Delta_r H^\circ = -441{,}3$ kJ par mole de ZnS (97,4 g).
- Soit environ 4,5 MJ par kg de ZnS : bien plus qu'il n'en faut pour porter la charge et l'air vers 900 °C.
= Très exothermique : une fois amorcé, le grillage du concentré de zinc entretient sa propre température.
::end
::ex Méthode des combinaisons : on connaît (1) $\mathrm{C + O_2 \to CO_2}$, $-393{,}5$ kJ ; (2) $\mathrm{CO + \tfrac12 O_2 \to CO_2}$, $-283{,}0$ kJ. Trouver $\Delta_r H^\circ$ de $\mathrm{C + \tfrac12 O_2 \to CO}$, qu'on ne peut pas mesurer directement (il se forme toujours un peu de CO₂). | Fasla, ch. III
- La réaction cherchée = (1) − (2) : $\mathrm{C + O_2 - CO - \tfrac12 O_2 \to CO_2 - CO_2}$, soit $\mathrm{C + \tfrac12 O_2 \to CO}$.
- $\Delta_r H^\circ = -393{,}5 - (-283{,}0)$.
= $\Delta_r H^\circ = -110{,}5$ kJ/mol, la valeur de $\Delta_f H^\circ(\mathrm{CO})$.
::end

## III.4 Énergies de liaison
L'énergie de liaison $D(\mathrm{A{-}B})$ est l'enthalpie de la rupture de la liaison en phase gazeuse : $\mathrm{AB(g) \to A(g) + B(g)}$, toujours positive. Pour une réaction **entre gaz**, on estime :
$$\Delta_r H \approx \sum D(\text{liaisons rompues}) - \sum D(\text{liaisons formées})$$
::table
| Liaison | C–H | O=O | C=O (CO₂) | O–H | H–H | N≡N | N–H |
| $D$ (kJ/mol) | 413 | 498 | 799 | 463 | 436 | 945 | 391 |
::end
::ex Estimer la chaleur de combustion du méthane en eau vapeur à partir des énergies de liaison, et comparer à la valeur exacte $-802{,}3$ kJ/mol. | Exercice d’application
- Rompues : 4 C–H + 2 O=O $= 4(413) + 2(498) = 2\,648$ kJ.
- Formées : 2 C=O + 4 O–H $= 2(799) + 4(463) = 3\,450$ kJ.
- $\Delta_r H \approx 2\,648 - 3\,450$.
= $\Delta_r H \approx -802$ kJ/mol. L'accord est ici excellent ; en général l'erreur est de quelques %, car les énergies tabulées sont des moyennes.
::end

## III.5 Influence de la température : loi de Kirchhoff
Les tables donnent $\Delta_r H^\circ$ à 298 K, mais un four travaille à 1 000 K. Comme $H$ est une fonction d'état, on construit un chemin : refroidir les réactifs de $T$ à 298 K, réagir à 298 K, réchauffer les produits jusqu'à $T$.
::demo Loi de Kirchhoff
$\left(\dfrac{\partial \Delta_r H^\circ}{\partial T}\right)_P = \Delta_r C_P^\circ$, avec $\Delta_r C_P^\circ = \sum_{\text{produits}} \nu_i C^\circ_{P,i} - \sum_{\text{réactifs}} \nu_i C^\circ_{P,i}$.
On intègre : $\Delta_r H^\circ(T) = \Delta_r H^\circ(298) + \int_{298}^{T} \Delta_r C_P^\circ\,dT$.
Si $\Delta_r C_P^\circ$ est constant : $\Delta_r H^\circ(T) = \Delta_r H^\circ(298) + \Delta_r C_P^\circ\,(T - 298)$.
Si $C_P = a + bT + cT^2$ pour chaque corps : $\Delta_r H^\circ(T) = \Delta_r H^\circ(298) + \Delta a\,(T - 298) + \tfrac{\Delta b}{2}(T^2 - 298^2) + \tfrac{\Delta c}{3}(T^3 - 298^3)$.
::end
::note Si un corps change d'état entre 298 K et $T$ (l'eau qui se vaporise, un métal qui fond), le chemin doit inclure ce changement : on ajoute (ou retranche) l'enthalpie de changement d'état, et on change de $C_P$ de part et d'autre.
::ex Synthèse de l'ammoniac $\mathrm{N_2 + 3\,H_2 \to 2\,NH_3}$ : $\Delta_r H^\circ_{298} = -92{,}2$ kJ. $C_P$ (J/(mol·K)) : N₂ 29,1 ; H₂ 28,8 ; NH₃ 35,1, supposés constants. $\Delta_r H^\circ$ à 700 K ? | D'après Nabih et al., ch. I C
- $\Delta_r C_P = 2(35{,}1) - 29{,}1 - 3(28{,}8) = -45{,}3$ J/K.
- $\Delta_r H^\circ(700) = -92{,}2 + (-45{,}3 \times 10^{-3})(700 - 298)$.
= $\Delta_r H^\circ(700) \approx -110{,}4$ kJ. Attention aux unités : $\Delta_r C_P$ en J, $\Delta_r H$ en kJ.
::end

## III.6 Température de flamme adiabatique
Si la réaction se fait sans perte de chaleur et à pression constante, toute l'enthalpie libérée sert à chauffer les produits (y compris l'azote de l'air et l'excès d'O₂). Chemin : réaction à 298 K, puis échauffement des produits jusqu'à $T_f$ :
$$-\Delta_r H^\circ_{298} = \int_{298}^{T_f} \sum_{\text{produits}} n_i C_{P,i}\,dT$$
::ex Méthane brûlé dans l'air stœchiométrique (3,76 mol N₂ par mol O₂) : $\mathrm{CH_4 + 2\,O_2 + 7{,}52\,N_2 \to CO_2 + 2\,H_2O(g) + 7{,}52\,N_2}$. $\Delta_r H^\circ_{298} = -802{,}3$ kJ. $C_P$ constants : CO₂ 37,1 ; H₂O(g) 33,6 ; N₂ 29,1 J/(mol·K). Estimer $T_f$. | Exercice d’application
- Capacité des produits : $37{,}1 + 2(33{,}6) + 7{,}52(29{,}1) = 323{,}1$ J/K.
- $802\,300 = 323{,}1\,(T_f - 298)$, donc $T_f - 298 = 2\,483$ K.
- $T_f \approx 2\,780$ K.
= Le calcul donne environ 2 780 K, mais la vraie valeur est près de 2 230 K : les $C_P$ augmentent fortement avec $T$, et à haute température une partie de CO₂ et H₂O se dissocie. Avec des $C_P(T)$ polynomiaux, on résout l'intégrale par essais successifs.
::end

## III.7 Énergie réticulaire et cycle de Born-Haber
L'énergie réticulaire est l'enthalpie de formation du cristal ionique à partir des ions gazeux : $\mathrm{Na^+(g) + Cl^-(g) \to NaCl(s)}$. On ne la mesure pas directement : on la déduit d'un cycle de Hess.
::ex Données (kJ/mol) : $\Delta_f H^\circ(\mathrm{NaCl}) = -411{,}2$ ; sublimation de Na $+107{,}3$ ; ionisation de Na $+495{,}8$ ; $\tfrac12 D(\mathrm{Cl_2}) = +121{,}7$ ; fixation d'un électron sur Cl $-348{,}6$. Calculer l'enthalpie réticulaire. | Fasla, ch. III.11
- Chemin 1 : $\mathrm{Na(s) + \tfrac12 Cl_2(g) \to NaCl(s)}$, $-411{,}2$.
- Chemin 2 : Na(s) → Na(g) → Na⁺(g) ; ½Cl₂ → Cl(g) → Cl⁻(g) ; puis ions → cristal.
- Hess : $-411{,}2 = 107{,}3 + 495{,}8 + 121{,}7 - 348{,}6 + \Delta_{rét}H$.
= $\Delta_{rét}H \approx -787$ kJ/mol : la formation du réseau est ce qui rend NaCl stable.
::end
::q Pour calculer ΔrH° d'une réaction à 1 200 K à partir des tables à 298 K, on utilise… | la loi de Hess seule | *la loi de Kirchhoff | la loi de Laplace | Kirchhoff corrige ΔrH° avec ΔrCP entre 298 K et T.

# IV. Deuxième principe : entropie
Le premier principe ne dit pas dans quel sens une transformation se fait. Une barre chaude posée sur une barre froide pourrait, sans le violer, devenir plus chaude encore ; un gaz pourrait se recomprimer seul dans un coin du récipient. Cela n'arrive jamais. Le deuxième principe introduit une fonction d'état, l'**entropie**, qui fixe le sens des évolutions naturelles.

## IV.1 Énoncés historiques
- **Clausius** : la chaleur ne passe pas spontanément d'un corps froid à un corps chaud. Un réfrigérateur a besoin de travail.
- **Kelvin-Planck** : aucune machine cyclique ne peut prendre de la chaleur à une seule source et la convertir entièrement en travail. Un moteur doit toujours rejeter de la chaleur à une source froide.
- **Carnot** : le rendement d'un moteur fonctionnant entre deux sources ne peut dépasser celui du cycle réversible de Carnot, $\eta_C = 1 - T_f/T_c$ (chapitre VI).
Ces trois énoncés sont équivalents : violer l'un permettrait de violer les autres.

## IV.2 L'entropie et l'inégalité de Clausius
::def Entropie $S$ | fonction d'état extensive, en J/K, définie par sa variation le long d'un chemin **réversible** : $dS = \delta Q_{rév}/T$.
Pour une transformation quelconque d'un système fermé en contact avec une source à la température $T_{ext}$ :
$$dS = \frac{\delta Q}{T_{ext}} + \delta S_{créée} \qquad \delta S_{créée} \geq 0$$
Le premier terme est l'**entropie échangée** ; le second, l'**entropie créée** par les irréversibilités (frottements, mélanges, gradients de température, réactions rapides). $S_{créée} = 0$ si la transformation est réversible, $> 0$ sinon. Elle n'est jamais négative.
::retiens Système isolé : $\delta Q = 0$, donc $\Delta S = S_{créée} \geq 0$. L'entropie d'un système isolé ne peut qu'augmenter ; elle est maximale à l'équilibre.
::note Pour calculer $\Delta S$ d'une transformation **irréversible**, on n'utilise jamais $Q$ réel / $T$. On imagine un chemin réversible entre les mêmes états (S est une fonction d'état) et on calcule $\int \delta Q_{rév}/T$ sur ce chemin.

## IV.3 Entropie d'un gaz parfait
::demo $\Delta S$ en variables $(T, V)$ et $(T, P)$
Sur un chemin réversible : $dU = \delta Q_{rév} - P\,dV$, donc $dS = \dfrac{dU + P\,dV}{T} = nC_{V,m}\dfrac{dT}{T} + nR\dfrac{dV}{V}$.
On intègre : $\Delta S = nC_{V,m}\ln\dfrac{T_2}{T_1} + nR\ln\dfrac{V_2}{V_1}$.
De même avec $dH = \delta Q_{rév} + V\,dP$ : $dS = nC_{P,m}\dfrac{dT}{T} - nR\dfrac{dP}{P}$, d'où $\Delta S = nC_{P,m}\ln\dfrac{T_2}{T_1} - nR\ln\dfrac{P_2}{P_1}$.
::end
Cas particuliers : isotherme $\Delta S = nR\ln(V_2/V_1)$ ; isobare $\Delta S = nC_{P,m}\ln(T_2/T_1)$ ; isochore $\Delta S = nC_{V,m}\ln(T_2/T_1)$ ; adiabatique réversible $\Delta S = 0$ (isentropique).
::ex Détente de Joule : 1 mol de gaz parfait occupe la moitié d'un récipient isolé ; on retire la paroi, le gaz remplit tout le volume. $\Delta S$ du gaz et entropie créée ? | D'après Nabih et al., ch. II A
- Récipient isolé et rigide : $Q = 0$, $W = 0$, donc $\Delta U = 0$ et $T$ ne change pas (gaz parfait).
- Chemin réversible imaginaire entre les mêmes états : isotherme de $V$ à $2V$. $\Delta S = R\ln 2$.
- Entropie échangée : $Q/T = 0$. Donc $S_{créée} = \Delta S$.
= $\Delta S = S_{créée} = 8{,}314 \times \ln 2 \approx 5{,}76$ J/K > 0 : la détente est irréversible, bien qu'aucune chaleur n'ait été échangée.
::end

## IV.4 Changements d'état et entropie des liquides et solides
Au changement d'état sous pression constante, à la température d'équilibre $T_{tr}$, la transformation est réversible : $\Delta_{tr}S = \Delta_{tr}H / T_{tr}$. Pour un corps condensé chauffé sans changement d'état : $\Delta S = nC_{P,m}\ln(T_2/T_1)$.
::ex 1 mol de glace à −10 °C est transformée en vapeur à 110 °C sous 1 atm. $C_{P,m}$ : glace 37,6 ; eau 75,3 ; vapeur 33,6 J/(mol·K). $\Delta_{fus}H = 6{,}01$ kJ/mol ; $\Delta_{vap}H = 40{,}66$ kJ/mol. $\Delta S$ ? | D'après Nabih et al., ch. II A
- Glace 263,15 → 273,15 K : $37{,}6\ln(273{,}15/263{,}15) = 1{,}40$ J/K.
- Fusion : $6\,010/273{,}15 = 22{,}00$ J/K.
- Eau 273,15 → 373,15 K : $75{,}3\ln(373{,}15/273{,}15) = 23{,}49$ J/K.
- Vaporisation : $40\,660/373{,}15 = 108{,}96$ J/K.
- Vapeur 373,15 → 383,15 K : $33{,}6\ln(383{,}15/373{,}15) = 0{,}89$ J/K.
= $\Delta S \approx 156{,}7$ J/K. La vaporisation domine : passer au gaz est le plus grand gain de désordre.
::end
::ex On mélange dans un récipient isolé 200 g d'eau à 20 °C et 100 g d'eau à 80 °C ($c = 4{,}185$ J/(g·K)). Entropie créée ? | Exercice d’application
- Température finale : $T_e = (200 \times 293{,}15 + 100 \times 353{,}15)/300 = 313{,}15$ K (40 °C).
- Eau froide : $200 \times 4{,}185 \ln(313{,}15/293{,}15) = 55{,}24$ J/K.
- Eau chaude : $100 \times 4{,}185 \ln(313{,}15/353{,}15) = -50{,}31$ J/K.
= $S_{créée} = \Delta S_{total} \approx +4{,}9$ J/K. Le mélange de deux eaux à températures différentes est irréversible.
::end

## IV.5 Troisième principe et entropie absolue
**Troisième principe (Nernst-Planck)** : l'entropie d'un cristal parfait pur tend vers zéro quand $T \to 0$ K. On peut donc donner une entropie **absolue** à chaque corps, en intégrant $C_P/T$ depuis 0 K et en ajoutant les $\Delta_{tr}H/T_{tr}$. Les tables donnent $S^\circ_{298}$ (J/(mol·K)) ; contrairement à $\Delta_f H^\circ$, elle n'est pas nulle pour les corps simples.
::table
| Corps | N₂(g) | H₂(g) | O₂(g) | NH₃(g) | CO₂(g) | CaCO₃(s) | CaO(s) | C(graphite) | Fe(s) |
| $S^\circ_{298}$ | 191,6 | 130,7 | 205,1 | 192,5 | 213,7 | 92,9 | 39,8 | 5,7 | 27,3 |
::end
$$\Delta_r S^\circ = \sum_{\text{produits}} \nu_i S^\circ_i - \sum_{\text{réactifs}} \nu_i S^\circ_i \qquad \Delta_r S^\circ(T) = \Delta_r S^\circ(298) + \int_{298}^{T}\frac{\Delta_r C_P^\circ}{T}\,dT$$
Règle utile : une réaction qui **augmente** le nombre de moles de gaz a presque toujours $\Delta_r S^\circ > 0$ (décomposition du calcaire, Boudouard $\mathrm{C + CO_2 \to 2\,CO}$) ; une réaction qui le diminue a $\Delta_r S^\circ < 0$ (synthèse de NH₃).
::q Pour N₂ + 3 H₂ → 2 NH₃, ΔrS° vaut environ… | +199 J/K | *−199 J/K | 0 | 2(192,5) − 191,6 − 3(130,7) = −198,7 J/K : 4 moles de gaz donnent 2 moles.

# V. Équilibres chimiques
L'entropie de l'univers décide du sens d'évolution, mais elle oblige à calculer aussi ce qui se passe dans l'extérieur. Pour un système à $T$ et $P$ constantes, on construit une fonction qui ne regarde que le système : l'**enthalpie libre** de Gibbs $G$. C'est l'outil central de la métallurgie extractive : diagrammes d'Ellingham, réduction des oxydes, grillage, lixiviation.

## V.1 Enthalpie libre et critère d'évolution
$$G = H - TS \qquad F = U - TS \text{ (énergie libre de Helmholtz)}$$
::demo À $T$ et $P$ constantes, une évolution spontanée fait diminuer $G$
Le système échange $\delta Q = dH$ avec l'extérieur à $T$. Deuxième principe : $dS \geq \delta Q / T = dH/T$.
Donc $dH - T\,dS \leq 0$. À $T$ constante, $dG = dH - T\,dS - S\,dT = dH - T\,dS$.
$$dG_{T,P} \leq 0$$
L'égalité correspond à l'équilibre : $G$ y est minimale.
::end
De même, à $T$ et $V$ constants, $dF \leq 0$. Pour une réaction : $\Delta_r G < 0$ spontanée dans le sens direct ; $\Delta_r G > 0$ spontanée dans le sens inverse ; $\Delta_r G = 0$ équilibre.
::table
| $\Delta_r H^\circ$ | $\Delta_r S^\circ$ | $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ |
| < 0 | > 0 | toujours < 0 : favorable à toute température |
| > 0 | < 0 | toujours > 0 : jamais favorable |
| < 0 | < 0 | favorable à basse température (synthèse de NH₃) |
| > 0 | > 0 | favorable à haute température (décomposition de CaCO₃, réduction par le carbone) |
::end

## V.2 Fonctions caractéristiques et relations de Maxwell
Pour un système fermé, sans autre travail que celui des forces de pression, sur un chemin réversible ($\delta Q = T\,dS$, $\delta W = -P\,dV$) :
$$dU = T\,dS - P\,dV \quad dH = T\,dS + V\,dP \quad dF = -S\,dT - P\,dV \quad dG = -S\,dT + V\,dP$$
Ce sont des différentielles exactes ; le critère de Schwarz donne les **relations de Maxwell**, qui transforment des grandeurs non mesurables (l'entropie) en grandeurs mesurables ($P$, $V$, $T$) :
$$\left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial P}{\partial S}\right)_V \quad \left(\frac{\partial T}{\partial P}\right)_S = \left(\frac{\partial V}{\partial S}\right)_P \quad \left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial P}{\partial T}\right)_V \quad \left(\frac{\partial S}{\partial P}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_P$$
De $dG = -S\,dT + V\,dP$ on tire aussi $(\partial G/\partial T)_P = -S$, $(\partial G/\partial P)_T = V$ et la relation de **Gibbs-Helmholtz** :
$$\left(\frac{\partial (G/T)}{\partial T}\right)_P = -\frac{H}{T^2}$$

## V.3 Enthalpie libre d'un gaz et potentiel chimique
::demo $G$ d'un gaz parfait en fonction de la pression
À $T$ constante : $dG = V\,dP = nRT\,dP/P$.
On intègre de $P^\circ$ à $P$ : $G(T,P) = G^\circ(T) + nRT\ln(P/P^\circ)$.
Pour une mole d'un constituant $i$ d'un mélange : $\mu_i = \mu_i^\circ(T) + RT\ln a_i$.
::end
::def Potentiel chimique $\mu_i$ | enthalpie libre molaire partielle, $\mu_i = (\partial G/\partial n_i)_{T,P,n_{j \neq i}}$. Activité $a_i$ : $P_i/P^\circ$ pour un gaz parfait, $C_i/C^\circ$ pour un soluté dilué, 1 pour un solide ou un liquide pur.
Pour la réaction $\sum \nu_i A_i = 0$ ($\nu_i > 0$ pour les produits, $< 0$ pour les réactifs) :
$$\Delta_r G = \sum \nu_i \mu_i = \Delta_r G^\circ + RT\ln Q \qquad Q = \prod a_i^{\nu_i}$$

## V.4 Constante d'équilibre et loi d'action de masse
À l'équilibre, $\Delta_r G = 0$ et $Q$ prend une valeur fixe, la **constante d'équilibre** :
$$K^\circ(T) = \prod a_{i,\text{éq}}^{\nu_i} = \exp\left(-\frac{\Delta_r G^\circ}{RT}\right) \qquad \Delta_r G^\circ = -RT\ln K^\circ$$
Pour un équilibre en phase gazeuse, avec $\Delta n = \sum \nu_{\text{gaz}}$ :
$$K_P = \prod P_i^{\nu_i} \qquad K_C = \prod C_i^{\nu_i} \qquad K_P = K_C\,(RT)^{\Delta n} \qquad K_P = K_x\,P^{\Delta n}$$
::note $K^\circ$ est sans dimension. $K_P$ a pour unité (pression)$^{\Delta n}$ : précise toujours si les pressions sont en bar ou en atm. Les solides et liquides purs (C, Fe, CaO, CaCO₃) n'apparaissent pas dans $K$.
Le sens d'évolution se lit en comparant $Q$ et $K$ : $Q < K$, la réaction avance dans le sens direct ; $Q > K$, elle recule ; $Q = K$, équilibre.
::ex Synthèse de l'ammoniac. Avec $\Delta_r H^\circ = -92{,}2$ kJ et $\Delta_r S^\circ = -198{,}7$ J/K supposés constants, calculer $K^\circ$ à 298 K et à 700 K. | D'après Nabih et al., ch. III A
- 298 K : $\Delta_r G^\circ = -92{,}2 - 298{,}15 \times (-0{,}1987) = -33{,}0$ kJ ; $K^\circ = \exp(33\,000/(8{,}314 \times 298{,}15)) \approx 5{,}9 \times 10^5$.
- 700 K : $\Delta_r G^\circ = -92{,}2 + 700 \times 0{,}1987 = +46{,}9$ kJ ; $K^\circ = \exp(-46\,900/(8{,}314 \times 700)) \approx 3{,}2 \times 10^{-4}$.
= $K$ chute de 9 ordres de grandeur. Pourtant l'industrie travaille vers 700 K : à 298 K la réaction est thermodynamiquement favorable mais beaucoup trop **lente** (chapitre VII). On compense la petite valeur de K par une forte pression (200 bar) et on recycle les gaz.
::end

## V.5 Influence de la température : loi de van 't Hoff
::demo De Gibbs-Helmholtz à van 't Hoff
$\ln K^\circ = -\Delta_r G^\circ / RT$. On dérive en appliquant Gibbs-Helmholtz à $\Delta_r G^\circ$ :
$$\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$$
Si $\Delta_r H^\circ$ est constant entre $T_1$ et $T_2$ : $\ln\dfrac{K_2}{K_1} = -\dfrac{\Delta_r H^\circ}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$.
::end
Réaction endothermique ($\Delta_r H^\circ > 0$) : $K$ augmente avec $T$. Exothermique : $K$ diminue. Le tracé de $\ln K$ en fonction de $1/T$ est une droite de pente $-\Delta_r H^\circ/R$ : c'est ainsi qu'on mesure $\Delta_r H^\circ$ à partir d'équilibres.
::ex Décomposition du calcaire $\mathrm{CaCO_3(s) \rightleftharpoons CaO(s) + CO_2(g)}$ : $\Delta_r H^\circ = 178{,}3$ kJ, $\Delta_r S^\circ = 160{,}6$ J/K. À quelle température la pression de CO₂ à l'équilibre atteint-elle 1 bar ? | Exercice d’application
- Solides purs : $K^\circ = P_{CO_2}/P^\circ$. $P_{CO_2} = 1$ bar équivaut à $K^\circ = 1$, donc $\Delta_r G^\circ = 0$.
- $\Delta_r H^\circ - T\Delta_r S^\circ = 0$ donne $T = 178\,300/160{,}6$.
= $T \approx 1\,110$ K, soit environ 837 °C. C'est la température minimale des fours à chaux, et le calcaire ajouté comme fondant au haut-fourneau se décompose dans la cuve vers cette température.
::end

## V.6 Déplacement de l'équilibre : principe de Le Chatelier
Une perturbation d'un équilibre provoque une évolution qui tend à s'y opposer. Les résultats se démontrent avec $Q$ et $K$ :
- **Température** : une hausse déplace l'équilibre dans le sens **endothermique** (van 't Hoff).
- **Pression totale** (à $T$ constante) : $K_x = K_P\,P^{-\Delta n}$ ; une hausse de $P$ favorise le sens qui **diminue** le nombre de moles de gaz.
- **Ajout d'un réactif** : $Q$ diminue, la réaction avance dans le sens direct.
- **Gaz inerte** : à $V$ constant, les pressions partielles ne changent pas, aucun effet. À $P$ constante, il dilue le mélange : effet identique à une baisse de pression.
::q Pour la réaction de Boudouard C(s) + CO₂(g) ⇌ 2 CO(g), endothermique, quel choix favorise CO ? | haute pression, basse température | *basse pression, haute température | haute pression, haute température | Δn = +1 : basse pression ; endothermique : haute température. C'est pourquoi le CO domine au-dessus de 1 000 °C dans le haut-fourneau.

## V.7 Avancement, coefficient de dissociation, rendement
L'**avancement** $\xi$ (mol) donne toutes les quantités : $n_i = n_{i,0} + \nu_i\,\xi$. Pour une dissociation $\mathrm{A \rightleftharpoons B + C}$ partant de $n_0$ mol de A, le **coefficient de dissociation** est $\alpha = \xi/n_0$ ; à l'équilibre on a $n_0(1-\alpha)$ A, $n_0\alpha$ B et C, et $n_0(1+\alpha)$ moles au total.
::ex $\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}$, $K_P = 1{,}78$ (pressions en bar) à 523 K. Coefficient de dissociation sous 1 bar, puis sous 10 bar ? | D'après Fasla, ch. V.11
- Fractions molaires : $x_{PCl_5} = \dfrac{1-\alpha}{1+\alpha}$, $x_{PCl_3} = x_{Cl_2} = \dfrac{\alpha}{1+\alpha}$.
- $K_P = \dfrac{x_{PCl_3}x_{Cl_2}}{x_{PCl_5}}P = \dfrac{\alpha^2}{1-\alpha^2}P$, d'où $\alpha = \sqrt{\dfrac{K_P}{K_P + P}}$.
- Sous 1 bar : $\alpha = \sqrt{1{,}78/2{,}78} = 0{,}80$. Sous 10 bar : $\alpha = \sqrt{1{,}78/11{,}78} = 0{,}39$.
= $\alpha = 80$ % sous 1 bar, 39 % sous 10 bar : la pression fait reculer une dissociation qui crée des moles de gaz (Le Chatelier).
::end

## V.8 Variance : règle des phases de Gibbs
La **variance** $v$ est le nombre de paramètres intensifs qu'on peut fixer librement sans détruire l'équilibre :
$$v = c + 2 - \varphi \qquad c = N - r - s$$
$N$ : nombre d'espèces ; $r$ : nombre de réactions indépendantes ; $s$ : relations particulières imposées (stœchiométrie de départ, électroneutralité) ; $\varphi$ : nombre de phases ; le « 2 » compte $T$ et $P$ (on écrit « 1 » si $P$ est fixée, comme dans les diagrammes de phases des alliages).
::ex Variance de l'équilibre $\mathrm{CaCO_3(s) \rightleftharpoons CaO(s) + CO_2(g)}$. | Fasla, ch. V.12
- $N = 3$, $r = 1$, $s = 0$ : $c = 2$.
- Trois phases : deux solides distincts et un gaz, $\varphi = 3$.
- $v = 2 + 2 - 3 = 1$.
= Équilibre monovariant : si l'on fixe $T$, la pression de CO₂ est imposée (c'est la courbe de l'exercice précédent).
::end

## V.9 Application métallurgique : diagramme d'Ellingham
Pour comparer la stabilité des oxydes, on écrit toutes les oxydations pour **une mole d'O₂** : $\mathrm{\tfrac{2x}{y}M + O_2 \to \tfrac{2}{y}M_xO_y}$, et on trace $\Delta_r G^\circ(T) \approx \Delta_r H^\circ - T\Delta_r S^\circ$. Ce sont presque des droites de pente $-\Delta_r S^\circ$.
- Pente positive pour la plupart des métaux : on consomme une mole de gaz, $\Delta_r S^\circ \approx -180$ J/K.
- $\mathrm{2\,C + O_2 \to 2\,CO}$ : on crée une mole de gaz, la droite **descend**. Au-dessus d'une certaine température, elle passe sous celle de FeO, puis de beaucoup d'autres oxydes : le carbone devient capable de les réduire.
- Un métal dont la droite est **en dessous** réduit l'oxyde d'un métal dont la droite est au-dessus (Al réduit Fe₂O₃ : aluminothermie).
::retiens Plus la droite d'un oxyde est basse, plus l'oxyde est stable et difficile à réduire. Le point où deux droites se croisent donne la température à partir de laquelle la réduction devient possible ($\Delta_r G^\circ < 0$).

# VI. Machines thermiques
Ce chapitre fait le lien avec le cours de Thermodynamique appliquée, qui étudie les cycles réels (Otto, Diesel, Brayton, Rankine) en détail. Ici on établit les rendements à partir des deux principes.

## VI.1 Moteur ditherme et rendement
Un moteur cyclique reçoit $Q_c > 0$ de la source chaude, cède $Q_f < 0$ à la source froide et fournit le travail $-W > 0$. Sur un cycle, $\Delta U = 0$ : $W + Q_c + Q_f = 0$.
$$\eta = \frac{-W}{Q_c} = 1 + \frac{Q_f}{Q_c}$$
::demo Rendement maximal (Carnot)
Sur un cycle, $\Delta S = 0$ et l'inégalité de Clausius donne $\dfrac{Q_c}{T_c} + \dfrac{Q_f}{T_f} \leq 0$.
Donc $\dfrac{Q_f}{Q_c} \leq -\dfrac{T_f}{T_c}$ et $\eta \leq 1 - \dfrac{T_f}{T_c}$.
L'égalité correspond au cycle réversible de Carnot : deux isothermes et deux adiabatiques réversibles.
::end

## VI.2 Cycle d'Otto (Beau de Rochas)
Moteur à essence idéal : compression adiabatique 1→2, combustion isochore 2→3, détente adiabatique 3→4, échappement isochore 4→1. Taux de compression $r = V_1/V_2$.
::demo Rendement du cycle d'Otto
$Q_c = nC_V(T_3 - T_2)$ ; $Q_f = nC_V(T_1 - T_4)$.
Laplace sur les deux adiabatiques : $T_2 = T_1 r^{\gamma-1}$ et $T_3 = T_4 r^{\gamma-1}$, donc $T_3 - T_2 = (T_4 - T_1)r^{\gamma-1}$.
$$\eta = 1 - \frac{T_4 - T_1}{T_3 - T_2} = 1 - \frac{1}{r^{\gamma - 1}}$$
::end

## VI.3 Cycle Diesel
Combustion **isobare** 2→3 au lieu d'isochore. Avec le rapport de détente préalable $\rho = V_3/V_2$ :
$$\eta = 1 - \frac{1}{\gamma\,r^{\gamma-1}}\cdot\frac{\rho^\gamma - 1}{\rho - 1}$$
À taux de compression égal, Diesel rend moins qu'Otto ; mais il supporte $r$ = 15 à 22 sans auto-allumage parasite, d'où un meilleur rendement réel.
::ex Moteur Otto, $r = 8$, air $\gamma = 1{,}4$, sources à 2 000 K et 300 K. Comparer au rendement de Carnot. | Exercice d’application
- Otto : $\eta = 1 - 8^{-0{,}4} = 1 - 0{,}435 = 0{,}565$.
- Carnot : $\eta_C = 1 - 300/2\,000 = 0{,}85$.
= 56,5 % contre 85 % : les échanges de chaleur à volume constant, à température variable, sont irréversibles.
::end

# VII. Vitesse des réactions
La thermodynamique dit si une réaction **peut** se faire ; la cinétique dit **en combien de temps**. Le diamant est instable par rapport au graphite ($\Delta_r G^\circ < 0$) et pourtant il ne change pas ; la synthèse de NH₃ est favorable à 25 °C mais infiniment lente sans catalyseur. En hydrométallurgie, la durée de lixiviation, la taille des cuves et le débit d'une usine sont des questions de cinétique.

## VII.1 Définition de la vitesse
Pour la réaction $\mathrm{a\,A + b\,B \to c\,C + d\,D}$ en système fermé, à volume constant :
$$v = -\frac{1}{a}\frac{d[A]}{dt} = -\frac{1}{b}\frac{d[B]}{dt} = \frac{1}{c}\frac{d[C]}{dt} = \frac{1}{d}\frac{d[D]}{dt} \qquad (\mathrm{mol\,L^{-1}\,s^{-1}})$$
La division par les coefficients rend la vitesse unique, quel que soit le constituant suivi. Plus généralement $v = \dfrac{1}{V}\dfrac{d\xi}{dt}$.
- **Vitesse moyenne** entre $t_1$ et $t_2$ : $-\dfrac{1}{a}\dfrac{[A]_2 - [A]_1}{t_2 - t_1}$ (pente d'une corde).
- **Vitesse instantanée** : pente de la tangente à la courbe $[A](t)$.
- **Vitesse initiale** $v_0$ : pente à $t = 0$ ; c'est la plus facile à relier aux concentrations de départ.
::q Pour 2 N₂O₅ → 4 NO₂ + O₂, si [NO₂] augmente de 0,04 mol/(L·s), la vitesse de réaction vaut… | 0,04 | *0,01 | 0,02 | v = (1/4) d[NO₂]/dt = 0,01 mol/(L·s).

## VII.2 Loi de vitesse, ordres, molécularité
Expérimentalement, beaucoup de réactions suivent une loi de la forme
$$v = k\,[A]^{p}[B]^{q}$$
$p$ et $q$ sont les **ordres partiels**, $p + q$ l'**ordre global**, $k$ la **constante de vitesse** (elle dépend de $T$, pas des concentrations). Son unité dépend de l'ordre : $\mathrm{mol\,L^{-1}\,s^{-1}}$ (ordre 0), $\mathrm{s^{-1}}$ (ordre 1), $\mathrm{L\,mol^{-1}\,s^{-1}}$ (ordre 2).
::note Les ordres se mesurent ; ils ne se lisent pas sur l'équation bilan. Ils ne coïncident avec les coefficients que pour un **acte élémentaire** (une réaction qui se fait en un seul choc). La **molécularité** est le nombre d'entités qui participent à un acte élémentaire : 1, 2, rarement 3.

## VII.3 Facteurs cinétiques
Concentration des réactifs (loi de vitesse) ; température (Arrhenius) ; surface de contact pour les réactions hétérogènes (minerai broyé, poudre) ; catalyseur (il ouvre un chemin d'énergie d'activation plus basse, sans changer $K$ ni $\Delta_r G^\circ$) ; agitation et transport de matière (lixiviation contrôlée par la diffusion) ; lumière pour les réactions photochimiques.

## VII.4 Influence de la température : loi d'Arrhenius
$$k = A\,\exp\left(-\frac{E_a}{RT}\right) \qquad \ln k = \ln A - \frac{E_a}{R}\cdot\frac{1}{T}$$
$E_a$ (J/mol) est l'**énergie d'activation**, la barrière à franchir ; $A$ le facteur de fréquence. Le tracé de $\ln k$ en fonction de $1/T$ est une droite de pente $-E_a/R$. Avec deux mesures :
$$E_a = \frac{R\ln(k_2/k_1)}{\dfrac{1}{T_1} - \dfrac{1}{T_2}}$$
::ex Une lixiviation suit une cinétique d'ordre 1 avec $k = 1{,}2 \times 10^{-3}\ \mathrm{s^{-1}}$ à 300 K et $4{,}5 \times 10^{-3}\ \mathrm{s^{-1}}$ à 320 K. Énergie d'activation ? Que vaut $k$ à 340 K ? | Exercice d’application
- $\ln(4{,}5/1{,}2) = 1{,}322$ ; $1/300 - 1/320 = 2{,}083 \times 10^{-4}\ \mathrm{K^{-1}}$.
- $E_a = 8{,}314 \times 1{,}322 / 2{,}083 \times 10^{-4} = 52\,700$ J/mol.
- À 340 K : $\ln(k_3/k_2) = \dfrac{E_a}{R}\left(\dfrac{1}{320} - \dfrac{1}{340}\right) = 6\,340 \times 1{,}838 \times 10^{-4} = 1{,}165$, donc $k_3 = 4{,}5 \times 10^{-3} \times 3{,}21$.
= $E_a \approx 53$ kJ/mol ; $k(340\ \mathrm{K}) \approx 1{,}4 \times 10^{-2}\ \mathrm{s^{-1}}$. Une valeur de $E_a$ au-delà d'environ 40 kJ/mol indique un contrôle par la réaction chimique de surface plutôt que par la diffusion.
::end

## VII.5 Méthodes expérimentales
- **Méthodes physiques**, sans perturber le milieu : mesure de pression (réactions en phase gazeuse avec variation de $n_g$), conductimétrie (apparition d'ions), spectrophotométrie (loi de Beer-Lambert, $A = \varepsilon\,\ell\,C$), dilatométrie, polarimétrie.
- **Méthodes chimiques** : on prélève à des instants connus, on bloque la réaction (**trempe** : refroidissement brutal, dilution, ajout d'un réactif qui consomme un réactif) puis on dose (titrage).

# VIII. Réactions d'ordre simple
On intègre la loi de vitesse pour obtenir la concentration en fonction du temps. Chaque ordre donne une relation linéaire caractéristique : c'est ainsi qu'on reconnaît l'ordre à partir de mesures.

## VIII.1 Ordre 0
$v = -\dfrac{d[A]}{dt} = k$, d'où $[A] = [A]_0 - kt$ et $t_{1/2} = \dfrac{[A]_0}{2k}$. La concentration décroît linéairement. Cas typique : réaction sur une surface saturée (catalyseur ou électrode).

## VIII.2 Ordre 1
::demo Intégration de l'ordre 1
$-\dfrac{d[A]}{dt} = k[A]$, donc $\dfrac{d[A]}{[A]} = -k\,dt$.
On intègre de 0 à $t$ : $\ln\dfrac{[A]}{[A]_0} = -kt$, soit $[A] = [A]_0\,e^{-kt}$.
À la demi-réaction, $[A] = [A]_0/2$ : $t_{1/2} = \dfrac{\ln 2}{k}$, indépendant de $[A]_0$.
::end
Test : $\ln[A]$ en fonction de $t$ est une droite de pente $-k$. Exemples : désintégration radioactive, décomposition de N₂O₅, beaucoup de lixiviations en excès de réactif.
::ex N₂O₅ se décompose selon un ordre 1 avec $k = 6{,}2 \times 10^{-4}\ \mathrm{s^{-1}}$ à 45 °C. Demi-vie ? Temps pour décomposer 90 % ? | D'après Fasla, ch. VIII
- $t_{1/2} = 0{,}693/6{,}2 \times 10^{-4} = 1\,118$ s.
- 90 % décomposé : $[A]/[A]_0 = 0{,}1$, donc $t = \ln 10 / k = 2{,}303/6{,}2 \times 10^{-4}$.
= $t_{1/2} \approx 1\,118$ s (18,6 min) ; $t_{90\,\%} \approx 3\,714$ s, soit 3,32 demi-vies.
::end

## VIII.3 Ordre 2
**Type 1** : $\mathrm{2\,A \to}$ produits, ou $\mathrm{A + B}$ avec $[A]_0 = [B]_0$ ; $v = k[A]^2$.
::demo Intégration de l'ordre 2 (type 1)
$-\dfrac{d[A]}{dt} = k[A]^2$, donc $-\dfrac{d[A]}{[A]^2} = k\,dt$.
On intègre : $\dfrac{1}{[A]} - \dfrac{1}{[A]_0} = kt$.
$t_{1/2} = \dfrac{1}{k[A]_0}$ : elle **double** quand on divise $[A]_0$ par deux.
::end
**Type 2** : $\mathrm{A + B}$ avec $[A]_0 \neq [B]_0$, $v = k[A][B]$. On pose $x$ = concentration ayant réagi :
$$\frac{1}{[B]_0 - [A]_0}\ln\frac{[A]_0([B]_0 - x)}{[B]_0([A]_0 - x)} = kt$$

## VIII.4 Ordre n (n ≠ 1)
$$\frac{1}{[A]^{n-1}} - \frac{1}{[A]_0^{n-1}} = (n-1)kt \qquad t_{1/2} = \frac{2^{n-1} - 1}{(n-1)\,k\,[A]_0^{n-1}}$$
La demi-vie varie comme $[A]_0^{1-n}$ : c'est la base de la méthode des temps de demi-réaction.

## VIII.5 Dégénérescence de l'ordre (pseudo-ordre)
Si B est en très large excès ($[B]_0 \geq 10\,[A]_0$), sa concentration reste quasi constante : $v = k[A]^p[B]^q \approx k_{app}[A]^p$ avec $k_{app} = k[B]_0^q$. On mesure ainsi l'ordre partiel par rapport à A seul. Même effet dans un milieu tampon (pour H⁺), avec un catalyseur qui est régénéré, ou avec un solvant réactif (l'eau dans une hydrolyse).

## VIII.6 Déterminer l'ordre à partir de mesures
- **Méthode intégrale** : on essaie chaque ordre ; celui qui donne une droite ($[A]$, $\ln[A]$ ou $1/[A]$ en fonction de $t$) est le bon.
- **Méthode différentielle** (van 't Hoff) : $\ln v = \ln k + p\ln[A]$ ; la pente de $\ln v$ en fonction de $\ln[A]$ donne l'ordre.
- **Vitesses initiales** : on double $[A]_0$ à $[B]_0$ fixé ; si $v_0$ double, ordre 1 en A ; s'il quadruple, ordre 2.
- **Temps de demi-réaction** : $\ln t_{1/2} = $ constante $+ (1 - n)\ln[A]_0$.
::table
| Ordre | Loi intégrée | Droite | $t_{1/2}$ |
| 0 | $[A] = [A]_0 - kt$ | $[A]$ en fonction de $t$ | $[A]_0/2k$ |
| 1 | $\ln[A] = \ln[A]_0 - kt$ | $\ln[A]$ en fonction de $t$ | $\ln 2/k$ |
| 2 | $1/[A] = 1/[A]_0 + kt$ | $1/[A]$ en fonction de $t$ | $1/(k[A]_0)$ |
::end
::ex On suit $\mathrm{A \to}$ produits : $t$ (s) = 0 ; 20 ; 40 ; 60 ; 100 et $[A]$ (mol/L) = 0,200 ; 0,167 ; 0,143 ; 0,125 ; 0,100. Ordre et constante de vitesse ? | Exercice d’application
- Ordre 1 ? $\ln[A]$ = −1,609 ; −1,790 ; −1,945 ; −2,079 ; −2,303. Pentes successives : −0,0090 ; −0,0078 ; −0,0067 ; −0,0056 : pas constantes, ce n'est pas l'ordre 1.
- Ordre 2 ? $1/[A]$ = 5,00 ; 5,99 ; 6,99 ; 8,00 ; 10,00. Pentes : 0,050 à chaque intervalle : droite parfaite.
- Vérification par la demi-vie : $[A]$ passe de 0,200 à 0,100 en 100 s, et $1/(k[A]_0) = 1/(0{,}05 \times 0{,}2) = 100$ s.
= Ordre 2, $k = 0{,}050\ \mathrm{L\,mol^{-1}\,s^{-1}}$.
::end
::q Une réaction a une demi-vie qui ne dépend pas de la concentration initiale. Son ordre est… | 0 | *1 | 2 | Seul l'ordre 1 a t½ = ln 2 / k, indépendant de [A]₀.
`;
