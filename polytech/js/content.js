// Programme du Deuxième Bachelier Métallurgie, Faculté Polytechnique (UNILU), année 2025-2026.
// 17 cours en 7 unités. Chaque explication tient sur un écran (moins de 60 mots).
window.FORGE_UNITS = [
  { id: 'chi', titre: 'Sciences chimiques' },
  { id: 'met', titre: 'Sciences métallurgiques' },
  { id: 'fdt', titre: 'Sciences de l’ingénieur' },
  { id: 'info', titre: 'Informatique' },
  { id: 'hum', titre: 'Sciences humaines' },
  { id: 'math', titre: 'Mathématiques appliquées' },
  { id: 'stage', titre: 'Stage' }
];

window.FORGE_COURSES = [
  // ---------------- Sciences chimiques ----------------
  {
    id: 'chimana', ue: 'chi', n: 1, titre: 'Chimie analytique', credits: 5, viz: 'titrage',
    resume: 'Mesurer combien il y a d’un élément dans un échantillon. Au labo d’une usine, c’est elle qui dit si le minerai vaut la peine d’être traité.',
    etapes: [
      { t: 'Ce qu’on cherche', x: 'Une analyse répond à deux questions : qu’y a-t-il (analyse qualitative) et combien (analyse quantitative). Le résultat est une teneur : grammes par litre, pourcentage, ou ppm.' },
      { t: 'Le titrage', x: 'On ajoute goutte à goutte une solution de concentration connue jusqu’à ce que la réaction soit complète : c’est l’équivalence. À ce point, les quantités de matière se correspondent : Ca·Va = Cb·Vb pour un acide et une base qui réagissent mole à mole.' },
      { t: 'Repérer l’équivalence', x: 'Pour un acide fort dosé par une base forte, le pH monte doucement, puis saute brusquement autour de 7. Ce saut est l’équivalence. Un indicateur coloré ou un pH-mètre le repère. Glisse le volume sur la courbe.' },
      { t: 'La spectrophotométrie', x: 'Une solution colorée absorbe la lumière. Plus elle est concentrée, plus elle absorbe : A = ε·l·c (loi de Beer-Lambert). On trace une droite d’étalonnage avec des solutions connues, puis on lit la concentration inconnue.' },
      { t: 'Justesse et fidélité', x: 'Fidèle : les mesures répétées sont proches entre elles. Juste : leur moyenne est proche de la vraie valeur. On peut être fidèle et faux à cause d’une erreur systématique, par exemple une balance mal réglée.' }
    ],
    exemple: { q: '10,0 mL d’HCl sont dosés par NaOH à 0,100 mol/L. L’équivalence est à 12,5 mL. Concentration de l’acide ?', pas: ['À l’équivalence : Ca·Va = Cb·Vb.', 'Ca = Cb·Vb / Va = 0,100 × 12,5 / 10,0.', 'Les volumes sont dans la même unité : pas de conversion.'], r: 'Ca = 0,125 mol/L' },
    formules: [['Équivalence (1 pour 1)', 'Ca · Va = Cb · Vb', 'C_a\\,V_a = C_b\\,V_b'], ['pH', 'pH = −log [H₃O⁺]', '\\mathrm{pH} = -\\log\\,[\\mathrm{H_3O^+}]'], ['Beer-Lambert', 'A = ε · l · c', 'A = \\varepsilon\\, l\\, c'], ['Écart-type relatif', 'CV = s / x̄ × 100', 'CV = \\dfrac{s}{\\bar{x}} \\times 100']],
    retenir: ['Équivalence = quantités de matière égales.', 'Acide fort + base forte : saut de pH autour de 7.', 'A = ε·l·c : l’absorbance est proportionnelle à la concentration.', 'Fidèle ≠ juste.'],
    quiz: [
      { q: 'Pour HCl dosé par NaOH, le pH à l’équivalence vaut…', c: ['environ 3', 'environ 7', 'environ 11'], r: 1, e: 'Acide fort et base forte donnent une solution neutre (NaCl dans l’eau).' },
      { q: 'Si la concentration double, l’absorbance…', c: ['double', 'reste la même', 'est divisée par deux'], r: 0, e: 'A = ε·l·c : A est proportionnelle à c.' },
      { q: 'Des mesures très proches entre elles mais loin de la vraie valeur sont…', c: ['justes et fidèles', 'fidèles mais pas justes', 'justes mais pas fidèles'], r: 1, e: 'Proches entre elles = fidèles. Loin de la vraie valeur = pas justes.' }
    ],
    cartes: [['Équivalence', 'Point où le réactif ajouté a réagi exactement avec toute l’espèce dosée.'], ['Étalonnage', 'Mesurer des échantillons connus pour tracer la relation signal-concentration.'], ['ppm', 'Partie par million : 1 mg par kg, ou environ 1 mg par litre d’eau.']]
  },
  {
    id: 'chimphys', ue: 'chi', n: 2, titre: 'Chimie physique et cinétique', credits: 5, viz: 'cinetique', cours: true,
    resume: 'Pourquoi une réaction va vite ou lentement, et comment la chaleur l’accélère. C’est la base du réglage des fours et des cuves de lixiviation.',
    etapes: [
      { t: 'La vitesse de réaction', x: 'La vitesse est la quantité de réactif qui disparaît par unité de temps. Elle dépend de la concentration, de la température, de la surface de contact et des catalyseurs. Un minerai broyé fin réagit plus vite : plus de surface.' },
      { t: 'L’ordre de réaction', x: 'Pour une réaction d’ordre 1, la vitesse est proportionnelle à la concentration : v = k·C. La concentration diminue alors de façon exponentielle : C = C₀·e^(−kt).' },
      { t: 'La demi-vie', x: 'Pour l’ordre 1, le temps pour perdre la moitié du réactif est toujours le même : t½ = ln 2 / k. Après deux demi-vies il reste un quart, après trois un huitième.' },
      { t: 'La température : Arrhenius', x: 'k = A·e^(−Ea/RT). Ea est l’énergie d’activation : la marche à franchir. Plus T est haute, plus de molécules la franchissent. Près de la température ambiante, +10 °C double souvent la vitesse. Fais varier T à côté.' },
      { t: 'Équilibre et vitesse', x: 'La thermodynamique dit si une réaction est possible (ΔG < 0). La cinétique dit si elle est rapide. Une réaction peut être possible et pourtant très lente : le diamant devient graphite, mais sur des millions d’années.' }
    ],
    exemple: { q: 'Une réaction d’ordre 1 a k = 0,0231 min⁻¹. Demi-vie ?', pas: ['t½ = ln 2 / k.', 't½ = 0,693 / 0,0231.'], r: 't½ ≈ 30 min' },
    formules: [['Ordre 1', 'C = C₀ · e^(−k·t)', 'C = C_0\\, e^{-k t}'], ['Demi-vie (ordre 1)', 't½ = ln 2 / k', 't_{1/2} = \\dfrac{\\ln 2}{k}'], ['Arrhenius', 'k = A · e^(−Ea / R·T)', 'k = A\\, e^{-E_a/(R T)}'], ['Deux températures', 'ln(k₂/k₁) = (Ea/R)(1/T₁ − 1/T₂)', '\\ln\\dfrac{k_2}{k_1} = \\dfrac{E_a}{R}\\left(\\dfrac{1}{T_1} - \\dfrac{1}{T_2}\\right)']],
    retenir: ['Possible (ΔG < 0) ne veut pas dire rapide.', 'Ordre 1 : demi-vie constante, t½ = ln 2 / k.', 'Plus Ea est grande, plus la température compte.', 'T toujours en kelvins.'],
    quiz: [
      { q: 'Ordre 1, il reste 25 % du réactif. Combien de demi-vies sont passées ?', c: ['1', '2', '4'], r: 1, e: '100 → 50 → 25 % : deux demi-vies.' },
      { q: 'Broyer plus fin un minerai avant lixiviation…', c: ['ralentit la réaction', 'accélère la réaction', 'ne change rien'], r: 1, e: 'Plus de surface de contact, donc plus de réaction par seconde.' },
      { q: 'Dans la loi d’Arrhenius, T est exprimée en…', c: ['°C', 'K', '°F'], r: 1, e: 'Toujours en kelvins : T = θ + 273,15.' }
    ],
    cartes: [['Énergie d’activation', 'Énergie minimale pour que la réaction démarre. La « marche » à franchir.'], ['Catalyseur', 'Substance qui abaisse Ea et accélère la réaction sans être consommée.'], ['Constante de vitesse k', 'Nombre qui fixe la vitesse à une température donnée. Pour l’ordre 1, en s⁻¹ ou min⁻¹.']]
  },
  {
    id: 'electro', ue: 'chi', n: 3, titre: 'Électrochimie et applications', credits: 4, viz: 'faraday',
    resume: 'Le courant électrique fait des réactions chimiques, et l’inverse. C’est ainsi que le Katanga produit ses cathodes de cuivre, et c’est aussi ce qui fait rouiller l’acier.',
    etapes: [
      { t: 'Oxydation et réduction', x: 'Oxydation : perte d’électrons (Cu → Cu²⁺ + 2e⁻). Réduction : gain d’électrons (Cu²⁺ + 2e⁻ → Cu). L’oxydation se passe à l’anode, la réduction à la cathode.' },
      { t: 'Le potentiel standard', x: 'Chaque couple a un potentiel E°. Cu²⁺/Cu : +0,34 V. Fe²⁺/Fe : −0,44 V. Zn²⁺/Zn : −0,76 V. Le métal au potentiel le plus bas s’oxyde le premier. C’est pourquoi le zinc protège l’acier galvanisé.' },
      { t: 'La loi de Nernst', x: 'Le potentiel dépend de la concentration : E = E° − (0,0592/n)·log Q à 25 °C. Une solution plus pauvre en ions métalliques donne un potentiel plus bas.' },
      { t: 'L’électrolyse du cuivre', x: 'Dans une cellule d’électro-extraction (EW), le courant force Cu²⁺ à se déposer sur la cathode. Avec la lixiviation et l’extraction par solvant (SX), c’est la chaîne SX-EW du cuivre oxydé du Katanga.' },
      { t: 'La loi de Faraday', x: 'La masse déposée est proportionnelle à la charge : m = M·I·t / (n·F). Une partie du courant se perd en réactions parasites : le rendement de courant est souvent de 85 à 95 %. Joue avec le courant et la durée.' }
    ],
    exemple: { q: 'Une cellule fonctionne à 300 A pendant 24 h, rendement 90 %. Masse de cuivre ?', pas: ['t = 24 × 3600 = 86 400 s.', 'm théorique = 63,55 × 300 × 86 400 / (2 × 96 485) ≈ 8 536 g.', 'm réelle = 8 536 × 0,90.'], r: 'm ≈ 7,7 kg de cuivre' },
    formules: [['Faraday', 'm = M · I · t / (n · F)', 'm = \\dfrac{M\\, I\\, t}{n\\, F}'], ['Nernst (25 °C)', 'E = E° − (0,0592 / n) · log Q', 'E = E^\\circ - \\dfrac{0{,}0592}{n}\\,\\log Q'], ['Constante de Faraday', 'F = 96 485 C/mol', 'F = 96\\,485\\ \\mathrm{C/mol}']],
    retenir: ['Anode = oxydation, cathode = réduction.', 'Le métal au E° le plus bas se corrode en premier.', 'SX purifie, EW dépose.', '1 A pendant 1 h dépose environ 1,19 g de cuivre.'],
    quiz: [
      { q: 'Acier recouvert de zinc, rayé : quel métal se corrode d’abord ?', c: ['Le fer', 'Le zinc'], r: 1, e: 'E°(Zn) = −0,76 V < E°(Fe) = −0,44 V : le zinc s’oxyde et protège le fer.' },
      { q: 'À la cathode d’une cellule EW de cuivre…', c: ['Cu s’oxyde', 'Cu²⁺ se réduit en Cu', 'de l’oxygène se dépose'], r: 1, e: 'La cathode reçoit les électrons : réduction de Cu²⁺.' },
      { q: 'On double le courant. La masse déposée en 1 h…', c: ['double', 'reste la même', 'diminue'], r: 0, e: 'm est proportionnelle à I·t.' }
    ],
    cartes: [['Anode sacrificielle', 'Métal plus réducteur (zinc, magnésium) qui se corrode à la place de l’acier à protéger.'], ['SX-EW', 'Extraction par solvant puis électro-extraction : purification puis dépôt du cuivre.'], ['Rendement de courant', 'Masse réelle / masse prévue par Faraday.']]
  },
  {
    id: 'procedes', ue: 'chi', n: 4, titre: 'Procédés industriels et environnement', credits: 3, viz: null,
    resume: 'Comment une usine transforme la matière en produit, et ce qu’elle rejette. Un bon ingénieur compte les deux.',
    etapes: [
      { t: 'Le schéma de procédé', x: 'Une usine est une suite d’opérations : broyage, séparation, réaction, filtration, séchage. On les dessine en blocs reliés par des flèches de matière. Ce schéma (flowsheet) est la carte de l’usine.' },
      { t: 'Le bilan matière', x: 'Rien ne se perd : entrée = sortie + accumulation. En régime permanent, l’accumulation est nulle, donc entrée = sortie. On l’applique à la masse totale, puis à chaque élément (cuivre, cobalt, eau).' },
      { t: 'Les rejets gazeux', x: 'Le grillage des sulfures produit du dioxyde de soufre (SO₂). Rejeté, il donne des pluies acides. Capté, il devient de l’acide sulfurique, qui sert ensuite à la lixiviation : le déchet devient un réactif.' },
      { t: 'Les rejets liquides et solides', x: 'Les résidus de traitement partent dans des bassins (digues à résidus). Exposée à l’air et à l’eau, la pyrite s’oxyde et acidifie l’eau : c’est le drainage minier acide. Il libère des métaux dans les rivières.' },
      { t: 'Prévenir plutôt que traiter', x: 'Recycler l’eau, neutraliser les effluents à la chaux, couvrir les résidus, mesurer les rejets. Une étude d’impact environnemental est exigée avant d’ouvrir un projet minier.' }
    ],
    exemple: { q: 'Un épaississeur reçoit 100 t/h de pulpe à 30 % de solides. La sous-verse sort à 60 % de solides. Débit de sous-verse ?', pas: ['Solides entrants : 100 × 0,30 = 30 t/h.', 'Tous les solides sortent en sous-verse : 30 = Q × 0,60.', 'Q = 30 / 0,60.'], r: 'Q = 50 t/h (et 50 t/h d’eau claire en surverse)' },
    formules: [['Bilan matière', 'Entrée = Sortie + Accumulation', '\\text{Entrée} = \\text{Sortie} + \\text{Accumulation}'], ['Bilan sur un composant', 'Σ (débit × teneur) entrée = Σ (débit × teneur) sortie', '\\sum_{\\text{entrée}} \\dot{m}_i\\, x_i = \\sum_{\\text{sortie}} \\dot{m}_j\\, x_j']],
    retenir: ['En régime permanent : entrée = sortie.', 'Faire le bilan élément par élément.', 'Le SO₂ capté devient de l’acide sulfurique.', 'Pyrite + air + eau = drainage acide.'],
    quiz: [
      { q: 'En régime permanent, l’accumulation dans un réacteur vaut…', c: ['l’entrée', 'zéro', 'la sortie'], r: 1, e: 'Rien ne change dans le temps : pas d’accumulation.' },
      { q: 'Le SO₂ du grillage est souvent transformé en…', c: ['acide sulfurique', 'chaux', 'soude'], r: 0, e: 'L’usine d’acide transforme SO₂ en H₂SO₄, utile en lixiviation.' },
      { q: 'Le drainage minier acide vient surtout de l’oxydation de…', c: ['la pyrite', 'la calcite', 'le quartz'], r: 0, e: 'La pyrite FeS₂ s’oxyde en acide sulfurique et en fer dissous.' }
    ],
    cartes: [['Flowsheet', 'Schéma des opérations d’une usine, avec les flux de matière.'], ['Régime permanent', 'Les débits et teneurs ne changent pas dans le temps.'], ['Neutralisation', 'Remonter le pH d’un effluent acide, souvent avec de la chaux.']]
  },

  // ---------------- Sciences métallurgiques ----------------
  {
    id: 'cristallo', ue: 'met', n: 5, titre: 'Cristallographie, minéralogie et radiocristallographie', court: 'Cristallographie et minéralogie', credits: 5, viz: 'crystal',
    resume: 'Les atomes d’un métal sont rangés en motifs réguliers. Le motif décide de la ductilité, de la densité et de la réponse aux rayons X.',
    etapes: [
      { t: 'La maille', x: 'Un cristal répète le même petit bloc d’atomes dans les trois directions. Ce bloc est la maille. Si tu connais la maille, tu connais tout le cristal.' },
      { t: 'Trois mailles pour les métaux', x: 'Cubique centrée (CC), cubique à faces centrées (CFC), hexagonale compacte (HC). Fais tourner les modèles : regarde où sont les atomes.' },
      { t: 'Compter les atomes', x: 'Un atome au coin compte pour 1/8, sur une face pour 1/2, au centre pour 1. CC : 8 × 1/8 + 1 = 2. CFC : 8 × 1/8 + 6 × 1/2 = 4.' },
      { t: 'La compacité', x: 'C’est la part du volume occupée par les atomes. CC : 0,68. CFC et HC : 0,74. Le CFC a beaucoup de plans qui glissent : le cuivre et l’aluminium sont très ductiles.' },
      { t: 'Indices de Miller', x: 'Pour nommer un plan : intersections avec les axes, inverses, puis entiers. Coupe x à 1, parallèle à y et z : (1, ∞, ∞) → (1, 0, 0) → plan (100).' },
      { t: 'La diffraction des rayons X', x: 'Les plans d’atomes réfléchissent les rayons X seulement sous certains angles : nλ = 2d·sin θ (loi de Bragg). Les angles mesurés donnent les distances d, donc la maille et le minéral.' },
      { t: 'Les minéraux du Katanga', x: 'Un minéral a une composition et une maille définies. Malachite Cu₂CO₃(OH)₂ et chrysocolle : cuivre oxydé. Chalcopyrite CuFeS₂ : cuivre sulfuré. Hétérogénite CoO(OH) : cobalt. Le type de minéral décide du procédé.' }
    ],
    exemple: { q: 'Fer α (CC), a = 0,2866 nm. Distance d₁₁₀ ?', pas: ['Cubique : d = a / √(h² + k² + l²).', 'Pour (110) : √(1 + 1 + 0) = √2 ≈ 1,414.', 'd = 0,2866 / 1,414.'], r: 'd₁₁₀ ≈ 0,2027 nm' },
    formules: [['CC', 'a = 4R / √3', 'a = \\dfrac{4R}{\\sqrt{3}}'], ['CFC', 'a = 2√2 · R', 'a = 2\\sqrt{2}\\, R'], ['Distance interréticulaire', 'd = a / √(h² + k² + l²)', 'd_{hkl} = \\dfrac{a}{\\sqrt{h^2 + k^2 + l^2}}'], ['Bragg', 'n · λ = 2 · d · sin θ', 'n\\,\\lambda = 2\\, d \\sin\\theta'], ['Masse volumique', 'ρ = n · M / (N_A · a³)', '\\rho = \\dfrac{n\\, M}{N_A\\, a^3}']],
    retenir: ['CC : 2 atomes, compacité 0,68 (Fe α, Cr, W).', 'CFC : 4 atomes, 0,74 (Cu, Al, Ni, Fe γ).', 'HC : 0,74 (Zn, Mg, Co, Ti).', 'Bragg relie l’angle mesuré à la distance entre plans.'],
    quiz: [
      { q: 'Combien d’atomes dans une maille CFC ?', c: ['2', '4', '6'], r: 1, e: '8 × 1/8 + 6 × 1/2 = 4.' },
      { q: 'Le cuivre cristallise en…', c: ['CC', 'CFC', 'HC'], r: 1, e: 'CFC, d’où sa grande ductilité.' },
      { q: 'La loi de Bragg relie l’angle de diffraction à…', c: ['la masse atomique', 'la distance entre plans', 'la température'], r: 1, e: 'nλ = 2d·sin θ.' },
      { q: 'La malachite est un minerai de…', c: ['cobalt', 'cuivre oxydé', 'cuivre sulfuré'], r: 1, e: 'Cu₂CO₃(OH)₂ : un carbonate de cuivre, minerai oxydé.' }
    ],
    cartes: [['Coordinence', 'Nombre de plus proches voisins. CC : 8. CFC et HC : 12.'], ['Allotropie', 'Plusieurs mailles pour un même élément selon T. Fer α (CC) ↔ fer γ (CFC) à 912 °C.'], ['Diffractogramme', 'Courbe d’intensité en fonction de 2θ. Chaque minéral a ses pics.']]
  },
  {
    id: 'fec', ue: 'met', n: 6, titre: 'Diagrammes des phases et équilibres des solutions', court: 'Diagrammes des phases', credits: 4, viz: 'fec',
    resume: 'Un diagramme de phases est une carte. Avec la composition et la température, il dit quelles phases sont présentes et en quelle quantité.',
    etapes: [
      { t: 'Lire la carte', x: 'En horizontal : la composition (ici le % de carbone). En vertical : la température. Chaque zone est une phase ou un mélange de deux phases. Déplace le point : le nom de la zone s’affiche.' },
      { t: 'La règle des phases', x: 'À pression fixée : V = C − P + 1. C : nombre de constituants, P : nombre de phases, V : variables qu’on peut changer librement. Binaire avec trois phases : V = 0. Le point est fixe, c’est un point invariant.' },
      { t: 'Les phases du fer-carbone', x: 'Ferrite α : fer CC, presque sans carbone, tendre. Austénite γ : fer CFC, jusqu’à 2,11 % C, à chaud. Cémentite Fe₃C : 6,67 % C, dure et fragile.' },
      { t: 'Eutectoïde et eutectique', x: 'À 727 °C et 0,77 % C, l’austénite devient perlite (ferrite + cémentite en lamelles). À 1147 °C et 4,3 % C, le liquide devient lédéburite. Moins de 2,11 % C : acier. Plus : fonte.' },
      { t: 'La règle des leviers', x: 'Dans une zone à deux phases, trace l’horizontale. La part d’une phase est la longueur du segment opposé divisée par la longueur totale. Acier à 0,4 % C sous 727 °C : perlite = (0,4 − 0,022) / (0,77 − 0,022) ≈ 51 %.' }
    ],
    exemple: { q: 'Acier à 0,20 % C refroidi lentement sous 727 °C. Part de perlite ?', pas: ['Hypoeutectoïde : ferrite proeutectoïde + perlite.', 'w_P = (C₀ − 0,022) / (0,77 − 0,022).', 'w_P = 0,178 / 0,748.'], r: 'w_P ≈ 24 % de perlite, 76 % de ferrite proeutectoïde' },
    formules: [['Règle des phases (P fixée)', 'V = C − P + 1', 'V = C - P + 1'], ['Règle des leviers', 'w_α = (C_β − C₀) / (C_β − C_α)', 'w_\\alpha = \\dfrac{C_\\beta - C_0}{C_\\beta - C_\\alpha}'], ['Perlite (hypoeutectoïde)', 'w_P = (C₀ − 0,022) / (0,77 − 0,022)', 'w_P = \\dfrac{C_0 - 0{,}022}{0{,}77 - 0{,}022}']],
    retenir: ['Eutectoïde : 727 °C, 0,77 % C → perlite.', 'Eutectique : 1147 °C, 4,3 % C → lédéburite.', 'Acier < 2,11 % C < fonte.', 'Point invariant : V = 0.'],
    quiz: [
      { q: 'Un alliage Fe-C à 3 % C est…', c: ['un acier', 'une fonte'], r: 1, e: 'Au-delà de 2,11 % C, c’est une fonte.' },
      { q: 'Binaire, pression fixée, trois phases en équilibre : V = ?', c: ['0', '1', '2'], r: 0, e: 'V = 2 − 3 + 1 = 0 : point invariant.' },
      { q: 'La perlite est faite de…', c: ['ferrite + cémentite', 'austénite + cémentite', 'ferrite + austénite'], r: 0, e: 'Lamelles alternées de ferrite α et de cémentite.' },
      { q: 'Quelle phase dissout le plus de carbone ?', c: ['Ferrite', 'Austénite'], r: 1, e: 'L’austénite CFC : jusqu’à 2,11 % C.' }
    ],
    cartes: [['Perlite', 'Ferrite + cémentite en lamelles, formée à 727 °C depuis l’austénite à 0,77 % C.'], ['Solvus', 'Ligne de solubilité maximale d’un élément dans une phase solide.'], ['Point invariant', 'Point où trois phases coexistent dans un binaire. Température et compositions fixées.']]
  },
  {
    id: 'metgen', ue: 'met', n: 7, titre: 'Métallurgie générale', credits: 4, viz: null,
    resume: 'Le chemin du minerai jusqu’au métal : concentrer, puis extraire par la chaleur, par l’eau ou par le courant.',
    etapes: [
      { t: 'Du minerai au concentré', x: 'Le minerai contient peu de métal (souvent 1 à 5 % de cuivre). On le broie, puis on sépare la partie utile : flottation, gravité, magnétisme. On obtient un concentré riche et un rejet pauvre.' },
      { t: 'La flottation', x: 'On rend les grains de sulfure hydrophobes avec un réactif (collecteur). Des bulles d’air s’y accrochent et les remontent en mousse. Les grains de gangue restent dans la pulpe.' },
      { t: 'Teneur et récupération', x: 'Teneur : % de métal dans un produit. Récupération : part du métal du minerai qui finit dans le concentré. Les deux s’opposent souvent : viser un concentré plus riche fait perdre du métal.' },
      { t: 'Trois voies d’extraction', x: 'Pyrométallurgie : à haute température (grillage, fusion, réduction). Hydrométallurgie : dans l’eau (lixiviation, purification). Électrométallurgie : par le courant (électrolyse). Le cuivre oxydé du Katanga passe surtout par l’hydro.' },
      { t: 'Le diagramme d’Ellingham', x: 'Il donne ΔG° de formation des oxydes en fonction de T. Un élément dont la droite est plus bas réduit l’oxyde d’un élément plus haut. La droite de C → CO descend quand T monte : le carbone réduit beaucoup d’oxydes à chaud.' }
    ],
    exemple: { q: 'Alimentation 2 % Cu, concentré 25 % Cu, rejet 0,2 % Cu. Récupération ?', pas: ['R = c·(f − t) / [f·(c − t)] × 100.', 'R = 25 × (2 − 0,2) / [2 × (25 − 0,2)] × 100.', 'R = 45 / 49,6 × 100.'], r: 'R ≈ 90,7 %' },
    formules: [['Récupération (deux produits)', 'R = c·(f − t) / [f·(c − t)] × 100', 'R = \\dfrac{c\\,(f - t)}{f\\,(c - t)} \\times 100'], ['Rapport de concentration', 'K = (c − t) / (f − t)', 'K = \\dfrac{c - t}{f - t}']],
    retenir: ['Concentrer d’abord, extraire ensuite.', 'Teneur et récupération s’opposent.', 'Pyro, hydro, électro.', 'Ellingham : plus bas réduit plus haut.'],
    quiz: [
      { q: 'La flottation sépare les grains selon…', c: ['leur densité', 'leur hydrophobie', 'leur couleur'], r: 1, e: 'Les grains rendus hydrophobes s’accrochent aux bulles.' },
      { q: 'La lixiviation appartient à…', c: ['la pyrométallurgie', 'l’hydrométallurgie', 'l’électrométallurgie'], r: 1, e: 'On dissout le métal dans une solution aqueuse.' },
      { q: 'Sur Ellingham, un métal dont la droite est plus bas peut…', c: ['réduire les oxydes au-dessus', 'être réduit par eux'], r: 0, e: 'Son oxyde est plus stable : il prend l’oxygène des oxydes moins stables.' }
    ],
    cartes: [['Gangue', 'Partie sans valeur du minerai (quartz, silicates…).'], ['Grillage', 'Chauffage d’un sulfure à l’air : il devient oxyde et libère du SO₂.'], ['Collecteur', 'Réactif de flottation qui rend un minéral hydrophobe.']]
  },
  {
    id: 'rheo', ue: 'met', n: 8, titre: 'Rhéologie des matériaux', credits: 3, viz: 'rheo',
    resume: 'Comment un matériau s’écoule ou se déforme avec le temps. Elle explique les pulpes de minerai dans les tuyaux et le fluage des pièces chaudes.',
    etapes: [
      { t: 'Contrainte et vitesse de cisaillement', x: 'Si tu cisailles un fluide, il résiste avec une contrainte τ (en Pa). La vitesse de cisaillement γ̇ (en s⁻¹) dit à quelle vitesse les couches glissent. La rhéologie relie τ et γ̇.' },
      { t: 'Le fluide newtonien', x: 'τ = η·γ̇ : une droite qui part de zéro. La viscosité η est constante. L’eau, l’huile, l’air. Compare les courbes à côté.' },
      { t: 'Les fluides non newtoniens', x: 'Rhéofluidifiant : il devient plus fluide quand on agite (τ = K·γ̇ⁿ, n < 1). Fluide de Bingham : il ne coule qu’au-delà d’un seuil τ₀ (τ = τ₀ + ηp·γ̇). Les pulpes minières épaisses et le béton frais se comportent souvent ainsi.' },
      { t: 'Les solides viscoélastiques', x: 'Ressort = élastique. Amortisseur = visqueux. Modèle de Maxwell : en série, la contrainte se relâche. Modèle de Kelvin-Voigt : en parallèle, la déformation arrive avec retard.' },
      { t: 'Le fluage', x: 'Sous charge constante et à chaud (au-dessus d’environ 0,4 fois la température de fusion en kelvins), un métal s’allonge lentement : fluage primaire, secondaire à vitesse constante, puis tertiaire jusqu’à la rupture.' }
    ],
    exemple: { q: 'Une pulpe de Bingham : τ₀ = 12 Pa, ηp = 0,05 Pa·s. Contrainte à γ̇ = 200 s⁻¹ ?', pas: ['τ = τ₀ + ηp·γ̇.', 'τ = 12 + 0,05 × 200 = 12 + 10.'], r: 'τ = 22 Pa' },
    formules: [['Newton', 'τ = η · γ̇', '\\tau = \\eta\\, \\dot{\\gamma}'], ['Bingham', 'τ = τ₀ + ηp · γ̇', '\\tau = \\tau_0 + \\eta_p\\, \\dot{\\gamma}'], ['Loi puissance', 'τ = K · γ̇ⁿ', '\\tau = K\\, \\dot{\\gamma}^{\\,n}'], ['Viscosité apparente', 'η_app = τ / γ̇', '\\eta_{app} = \\dfrac{\\tau}{\\dot{\\gamma}}']],
    retenir: ['Newtonien : viscosité constante.', 'Bingham : seuil τ₀ avant d’écouler.', 'Maxwell = série, Kelvin-Voigt = parallèle.', 'Fluage : à chaud, sous charge, avec le temps.'],
    quiz: [
      { q: 'Une pâte qui ne coule pas tant qu’on ne pousse pas assez fort est…', c: ['newtonienne', 'un fluide de Bingham', 'rhéoépaississante'], r: 1, e: 'Elle a un seuil d’écoulement τ₀.' },
      { q: 'Pour un rhéofluidifiant, l’indice n est…', c: ['inférieur à 1', 'égal à 1', 'supérieur à 1'], r: 0, e: 'n < 1 : la viscosité apparente baisse quand γ̇ augmente.' },
      { q: 'Le fluage secondaire se fait à…', c: ['vitesse de déformation constante', 'vitesse qui augmente', 'déformation nulle'], r: 0, e: 'C’est la phase la plus longue, utilisée pour dimensionner.' }
    ],
    cartes: [['Viscosité', 'Résistance d’un fluide à l’écoulement. En Pa·s.'], ['Seuil d’écoulement', 'Contrainte minimale pour qu’un fluide de Bingham se mette à couler.'], ['Relaxation', 'Baisse de la contrainte dans le temps à déformation constante.']]
  },

  // ---------------- Sciences de l'ingénieur ----------------
  {
    id: 'mecaflu', ue: 'fdt', n: 9, titre: 'Mécanique des fluides et hydraulique appliquée', court: 'Mécanique des fluides', credits: 4, viz: 'reynolds',
    resume: 'Comment l’eau et les pulpes circulent dans les tuyaux, les pompes et les cuves. Tout débit d’usine se calcule avec ces lois.',
    etapes: [
      { t: 'La pression dans un liquide', x: 'Au repos, la pression augmente avec la profondeur : p = p₀ + ρ·g·h. À 10 m sous l’eau, on gagne environ 1 bar.' },
      { t: 'La conservation du débit', x: 'Ce qui entre sort : Q = S·V est le même partout dans un tuyau. Si la section diminue, la vitesse augmente. C’est le doigt sur le tuyau d’arrosage.' },
      { t: 'Bernoulli', x: 'Le long d’un écoulement sans pertes : p + ½ρV² + ρgz = constante. Là où le fluide va plus vite, la pression baisse. C’est le principe du venturi, qui sert à mesurer un débit.' },
      { t: 'Laminaire ou turbulent', x: 'Le nombre de Reynolds Re = ρVD/μ compare l’inertie à la viscosité. Re < 2000 : écoulement laminaire, en couches. Re > 4000 : turbulent, en tourbillons. Change la vitesse à côté.' },
      { t: 'Les pertes de charge', x: 'Le frottement fait perdre de la pression : Δp = f·(L/D)·(ρV²/2). En laminaire, f = 64/Re. La pompe doit fournir ces pertes plus la hauteur à monter.' }
    ],
    exemple: { q: 'Eau (ρ = 1000 kg/m³, μ = 0,001 Pa·s) à 1 m/s dans un tuyau de 5 cm. Régime ?', pas: ['Re = ρ·V·D / μ.', 'Re = 1000 × 1 × 0,05 / 0,001 = 50 000.', '50 000 > 4000.'], r: 'Re = 50 000 : écoulement turbulent' },
    formules: [['Hydrostatique', 'p = p₀ + ρ · g · h', 'p = p_0 + \\rho\\, g\\, h'], ['Débit', 'Q = S · V', 'Q = S\\, V'], ['Bernoulli', 'p + ½ρV² + ρgz = cte', 'p + \\tfrac{1}{2}\\rho V^2 + \\rho g z = \\text{cte}'], ['Reynolds', 'Re = ρ · V · D / μ', 'Re = \\dfrac{\\rho\\, V\\, D}{\\mu}'], ['Darcy-Weisbach', 'Δp = f · (L/D) · ρV²/2', '\\Delta p = f\\, \\dfrac{L}{D}\\, \\dfrac{\\rho V^2}{2}']],
    retenir: ['Section plus petite = vitesse plus grande.', 'Vitesse plus grande = pression plus basse (Bernoulli).', 'Re < 2000 laminaire, Re > 4000 turbulent.', 'Laminaire : f = 64/Re.'],
    quiz: [
      { q: 'Le diamètre d’un tuyau est divisé par 2. La vitesse est multipliée par…', c: ['2', '4', '0,5'], r: 1, e: 'S ∝ D² : la section est divisée par 4, donc V × 4.' },
      { q: 'Re = 800. L’écoulement est…', c: ['laminaire', 'turbulent'], r: 0, e: 'En dessous d’environ 2000 : laminaire.' },
      { q: 'Dans un venturi, au col (section la plus petite), la pression est…', c: ['plus haute', 'plus basse'], r: 1, e: 'La vitesse monte, donc la pression baisse.' }
    ],
    cartes: [['Perte de charge', 'Pression perdue par frottement le long d’un tuyau ou dans un coude.'], ['Nombre de Reynolds', 'Rapport inertie / viscosité. Dit si l’écoulement est laminaire ou turbulent.'], ['Hauteur manométrique', 'Énergie par unité de poids que la pompe donne au fluide, en mètres.']]
  },
  {
    id: 'rdm', ue: 'fdt', n: 10, titre: 'Résistance des matériaux', credits: 4, viz: 'traction',
    resume: 'Calculer si une pièce tient sous la charge, et de combien elle se déforme. C’est ce qui empêche un pont ou un arbre de machine de casser.',
    etapes: [
      { t: 'Contrainte et déformation', x: 'Contrainte : σ = F / S, en MPa (N/mm²). Déformation : ε = ΔL / L₀, sans unité. On divise par la section et la longueur pour comparer des pièces de tailles différentes.' },
      { t: 'L’essai de traction', x: 'On tire sur une éprouvette jusqu’à la rupture. Au début, une droite : σ = E·ε (Hooke). Puis Re, la limite d’élasticité. Puis Rm, le maximum. Puis la striction et la rupture. Lance l’essai à côté.' },
      { t: 'Le coefficient de sécurité', x: 'On ne fait jamais travailler une pièce jusqu’à Re. On impose σ ≤ Re / s, avec s souvent entre 1,5 et 3 selon le risque et la confiance dans les charges.' },
      { t: 'La flexion', x: 'Une poutre chargée se courbe : le dessus est comprimé, le dessous tendu. σ = M·y / I. Le moment d’inertie I d’un rectangle vaut b·h³/12 : doubler la hauteur rend la poutre 8 fois plus rigide.' },
      { t: 'Le cisaillement', x: 'Deux forces opposées qui veulent faire glisser une section : τ = F / S. C’est le cas d’un boulon ou d’un rivet. Un boulon en double cisaillement travaille sur deux sections.' }
    ],
    exemple: { q: 'Barre d’acier Ø 20 mm, Re = 250 MPa, s = 2. Force maximale en traction ?', pas: ['S = π·d²/4 = π × 20² / 4 ≈ 314 mm².', 'σ admissible = Re / s = 125 MPa.', 'F = σ × S = 125 × 314 ≈ 39 270 N.'], r: 'F ≈ 39 kN' },
    formules: [['Contrainte', 'σ = F / S₀', '\\sigma = \\dfrac{F}{S_0}'], ['Hooke', 'σ = E · ε', '\\sigma = E\\, \\varepsilon'], ['Condition de résistance', 'σ ≤ Re / s', '\\sigma \\le \\dfrac{R_e}{s}'], ['Flexion', 'σ = M · y / I', '\\sigma = \\dfrac{M\\, y}{I}'], ['Rectangle', 'I = b · h³ / 12', 'I = \\dfrac{b\\, h^3}{12}']],
    retenir: ['Domaine élastique : réversible, pente = E.', 'Re : début de la déformation permanente.', 'Doubler la hauteur d’une poutre : 8 fois plus rigide.', 'Toujours un coefficient de sécurité.'],
    quiz: [
      { q: 'Section 50 mm², force 20 kN. Contrainte ?', c: ['40 MPa', '400 MPa', '4 MPa'], r: 1, e: '20 000 N / 50 mm² = 400 MPa.' },
      { q: 'La pente de la droite élastique est…', c: ['Re', 'Rm', 'le module d’Young E'], r: 2, e: 'σ = E·ε.' },
      { q: 'On double la hauteur h d’une poutre rectangulaire. I est multiplié par…', c: ['2', '4', '8'], r: 2, e: 'I = b·h³/12 : 2³ = 8.' }
    ],
    cartes: [['Module d’Young', 'Rigidité du matériau. Acier ≈ 210 GPa, aluminium ≈ 70 GPa.'], ['Limite d’élasticité Re', 'Contrainte au-delà de laquelle la déformation devient permanente.'], ['Moment d’inertie I', 'Mesure de la résistance d’une section à la flexion. En mm⁴.']]
  },
  {
    id: 'machines', ue: 'fdt', n: 11, titre: 'Théorie et construction des machines', court: 'Construction des machines', credits: 4, viz: null,
    resume: 'Comment une machine transmet le mouvement : moteurs, arbres, engrenages, courroies. Broyeurs, pompes et convoyeurs en sont faits.',
    etapes: [
      { t: 'Puissance, couple, vitesse', x: 'Un arbre qui tourne transmet une puissance P = C·ω. C est le couple (N·m), ω la vitesse angulaire (rad/s). Avec N en tours par minute : ω = 2π·N / 60.' },
      { t: 'Le réducteur', x: 'Un moteur tourne vite avec peu de couple. Un broyeur veut l’inverse. Le réducteur échange de la vitesse contre du couple : la puissance reste presque la même, moins les pertes.' },
      { t: 'Les engrenages', x: 'Rapport de réduction : i = N₁ / N₂ = Z₂ / Z₁ (nombres de dents). Si la grande roue a 3 fois plus de dents, elle tourne 3 fois moins vite et transmet environ 3 fois plus de couple.' },
      { t: 'Le rendement', x: 'η = P sortie / P entrée. Chaque étage perd un peu : un engrenage droit bien lubrifié a souvent un rendement autour de 0,97 à 0,99. Les rendements des étages se multiplient.' },
      { t: 'Les organes de machine', x: 'Arbres (torsion et flexion), roulements (guident la rotation), clavettes (lient la roue à l’arbre), accouplements (relient deux arbres). Chacun se dimensionne avec la résistance des matériaux.' }
    ],
    exemple: { q: 'Moteur 15 kW à 1450 tr/min, réducteur i = 5, rendement 0,95. Couple en sortie ?', pas: ['N sortie = 1450 / 5 = 290 tr/min.', 'ω = 2π × 290 / 60 ≈ 30,4 rad/s.', 'P sortie = 15 000 × 0,95 = 14 250 W.', 'C = P / ω = 14 250 / 30,4.'], r: 'C ≈ 469 N·m' },
    formules: [['Puissance', 'P = C · ω', 'P = C\\, \\omega'], ['Vitesse angulaire', 'ω = 2π · N / 60', '\\omega = \\dfrac{2\\pi N}{60}'], ['Engrenages', 'i = N₁ / N₂ = Z₂ / Z₁', 'i = \\dfrac{N_1}{N_2} = \\dfrac{Z_2}{Z_1}'], ['Rendement', 'η = P_s / P_e', '\\eta = \\dfrac{P_s}{P_e}']],
    retenir: ['P = C·ω : vitesse contre couple.', 'i = Z₂ / Z₁.', 'Les rendements se multiplient.', 'ω en rad/s, pas en tr/min.'],
    quiz: [
      { q: 'Pignon 20 dents, roue 60 dents. Rapport de réduction ?', c: ['1/3', '3', '40'], r: 1, e: 'i = Z₂ / Z₁ = 60 / 20 = 3.' },
      { q: 'À puissance égale, si la vitesse baisse, le couple…', c: ['baisse', 'augmente', 'ne change pas'], r: 1, e: 'P = C·ω : ω baisse, C augmente.' },
      { q: 'Deux étages de rendement 0,9. Rendement total ?', c: ['0,9', '0,81', '1,8'], r: 1, e: '0,9 × 0,9 = 0,81.' }
    ],
    cartes: [['Couple', 'Effet de rotation d’une force : force × bras de levier. En N·m.'], ['Réducteur', 'Mécanisme qui baisse la vitesse et augmente le couple.'], ['Roulement', 'Organe qui guide un arbre en rotation avec peu de frottement.']]
  },
  {
    id: 'thermo', ue: 'fdt', n: 12, titre: 'Thermodynamique appliquée', credits: 4, cours: true, viz: 'pv', vizCh: { 4: 'cycles' },
    resume: 'Suivre l’énergie qui entre et sort d’une machine, en chaleur et en travail. C’est la base des moteurs, des turbines, des chaudières, des fours et des tuyères.',
    source: 'Plan du recueil d’exercices de Thermodynamique appliquée, Bac 2 Polytechnique UNILU 2025-2026 (Prof. W. Kitobo, CT A. Mwamba). Les numéros d’exercices renvoient à ce recueil. Explications rédigées pour Forge.',
    chapitres: ['La méthode et les bases', 'Le premier principe', 'Le second principe', 'La vapeur d’eau', 'Les cycles', 'La combustion', 'Les tuyères'],
    etapes: [
      { ch: 0, t: 'La méthode en 7 étapes', x: 'Ton professeur veut la même démarche pour chaque exercice. 1. Délimite le système. 2. Note l’état d’entrée. 3. Note l’état de sortie. 4. Nomme la transformation : isochore, isobare, isotherme, adiabatique, isentropique, isenthalpique ou polytropique. 5. Dessine-la sur un diagramme (p,v), (T,s) ou (h,s). 6. Choisis le modèle du fluide : gaz parfait, vapeur d’eau ou fluide frigorigène. 7. Seulement alors, applique le premier principe, le second principe et la conservation du débit.', src: 'Recueil, introduction' },
      { ch: 0, t: 'Système fermé ou ouvert', x: 'Fermé : la matière reste dedans, par exemple le gaz dans un cylindre avec piston. Ouvert : la matière traverse, par exemple une turbine, un compresseur, une tuyère. On ne calcule pas de la même façon : en fermé on suit l’énergie interne U, en ouvert l’enthalpie h.', src: 'Recueil, partie I · polycopié Beriache, ch. 1' },
      { ch: 0, t: 'Le gaz parfait', x: 'Pour 1 kg : p·v = r·T, avec r = 8 314 / M (M en kg/kmol). Air : r = 287 J/kg·K. Azote (M = 28) : r ≈ 297. Deux chaleurs massiques : cp à pression constante, cv à volume constant. cp − cv = r et γ = cp / cv (air : 1,4). Toujours T en kelvins et p en pascals.', src: 'Exercices 4 à 10 · Beriache, ch. 2' },
      { ch: 0, t: 'Le travail sur le diagramme (p,v)', x: 'Le travail d’un système fermé est l’aire sous la courbe dans le diagramme (p,v). Beaucoup d’exercices utilisent la loi polytropique p·v^n = constante. n = 0 : isobare. n = 1 : isotherme. n = γ : adiabatique réversible. n infini : isochore. Travail fourni par le gaz : W = (p₁V₁ − p₂V₂) / (n − 1). Sur un cycle, le travail net est l’aire enfermée.', src: 'Exercices 2, 3, 8, 10, 11' },

      { ch: 1, t: 'Premier principe en système fermé', x: 'L’énergie se conserve : Q + W = ΔU, où Q et W sont reçus par le système. Pour un gaz parfait, ΔU = m·cv·ΔT. Attention : certains cours comptent le travail fourni positif (Q − W = ΔU). Garde la convention de ton professeur et ne la change jamais au milieu d’un exercice.', src: 'Exercices 1 à 10 · Beriache, ch. 2' },
      { ch: 1, t: 'Les transformations types', x: 'Isochore : W = 0, Q = m·cv·ΔT. Isobare : Q = m·cp·ΔT. Isotherme : ΔU = 0, donc Q = −W. Adiabatique : Q = 0, donc W = ΔU. Polytropique : Q = m·cv·(n − γ)/(n − 1)·ΔT. Si n est plus grand que γ, une compression reçoit de la chaleur. Si n est plus petit que γ, elle en perd.', src: 'Exercices 8, 9, 10' },
      { ch: 1, t: 'Système ouvert en régime permanent', x: 'Pour 1 kg qui traverse la machine : q + w = Δh + Δc²/2 + g·Δz. Turbine : w négatif, elle fournit du travail. Compresseur : w positif. Tuyère : pas de travail, l’enthalpie devient vitesse. Vanne de laminage : h reste constant (isenthalpique). Le débit se conserve : ṁ = A·c / v. Chambre de mélange : la somme des ṁ·h entrants égale ṁ·h sortant.', src: 'Exercices 12 à 15, 25, 26' },

      { ch: 2, t: 'L’entropie', x: 'L’entropie s mesure le désordre. Pour un gaz parfait : Δs = cp·ln(T₂/T₁) − r·ln(p₂/p₁). Isentropique veut dire adiabatique et réversible : s ne change pas, et T₂/T₁ = (p₂/p₁)^((γ−1)/γ). Sur le diagramme (T,s), la chaleur échangée est l’aire sous la courbe.', src: 'Exercices 16 à 21 · Beriache, ch. 3' },
      { ch: 2, t: 'Réversible ou non : le test', x: 'Dans une machine isolée (sans chaleur échangée), l’entropie ne peut qu’augmenter. Si tu calcules Δs > 0 pour une détente adiabatique, la transformation est irréversible : frottements, chocs, tourbillons. Δs = 0 : idéale. Δs < 0 sans chaleur évacuée : impossible, ton calcul contient une erreur.', src: 'Exercice 21' },
      { ch: 2, t: 'Le rendement isentropique', x: 'Une vraie machine fait moins bien que la machine idéale. Turbine : η = (h₁ − h₂ réel) / (h₁ − h₂ idéal). Compresseur : l’inverse, η = travail idéal / travail réel. Méthode : calcule d’abord l’état idéal (isentropique), puis corrige avec η. Pour un gaz parfait, remplace les h par cp·T.', src: 'Exercices 13, 22, 23, 31, 32' },
      { ch: 2, t: 'La limite de Carnot', x: 'Aucun moteur ne change toute la chaleur en travail. Entre une source chaude T_c et une source froide T_f (en kelvins), le meilleur rendement possible est η = 1 − T_f / T_c. Pour une machine frigorifique, le meilleur COP est T_f / (T_c − T_f).', src: 'Beriache, ch. 3 et 5' },

      { ch: 3, t: 'Liquide, vapeur et saturation', x: 'À une pression donnée, l’eau bout à une seule température : la température de saturation (100 °C à 1 bar, environ 180 °C à 10 bar). Entre le liquide saturé et la vapeur saturée sèche, on a une vapeur humide : un mélange des deux. Au-delà, la vapeur est surchauffée.', src: 'Beriache, ch. 4' },
      { ch: 3, t: 'Le titre x', x: 'Le titre x est la part de vapeur dans le mélange : x = 0 liquide saturé, x = 1 vapeur saturée sèche. Toute grandeur se calcule pareil : h = h_f + x·h_fg, s = s_f + x·s_fg, v ≈ x·v_g. Les valeurs f (liquide) et g (vapeur) se lisent dans la table de vapeur, à la pression ou à la température donnée.', src: 'Exercices 16 à 19, 24' },
      { ch: 3, t: 'Lire les tables et le diagramme (h,s)', x: 'La vapeur n’est pas un gaz parfait : on n’utilise pas p·v = r·T, on lit les tables. Méthode : 1. Repère l’état (saturé ou surchauffé). 2. Lis h et s. 3. Pour une détente isentropique, garde s constant et cherche l’état final avec cette valeur de s. Le diagramme de Mollier (h,s) fait la même chose en lecture graphique.', src: 'Exercices 22, 23, 38 à 46' },

      { ch: 4, t: 'Otto et Diesel', x: 'Otto (moteur essence) : compression isentropique, chaleur reçue à volume constant, détente, rejet à volume constant. Rendement : η = 1 − 1/r^(γ−1), où r est le taux de compression. Diesel : la chaleur est reçue à pression constante. À même r, Diesel rend moins bien qu’Otto, mais il fonctionne avec r de 15 à 22, donc il gagne au total.', src: 'Exercices 33 à 36 · Beriache, ch. 5' },
      { ch: 4, t: 'Brayton : la turbine à gaz', x: 'Compresseur, chambre de combustion à pression constante, turbine. Idéal : η = 1 − 1/π^((γ−1)/γ), où π est le rapport des pressions. Une grande partie du travail de la turbine sert à entraîner le compresseur. La régénération réchauffe l’air comprimé avec les gaz chauds de sortie : moins de combustible pour le même travail.', src: 'Exercices 27 à 31' },
      { ch: 4, t: 'Rankine : la centrale à vapeur', x: 'Pompe, chaudière, turbine, condenseur. Le travail de la pompe est petit car le liquide se comprime peu : w = v·Δp. Pour améliorer le rendement : surchauffer la vapeur (Rankine-Hirn), la resurchauffer entre deux turbines, ou soutirer un peu de vapeur pour réchauffer l’eau d’alimentation. La cogénération utilise aussi la chaleur rejetée.', src: 'Exercices 37 à 46' },
      { ch: 4, t: 'Les cycles inverses', x: 'Un réfrigérateur ou une pompe à chaleur fait tourner le cycle à l’envers : il reçoit du travail pour déplacer la chaleur du froid vers le chaud. On le juge par le COP : chaleur utile divisée par le travail reçu. Il peut dépasser 1.', src: 'Exercices 47, 48' },

      { ch: 5, t: 'L’équation de combustion', x: 'Pour un combustible CxHy brûlé complètement : C donne CO₂, H donne H₂O. Il faut x + y/4 moles d’O₂. L’air contient 21 % d’O₂ et 79 % de N₂ en volume : chaque mole d’O₂ arrive avec 3,76 moles de N₂, soit 4,76 moles d’air. Le N₂ traverse sans réagir et se retrouve dans les fumées.', src: 'Exercices 49 à 52 · Beriache, ch. 6' },
      { ch: 5, t: 'Rapport air / combustible et excès d’air', x: 'Le rapport stœchiométrique est la masse d’air juste suffisante par kg de combustible. En pratique on met un excès d’air, noté par un coefficient λ (1,15 ou 1,2 dans le recueil) : l’O₂ en trop se retrouve dans les fumées. Trop peu d’air : CO et imbrûlés. Trop d’air : la flamme refroidit et la chaleur part avec les fumées.', src: 'Exercices 49 à 55' },
      { ch: 5, t: 'Fumées, pouvoir calorifique et flamme', x: 'Fumées sèches : on enlève l’eau avant l’analyse, il reste CO₂, O₂ en excès et N₂. PCS : chaleur dégagée si l’eau des fumées se condense. PCI : l’eau reste vapeur, PCI < PCS. Température de flamme adiabatique : toute la chaleur de combustion chauffe les fumées, sans perte.', src: 'Exercices 53 à 57 · Beriache, ch. 6' },

      { ch: 6, t: 'Le rôle d’une tuyère', x: 'Une tuyère change la pression en vitesse, sans travail ni chaleur. Bilan : c = √(2·(h₀ − h)), ou c = √(2·cp·(T₀ − T)) pour un gaz parfait, si la vitesse d’entrée est négligeable. On en trouve dans les turbines, les turboréacteurs et les fusées.', src: 'Exercices 58 à 65' },
      { ch: 6, t: 'Convergente ou convergente-divergente', x: 'Dans une tuyère convergente, la vitesse ne peut pas dépasser la vitesse du son. Elle l’atteint au col quand la pression y tombe à la pression critique : p* = p₀·(2/(γ+1))^(γ/(γ−1)), soit 0,528·p₀ pour l’air. Pour aller plus vite et détendre plus bas, on ajoute une partie divergente après le col.', src: 'Exercices 58, 59, 63' },
      { ch: 6, t: 'Calculer les sections', x: 'Méthode : 1. Calcule l’état au col (p*, T* = T₀·2/(γ+1)). 2. Calcule l’état de sortie (détente isentropique jusqu’à la pression de sortie). 3. En chaque point, la vitesse c et le volume massique v = r·T/p. 4. Section : A = ṁ·v / c. Avec un rendement de tuyère, corrige la chute d’enthalpie : Δh réel = η·Δh idéal.', src: 'Exercices 58 à 65' }
    ],
    exemples: [
      { ch: 0, src: 'Exercice 3 du recueil', q: 'Cycle : 0,09 m³ de gaz à 0,7 bar sont comprimés jusqu’à 3,5 bar (p·vⁿ = cte), chauffés à volume constant jusqu’à 4 bar (v = 0,5 m³/kg), puis détendus selon p·v² = cte jusqu’à l’état initial. Masse, n et travail net ?', pas: ['La détente 3→1 suit p·V² = cte : V₃ = V₁·√(p₁/p₃) = 0,09·√(0,7/4) = 0,0376 m³.', 'L’isochore donne V₂ = V₃. Masse : m = V₃ / v₃ = 0,0376 / 0,5 = 0,0753 kg.', 'Exposant : n = ln(p₂/p₁) / ln(V₁/V₂) = ln 5 / ln 2,39 ≈ 1,85.', 'Compression 1→2 : W = (p₁V₁ − p₂V₂)/(n − 1) = (6 300 − 13 177)/0,847 ≈ −8 120 J (reçu par le gaz).', 'Isochore 2→3 : W = 0. Détente 3→1 (n = 2) : W = p₃V₃ − p₁V₁ = 15 060 − 6 300 ≈ 8 760 J (fourni).'], r: 'm ≈ 0,075 kg, n ≈ 1,85, travail net fourni ≈ 640 J par cycle.' },
      { ch: 1, src: 'Exercice 10 a du recueil', q: '1 kg d’éthane (cp = 2 100 J/kg·K, M = 30) est comprimé de 110 kPa et 25 °C jusqu’à 660 kPa selon p·v^1,3 = cte. Travail et chaleur ?', pas: ['r = 8 314 / 30 = 277 J/kg·K ; cv = cp − r = 1 823 J/kg·K ; γ = 1,15.', 'T₂ = T₁·(p₂/p₁)^((n−1)/n) = 298,15 × 6^0,231 ≈ 451 K.', 'Travail reçu : W = r·(T₂ − T₁)/(n − 1) = 277 × 152,7 / 0,3 ≈ 141 kJ.', 'ΔU = cv·(T₂ − T₁) = 1 823 × 152,7 ≈ 278 kJ.', 'Q = ΔU − W = 278 − 141 = +137 kJ. Positif : le gaz reçoit de la chaleur, car n = 1,3 est plus grand que γ = 1,15.'], r: 'W ≈ 141 kJ reçus et Q ≈ 137 kJ reçus. Fais la partie b (argon, γ = 1,67) : là, Q devient négatif.' },
      { ch: 2, src: 'Exercice 21 du recueil', q: 'Dans une turbine sans échange de chaleur, l’air passe de 680 kPa et 430 °C à 101 kPa et 150 °C. Variation d’entropie ? La détente est-elle réversible ?', pas: ['Températures en kelvins : T₁ = 703 K, T₂ = 423 K.', 'Δs = cp·ln(T₂/T₁) − r·ln(p₂/p₁) = 1,005 × ln(0,602) − 0,287 × ln(0,1485).', 'Δs = −0,510 + 0,547 = +0,037 kJ/kg·K.', 'Pas de chaleur échangée, et pourtant Δs > 0 : de l’entropie a été créée à l’intérieur.'], r: 'Δs ≈ +0,037 kJ/kg·K > 0 : la détente est irréversible.' },
      { ch: 2, src: 'Exercice 32 du recueil', q: 'Turbine de turboréacteur, rendement isentropique 0,96. Entrée 10 bar et 875 °C, la pression baisse de 2 bar. Température de sortie ? (air, γ = 1,4)', pas: ['Sortie à 8 bar. Détente idéale : T₂s = T₁·(p₂/p₁)^((γ−1)/γ) = 1 148 × 0,8^0,286 ≈ 1 077 K.', 'Chute idéale : 1 148 − 1 077 = 71 K.', 'Chute réelle : 0,96 × 71 = 68 K.', 'T₂ = 1 148 − 68 ≈ 1 080 K.'], r: 'T₂ ≈ 1 080 K, soit environ 807 °C.' },
      { ch: 4, src: 'Exercice 33 du recueil', q: 'Cycle Otto, r = 8. Début de compression : 0,1 MPa et 15 °C. Chaleur reçue : 1,8 MJ/kg. États et rendement ? (air : γ = 1,4, cv = 0,718 kJ/kg·K)', pas: ['1→2 isentropique : T₂ = 288 × 8^0,4 ≈ 662 K ; p₂ = 0,1 × 8^1,4 ≈ 1,84 MPa.', '2→3 isochore : T₃ = 662 + 1 800 / 0,718 ≈ 3 169 K ; p₃ = 1,84 × 3 169 / 662 ≈ 8,80 MPa.', '3→4 isentropique : T₄ = 3 169 / 8^0,4 ≈ 1 379 K ; p₄ = 8,80 / 8^1,4 ≈ 0,48 MPa.', 'Rendement : η = 1 − 1/8^0,4 ≈ 0,565. Vérification : 1 − cv(T₄ − T₁)/q = 1 − 0,718 × 1 091 / 1 800 ≈ 0,565.'], r: 'η ≈ 56,5 %. T max ≈ 3 170 K, p max ≈ 8,8 MPa.' },
      { ch: 4, src: 'Exercice 31 du recueil', q: 'Cycle Brayton à air : T max 760 °C, T min 20 °C, rapport des pressions 7. Rendements isentropiques : compression 0,85, détente 0,83. Rendement thermique et rapport des travaux ?', pas: ['Compression : T₂s = 293 × 7^0,286 ≈ 511 K ; réelle : T₂ = 293 + 218/0,85 ≈ 550 K.', 'Détente : T₄s = 1 033 / 7^0,286 ≈ 593 K ; réelle : T₄ = 1 033 − 0,83 × 441 ≈ 667 K.', 'Par kg (÷ cp) : travail du compresseur 256 K, de la turbine 366 K, chaleur reçue 1 033 − 550 = 484 K.', 'η = (366 − 256)/484 ≈ 0,226. Rapport des travaux = travail net / travail de la turbine = 110/366 ≈ 0,30.'], r: 'η ≈ 22,6 %, rapport des travaux ≈ 0,30. Le compresseur avale 70 % du travail de la turbine.' },
      { ch: 4, src: 'Exercice 38 du recueil', q: 'Rankine standard : chaudière 2 MPa (vapeur saturée), condenseur 10 kPa. Rendement ?', pas: ['Tables : à 2 MPa, h₁ = 2 799,5 kJ/kg, s₁ = 6,341 kJ/kg·K. À 10 kPa : h_f = 191,8 ; h_fg = 2 392,8 ; s_f = 0,649 ; s_fg = 7,501 ; v_f = 0,00101 m³/kg.', 'Détente isentropique : x₂ = (6,341 − 0,649)/7,501 ≈ 0,759 ; h₂ = 191,8 + 0,759 × 2 392,8 ≈ 2 007 kJ/kg.', 'Turbine : w_t = 2 799,5 − 2 007 ≈ 792 kJ/kg. Pompe : w_p = v·Δp = 0,00101 × 1 990 ≈ 2 kJ/kg.', 'Chaleur reçue : q = 2 799,5 − (191,8 + 2) ≈ 2 606 kJ/kg. η = (792 − 2)/2 606.'], r: 'η ≈ 30 %. Vérifie les valeurs avec la table de ton cours : un petit écart de table change le 3e chiffre.' },
      { ch: 5, src: 'Exercice 51 a du recueil', q: 'Essence assimilée à l’octane C₈H₁₈. Rapport stœchiométrique air / combustible (en masse) ?', pas: ['C₈H₁₈ + 12,5 O₂ → 8 CO₂ + 9 H₂O : il faut 8 + 18/4 = 12,5 mol d’O₂.', 'Air : 12,5 × 4,76 = 59,5 mol d’air par mol d’octane.', 'Masses : air 59,5 × 28,97 ≈ 1 724 g ; octane 8 × 12 + 18 × 1 = 114 g.'], r: 'A/C ≈ 15,1 kg d’air par kg d’essence. Avec λ = 1,2 : 18,1 kg.' },
      { ch: 6, src: 'Exercice 58 du recueil', q: 'Air à 860 kPa et 190 °C, tuyère convergente-divergente, sortie 1,03 bar, débit 2 kg/s, vitesse d’entrée négligeable. Sections au col et à la sortie ?', pas: ['Col : p* = 0,528 × 860 ≈ 454 kPa ; T* = 463 × 2/2,4 ≈ 386 K ; c* = √(γ·r·T*) ≈ 394 m/s ; v* = r·T*/p* ≈ 0,244 m³/kg.', 'A col = ṁ·v*/c* = 2 × 0,244 / 394 ≈ 12,4 cm².', 'Sortie : T = 463 × (103/860)^0,286 ≈ 253 K ; c = √(2 × 1 005 × 211) ≈ 651 m/s ; v = 0,287 × 253 / 103 ≈ 0,704 m³/kg.', 'A sortie = 2 × 0,704 / 651 ≈ 21,6 cm².'], r: 'Col ≈ 12,4 cm², sortie ≈ 21,6 cm². L’air sort à environ 650 m/s.' }
    ],
    formules: [['Gaz parfait (1 kg)', 'p · v = r · T, r = 8 314 / M', 'p\\, v = r\\, T, \\qquad r = \\dfrac{8\\,314}{M}'], ['Mayer', 'cp − cv = r, γ = cp / cv', 'c_p - c_v = r, \\qquad \\gamma = \\dfrac{c_p}{c_v}'], ['Polytropique', 'p · vⁿ = cte, W fourni = (p₁V₁ − p₂V₂)/(n − 1)', 'p\\, v^n = \\text{cte}, \\qquad W_{\\text{fourni}} = \\dfrac{p_1 V_1 - p_2 V_2}{n - 1}'], ['Premier principe, fermé', 'Q + W = ΔU (reçus positifs)', 'Q + W = \\Delta U'], ['Premier principe, ouvert', 'q + w = Δh + Δc²/2 + g·Δz', 'q + w = \\Delta h + \\dfrac{\\Delta c^2}{2} + g\\,\\Delta z'], ['Débit', 'ṁ = A · c / v', '\\dot{m} = \\dfrac{A\\, c}{v}'], ['Entropie, gaz parfait', 'Δs = cp·ln(T₂/T₁) − r·ln(p₂/p₁)', '\\Delta s = c_p \\ln\\dfrac{T_2}{T_1} - r \\ln\\dfrac{p_2}{p_1}'], ['Isentropique', 'T₂/T₁ = (p₂/p₁)^((γ−1)/γ)', '\\dfrac{T_2}{T_1} = \\left(\\dfrac{p_2}{p_1}\\right)^{\\frac{\\gamma - 1}{\\gamma}}'], ['Rendement de turbine', 'η = (h₁ − h₂) / (h₁ − h₂s)', '\\eta_s = \\dfrac{h_1 - h_2}{h_1 - h_{2s}}'], ['Vapeur humide', 'h = h_f + x · h_fg', 'h = h_f + x\\, h_{fg}'], ['Otto', 'η = 1 − 1 / r^(γ−1)', '\\eta = 1 - \\dfrac{1}{r^{\\gamma - 1}}'], ['Brayton', 'η = 1 − 1 / π^((γ−1)/γ)', '\\eta = 1 - \\dfrac{1}{\\pi^{(\\gamma - 1)/\\gamma}}'], ['Carnot', 'η = 1 − T_f / T_c', '\\eta = 1 - \\dfrac{T_f}{T_c}'], ['Air de combustion', '4,76 mol d’air par mol d’O₂', '1\\ \\mathrm{mol\\ O_2} \\;\\rightarrow\\; 4{,}76\\ \\text{mol d’air}'], ['Pression critique (air)', 'p* = 0,528 · p₀', 'p^* = 0{,}528\\, p_0'], ['Vitesse en tuyère', 'c = √(2 · cp · (T₀ − T))', 'c = \\sqrt{2\\, c_p\\, (T_0 - T)}']],
    retenir: ['Toujours les 7 étapes : système, entrée, sortie, transformation, diagramme, modèle du fluide, bilans.', 'Fermé : on suit U. Ouvert : on suit h.', 'Une convention de signe, et une seule, du début à la fin.', 'Isochore : W = 0. Isotherme : ΔU = 0. Adiabatique : Q = 0.', 'Détente adiabatique avec Δs > 0 : irréversible.', 'Réel = idéal corrigé par le rendement isentropique.', 'Vapeur : on lit les tables, pas p·v = r·T.', 'Otto : η ne dépend que de r. Brayton : que de π.', 'Combustion : 4,76 mol d’air par mol d’O₂.', 'Tuyère : au col, p* = 0,528·p₀ pour l’air, puis A = ṁ·v / c.'],
    retenirCh: [0, 0, 1, 1, 2, 2, 3, 4, 5, 6],
    quiz: [
      { ch: 0, q: 'Première étape de la méthode de ton professeur ?', c: ['Écrire le premier principe', 'Définir le système', 'Chercher dans la table'], r: 1, e: 'On délimite d’abord le système : sans lui, aucun bilan n’a de sens.' },
      { ch: 0, q: 'Loi p·vⁿ = cte avec n = 1 pour un gaz parfait ?', c: ['Isotherme', 'Adiabatique', 'Isobare'], r: 0, e: 'p·v = cte, donc T = cte.' },
      { ch: 1, q: 'Gaz parfait, transformation isotherme. Que vaut ΔU ?', c: ['Q', '0', 'W'], r: 1, e: 'U ne dépend que de T. T constant, donc ΔU = 0 et Q = −W.' },
      { ch: 1, q: 'Dans une vanne de laminage, quelle grandeur reste constante ?', c: ['La pression', 'L’enthalpie', 'La température'], r: 1, e: 'Pas de travail, pas de chaleur, vitesse presque identique : h₁ = h₂.' },
      { ch: 2, q: 'Turbine isolée, tu trouves Δs = +0,04 kJ/kg·K. Conclusion ?', c: ['Réversible', 'Irréversible', 'Impossible'], r: 1, e: 'Sans chaleur échangée, Δs > 0 signifie création d’entropie : irréversible.' },
      { ch: 2, q: 'Moteur entre 900 K et 300 K. Meilleur rendement possible ?', c: ['33 %', '67 %', '100 %'], r: 1, e: '1 − 300/900 = 0,67.' },
      { ch: 3, q: 'Titre x = 1 : de quoi s’agit-il ?', c: ['Liquide saturé', 'Vapeur saturée sèche', 'Vapeur surchauffée'], r: 1, e: 'x = 1 : 100 % de vapeur, sur la courbe de saturation.' },
      { ch: 3, q: 'Pour la vapeur d’eau, on obtient h et s…', c: ['avec p·v = r·T', 'dans les tables ou le diagramme (h,s)', 'avec cp·T'], r: 1, e: 'La vapeur proche de la saturation n’est pas un gaz parfait.' },
      { ch: 4, q: 'Cycle Otto, r = 8, air. Rendement idéal ?', c: ['44 %', '56,5 %', '87 %'], r: 1, e: '1 − 1/8^0,4 = 1 − 0,435 = 0,565.' },
      { ch: 4, q: 'Pourquoi le travail de la pompe d’un cycle de Rankine est-il petit ?', c: ['Le liquide se comprime très peu', 'La pompe est isotherme', 'La pression change peu'], r: 0, e: 'w = v·Δp et v d’un liquide vaut environ 0,001 m³/kg.' },
      { ch: 5, q: 'Combien de moles d’O₂ pour brûler 1 mol de CH₄ ?', c: ['1', '2', '4'], r: 1, e: 'x + y/4 = 1 + 4/4 = 2.' },
      { ch: 5, q: 'Trop d’excès d’air dans une chaudière…', c: ['améliore toujours le rendement', 'refroidit la flamme et emporte de la chaleur', 'crée du CO'], r: 1, e: 'L’air en trop est chauffé pour rien, puis part dans la cheminée.' },
      { ch: 6, q: 'Air : pression au col d’une tuyère qui atteint la vitesse du son ?', c: ['0,528 · p₀', '0,5 · p₀', 'p₀ / γ'], r: 0, e: '(2/2,4)^3,5 = 0,528.' },
      { ch: 6, q: 'Pour dépasser la vitesse du son, il faut une tuyère…', c: ['convergente', 'convergente-divergente', 'droite'], r: 1, e: 'Une convergente plafonne à la vitesse du son au col.' }
    ],
    cartes: [
      ['Les 7 étapes', 'Système, état d’entrée, état de sortie, transformation, diagramme, modèle du fluide, bilans.', 0],
      ['r d’un gaz', 'r = 8 314 / M en J/kg·K. Air : 287.', 0],
      ['Premier principe, ouvert', 'q + w = Δh + Δc²/2 + g·Δz pour 1 kg qui traverse.', 1],
      ['Polytropique, chaleur', 'Q = m·cv·(n − γ)/(n − 1)·ΔT.', 1],
      ['Δs gaz parfait', 'cp·ln(T₂/T₁) − r·ln(p₂/p₁).', 2],
      ['Rendement isentropique (turbine)', 'Chute réelle / chute idéale d’enthalpie.', 2],
      ['Titre x', 'Part de vapeur dans le mélange. h = h_f + x·h_fg.', 3],
      ['Rendement Otto', '1 − 1/r^(γ−1). r = 8 → 56,5 %.', 4],
      ['Rankine-Hirn', 'Rankine avec vapeur surchauffée : meilleur rendement et vapeur plus sèche en sortie de turbine.', 4],
      ['Air stœchiométrique', 'Air juste suffisant. 4,76 mol d’air par mol d’O₂.', 5],
      ['PCI et PCS', 'PCS : l’eau des fumées se condense. PCI : elle reste vapeur. PCI < PCS.', 5],
      ['Section de tuyère', 'A = ṁ·v / c en chaque point.', 6]
    ]
  },

  // ---------------- Informatique ----------------
  {
    id: 'cao', ue: 'info', n: 13, titre: 'Conception assistée par ordinateur', court: 'CAO', credits: 3, viz: null,
    resume: 'Dessiner une pièce en 3D sur ordinateur, puis en tirer le plan coté que l’atelier fabrique.',
    etapes: [
      { t: 'De l’esquisse au volume', x: 'Tout commence par une esquisse 2D sur un plan. On la transforme en volume par extrusion (on la tire en hauteur) ou par révolution (on la fait tourner autour d’un axe, pour un arbre ou une poulie).' },
      { t: 'Les contraintes', x: 'Une esquisse est complètement définie quand chaque trait est fixé : contraintes géométriques (parallèle, perpendiculaire, tangent) et cotes (longueurs, rayons). Une esquisse non définie bouge quand on modifie autre chose.' },
      { t: 'Le modèle paramétrique', x: 'Les cotes sont des paramètres. Change le diamètre d’un trou : tout le modèle se met à jour. L’ordre des opérations (l’arbre de construction) compte : un congé fait avant un perçage peut casser après une modification.' },
      { t: 'La mise en plan', x: 'On projette la pièce en vues : face, dessus, gauche. En projection européenne, utilisée chez nous, la vue de gauche se place à droite de la vue de face. On ajoute les cotes, les tolérances et le cartouche.' },
      { t: 'L’assemblage', x: 'On place les pièces les unes par rapport aux autres avec des liaisons (coïncidence, axe commun). On vérifie qu’elles ne se chevauchent pas : la détection d’interférences.' }
    ],
    formules: [['Échelle', 'cote sur le plan = cote réelle × échelle', '\\text{cote sur le plan} = \\text{cote réelle} \\times \\text{échelle}'], ['Tolérance', 'cote = nominale ± écart (ex. 20 ± 0,1)', '\\text{cote} = \\text{nominale} \\pm \\text{écart} \\quad (20 \\pm 0{,}1)']],
    retenir: ['Esquisse définie = esquisse stable.', 'Extrusion ou révolution.', 'Projection européenne : vue de gauche à droite.', 'Le plan coté est ce que l’atelier lit.'],
    quiz: [
      { q: 'Pour modéliser un arbre cylindrique, l’opération la plus directe est…', c: ['l’extrusion d’un carré', 'la révolution d’un profil', 'un congé'], r: 1, e: 'Un profil qui tourne autour de l’axe donne directement l’arbre.' },
      { q: 'En projection européenne, la vue de gauche se place…', c: ['à gauche de la vue de face', 'à droite de la vue de face', 'au-dessus'], r: 1, e: 'Méthode du premier dièdre : on voit la pièce depuis la gauche, et on dessine à droite.' },
      { q: 'Une esquisse « complètement définie »…', c: ['ne peut plus bouger sans changer une cote', 'est déjà en 3D', 'n’a pas de cotes'], r: 0, e: 'Chaque trait est fixé par une contrainte ou une cote.' }
    ],
    cartes: [['Extrusion', 'Donner une épaisseur à une esquisse 2D en la tirant perpendiculairement à son plan.'], ['Cartouche', 'Cadre du plan : titre, échelle, auteur, matériau, date.'], ['Interférence', 'Deux pièces d’un assemblage qui occupent le même volume.']]
  },
  {
    id: 'ia', ue: 'info', n: 14, titre: 'Initiation à l’intelligence artificielle', court: 'Initiation à l’IA', credits: 2, viz: null,
    resume: 'Apprendre à un programme à partir d’exemples au lieu de lui écrire toutes les règles. En métallurgie, on s’en sert pour prévoir une teneur ou détecter une panne.',
    etapes: [
      { t: 'Apprendre à partir d’exemples', x: 'Un modèle d’apprentissage reçoit des exemples (entrées et bonne réponse) et cherche la règle qui les relie. Exemple : à partir du débit, de l’acide et de la température, prévoir la récupération de cuivre.' },
      { t: 'Supervisé ou non', x: 'Supervisé : on donne la bonne réponse pour chaque exemple (régression pour un nombre, classification pour une catégorie). Non supervisé : pas de réponse, le modèle cherche des groupes dans les données.' },
      { t: 'Entraînement et test', x: 'On garde une partie des données de côté pour le test. Le modèle ne les voit jamais pendant l’apprentissage. Le score sur ces données dit s’il marchera sur des cas nouveaux.' },
      { t: 'Le surapprentissage', x: 'Un modèle trop complexe apprend par cœur le bruit des exemples. Excellent à l’entraînement, mauvais au test. Remèdes : plus de données, modèle plus simple, arrêter l’apprentissage plus tôt.' },
      { t: 'Les limites', x: 'Un modèle n’est pas meilleur que ses données. Des données d’une seule usine ou d’une seule saison donnent un modèle qui se trompe ailleurs. Et un modèle de langage peut écrire des choses fausses avec assurance : vérifie toujours.' }
    ],
    exemple: { q: 'Régression : teneur = 0,5 × (indice XRF) + 0,2. Indice mesuré 4,0. Teneur prévue ?', pas: ['Remplacer : 0,5 × 4,0 + 0,2.', '= 2,0 + 0,2.'], r: 'Teneur prévue : 2,2 %' },
    formules: [['Régression linéaire', 'ŷ = a · x + b', '\\hat{y} = a\\, x + b'], ['Erreur quadratique moyenne', 'EQM = (1/n) · Σ (yᵢ − ŷᵢ)²', '\\mathrm{EQM} = \\dfrac{1}{n} \\sum_{i=1}^{n} (y_i - \\hat{y}_i)^2']],
    retenir: ['Supervisé = exemples avec réponses.', 'Toujours tester sur des données jamais vues.', 'Surapprentissage : bon à l’entraînement, mauvais au test.', 'Un modèle vaut ce que valent ses données.'],
    quiz: [
      { q: 'Prévoir un nombre (une teneur) est un problème de…', c: ['classification', 'régression', 'regroupement'], r: 1, e: 'Sortie numérique continue : régression.' },
      { q: 'Un modèle à 99 % à l’entraînement et 60 % au test souffre de…', c: ['surapprentissage', 'sous-apprentissage'], r: 0, e: 'Il a appris par cœur au lieu de généraliser.' },
      { q: 'Pourquoi garder des données de test à part ?', c: ['Pour accélérer l’entraînement', 'Pour mesurer honnêtement le modèle sur du nouveau', 'Pour avoir plus d’exemples'], r: 1, e: 'Un test sur des données déjà vues surestime le modèle.' }
    ],
    cartes: [['Jeu de test', 'Données mises de côté pour évaluer le modèle à la fin.'], ['Surapprentissage', 'Le modèle colle au bruit des exemples et généralise mal.'], ['Classification', 'Prévoir une catégorie : minerai oxydé ou sulfuré, pompe saine ou en panne.']]
  },

  // ---------------- Sciences humaines ----------------
  {
    id: 'eco', ue: 'hum', n: 15, titre: 'Économie générale, finances et comptabilité', court: 'Économie et comptabilité', credits: 3, viz: null,
    resume: 'Un procédé techniquement beau ne sert à rien s’il perd de l’argent. Ce cours donne les outils pour savoir si un projet est rentable.',
    etapes: [
      { t: 'Le bilan', x: 'Une photo de l’entreprise à une date. À gauche, l’actif : ce qu’elle possède (machines, stocks, argent). À droite, le passif : d’où vient l’argent (capitaux propres, dettes). Toujours : actif = passif.' },
      { t: 'Le compte de résultat', x: 'Le film de l’année : produits (ventes) moins charges (achats, salaires, énergie, amortissements). Si les produits dépassent les charges, c’est un bénéfice.' },
      { t: 'Coûts fixes et variables', x: 'Coûts fixes : ne changent pas avec la production (loyer, salaires de base). Coûts variables : suivent la production (acide, électricité par tonne). Ensemble, ils font le coût total.' },
      { t: 'Le seuil de rentabilité', x: 'La quantité à partir de laquelle on ne perd plus d’argent : Q = CF / (P − CVu). Chaque unité vendue rapporte P − CVu (la marge) qui paie peu à peu les coûts fixes.' },
      { t: 'La valeur actuelle nette', x: 'Un dollar dans 5 ans vaut moins qu’un dollar aujourd’hui. On actualise : VAN = Σ Fₜ / (1 + i)ᵗ − I₀. Si la VAN est positive, le projet crée de la valeur au taux i.' }
    ],
    exemple: { q: 'Coûts fixes 120 000 $ par mois, prix 9 000 $/t, coût variable 6 000 $/t. Seuil de rentabilité ?', pas: ['Marge par tonne : 9 000 − 6 000 = 3 000 $.', 'Q = 120 000 / 3 000.'], r: 'Q = 40 t par mois' },
    formules: [['Bilan', 'Actif = Passif', '\\text{Actif} = \\text{Passif}'], ['Résultat', 'Produits − Charges', '\\text{Résultat} = \\text{Produits} - \\text{Charges}'], ['Seuil de rentabilité', 'Q = CF / (P − CVu)', 'Q = \\dfrac{CF}{P - CV_u}'], ['Amortissement linéaire', '(Valeur − Valeur résiduelle) / Durée', 'A = \\dfrac{\\text{Valeur} - \\text{Valeur résiduelle}}{\\text{Durée}}'], ['VAN', 'Σ Fₜ / (1 + i)ᵗ − I₀', '\\mathrm{VAN} = \\sum_{t=1}^{n} \\dfrac{F_t}{(1 + i)^t} - I_0']],
    retenir: ['Bilan = photo, résultat = film.', 'Actif = passif, toujours.', 'Seuil : la marge paie les coûts fixes.', 'VAN > 0 : le projet crée de la valeur.'],
    quiz: [
      { q: 'L’électricité consommée par tonne produite est un coût…', c: ['fixe', 'variable'], r: 1, e: 'Elle augmente avec la production.' },
      { q: 'Une VAN négative signifie…', c: ['le projet crée de la valeur', 'le projet rapporte moins que le taux exigé'], r: 1, e: 'Au taux i, les flux futurs ne remboursent pas l’investissement.' },
      { q: 'Machine de 50 000 $, valeur résiduelle 10 000 $, 5 ans. Amortissement annuel linéaire ?', c: ['8 000 $', '10 000 $', '12 000 $'], r: 0, e: '(50 000 − 10 000) / 5 = 8 000 $.' }
    ],
    cartes: [['Amortissement', 'Répartition du coût d’une machine sur ses années d’utilisation.'], ['Marge sur coût variable', 'Prix − coût variable unitaire. Ce que chaque unité apporte pour payer les coûts fixes.'], ['Actualisation', 'Ramener un montant futur à sa valeur d’aujourd’hui.']]
  },

  // ---------------- Mathématiques appliquées ----------------
  {
    id: 'stats', ue: 'math', n: 16, titre: 'Statistiques et probabilités', credits: 2, viz: 'gauss',
    resume: 'Les mesures varient toujours un peu. Les statistiques disent ce qui est normal, ce qui est rare, et quand croire un résultat.',
    etapes: [
      { t: 'Moyenne et écart-type', x: 'La moyenne x̄ dit où se trouvent les valeurs. L’écart-type s dit à quel point elles s’éloignent de la moyenne. Pour un échantillon, on divise par n − 1.' },
      { t: 'La loi normale', x: 'Beaucoup de mesures suivent une courbe en cloche. Environ 68 % des valeurs sont à moins d’un écart-type de la moyenne, 95 % à moins de deux, 99,7 % à moins de trois. Fais varier la courbe à côté.' },
      { t: 'La cote z', x: 'z = (x − μ) / σ dit à combien d’écarts-types une valeur se trouve de la moyenne. |z| > 3 : valeur très rare, à vérifier (erreur de mesure, ou vrai problème).' },
      { t: 'Les probabilités de base', x: 'P(A ou B) = P(A) + P(B) − P(A et B). Si A et B sont indépendants : P(A et B) = P(A) × P(B). Deux pompes indépendantes en panne à 5 % : les deux à la fois, 0,25 %.' },
      { t: 'Échantillon et population', x: 'On mesure un échantillon pour connaître une population (tout un tas de minerai). Plus l’échantillon est grand et pris au hasard, plus la moyenne mesurée est proche de la vraie.' }
    ],
    exemple: { q: 'Teneur moyenne 2,0 % Cu, écart-type 0,1 %. Une analyse donne 2,35 %. Est-ce rare ?', pas: ['z = (2,35 − 2,0) / 0,1.', 'z = 3,5.', '|z| > 3 : moins de 0,3 % des cas.'], r: 'Très rare : refaire l’analyse avant de conclure' },
    formules: [['Moyenne', 'x̄ = (1/n) · Σ xᵢ', '\\bar{x} = \\dfrac{1}{n} \\sum_{i=1}^{n} x_i'], ['Écart-type (échantillon)', 's = √[ Σ (xᵢ − x̄)² / (n − 1) ]', 's = \\sqrt{\\dfrac{\\sum (x_i - \\bar{x})^2}{n - 1}}'], ['Cote z', 'z = (x − μ) / σ', 'z = \\dfrac{x - \\mu}{\\sigma}'], ['Union', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', 'P(A \\cup B) = P(A) + P(B) - P(A \\cap B)']],
    retenir: ['68 – 95 – 99,7 % à 1, 2, 3 écarts-types.', '|z| > 3 : à vérifier.', 'Indépendants : on multiplie.', 'Échantillon : n − 1.'],
    quiz: [
      { q: 'Loi normale : part des valeurs entre μ − 2σ et μ + 2σ ?', c: ['68 %', '95 %', '99,7 %'], r: 1, e: 'Règle 68 – 95 – 99,7.' },
      { q: 'Deux événements indépendants de probabilité 0,1. Les deux ensemble ?', c: ['0,2', '0,01', '0,1'], r: 1, e: '0,1 × 0,1 = 0,01.' },
      { q: 'μ = 50, σ = 5, x = 60. z = ?', c: ['1', '2', '10'], r: 1, e: '(60 − 50) / 5 = 2.' }
    ],
    cartes: [['Écart-type', 'Mesure de la dispersion autour de la moyenne.'], ['Indépendance', 'Le fait que A arrive ne change pas la probabilité de B.'], ['Cote z', 'Distance à la moyenne, comptée en écarts-types.']]
  },

  // ---------------- Stage ----------------
  {
    id: 'stage', ue: 'stage', n: 17, titre: 'Stage d’imprégnation', credits: 1, viz: null,
    resume: 'Voir une vraie usine et relier ce qu’on y voit aux cours. Le rapport prouve que tu as compris, pas que tu as recopié.',
    etapes: [
      { t: 'Avant d’arriver', x: 'Relis le schéma général d’un concentrateur et d’une usine hydrométallurgique. Prépare dix questions. Sur place, tu sauras quoi regarder et quoi demander.' },
      { t: 'La sécurité d’abord', x: 'Équipements de protection individuelle : casque, lunettes, chaussures de sécurité, gilet, protection auditive. Ne touche à aucune vanne ni aucun bouton. Respecte les consignes de consignation (cadenas sur les machines arrêtées).' },
      { t: 'Ce qu’il faut observer', x: 'Pour chaque section : ce qui entre, ce qui sort, les débits et teneurs affichés, les réactifs, les équipements (broyeur, cellules de flottation, épaississeur, cuves, cellules d’électrolyse), les points de prélèvement.' },
      { t: 'Le carnet de stage', x: 'Chaque jour : date, section visitée, schéma à main levée, chiffres relevés, une chose comprise, une question. Ce carnet fait la moitié du rapport.' },
      { t: 'Le rapport', x: 'Introduction (entreprise, objectifs), description du procédé avec schéma, un bilan matière d’une section, une observation critique avec une proposition, conclusion. Cite tes sources. Montre les chiffres que tu as relevés.' }
    ],
    formules: [['Bilan d’une section', 'Σ débits × teneurs (entrée) = Σ débits × teneurs (sortie)', '\\sum_{\\text{entrée}} \\dot{m}_i\\, x_i = \\sum_{\\text{sortie}} \\dot{m}_j\\, x_j']],
    retenir: ['Préparer ses questions avant.', 'Sécurité : EPI, ne rien manipuler.', 'Carnet quotidien.', 'Un bilan matière dans le rapport.'],
    quiz: [
      { q: 'Avant d’intervenir sur une machine, on la…', c: ['consigne (arrêt et cadenas)', 'ralentit', 'nettoie'], r: 0, e: 'La consignation empêche un redémarrage pendant l’intervention.' },
      { q: 'Dans un rapport de stage, un bilan matière sert à…', c: ['décorer', 'montrer que tu comprends les flux de la section', 'remplacer la conclusion'], r: 1, e: 'C’est la preuve chiffrée de ta compréhension.' }
    ],
    cartes: [['EPI', 'Équipements de protection individuelle : casque, lunettes, chaussures, gilet, bouchons d’oreilles.'], ['Consignation', 'Mise à l’arrêt sûr d’une machine, verrouillée par cadenas.'], ['Point de prélèvement', 'Endroit où l’on prend un échantillon pour analyse.']]
  }
];
