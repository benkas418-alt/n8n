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
    formules: [['Équivalence (1 pour 1)', 'Ca · Va = Cb · Vb'], ['pH', 'pH = −log [H₃O⁺]'], ['Beer-Lambert', 'A = ε · l · c'], ['Écart-type relatif', 'CV = s / x̄ × 100']],
    retenir: ['Équivalence = quantités de matière égales.', 'Acide fort + base forte : saut de pH autour de 7.', 'A = ε·l·c : l’absorbance est proportionnelle à la concentration.', 'Fidèle ≠ juste.'],
    quiz: [
      { q: 'Pour HCl dosé par NaOH, le pH à l’équivalence vaut…', c: ['environ 3', 'environ 7', 'environ 11'], r: 1, e: 'Acide fort et base forte donnent une solution neutre (NaCl dans l’eau).' },
      { q: 'Si la concentration double, l’absorbance…', c: ['double', 'reste la même', 'est divisée par deux'], r: 0, e: 'A = ε·l·c : A est proportionnelle à c.' },
      { q: 'Des mesures très proches entre elles mais loin de la vraie valeur sont…', c: ['justes et fidèles', 'fidèles mais pas justes', 'justes mais pas fidèles'], r: 1, e: 'Proches entre elles = fidèles. Loin de la vraie valeur = pas justes.' }
    ],
    cartes: [['Équivalence', 'Point où le réactif ajouté a réagi exactement avec toute l’espèce dosée.'], ['Étalonnage', 'Mesurer des échantillons connus pour tracer la relation signal-concentration.'], ['ppm', 'Partie par million : 1 mg par kg, ou environ 1 mg par litre d’eau.']]
  },
  {
    id: 'chimphys', ue: 'chi', n: 2, titre: 'Chimie physique et cinétique', credits: 5, viz: 'cinetique',
    resume: 'Pourquoi une réaction va vite ou lentement, et comment la chaleur l’accélère. C’est la base du réglage des fours et des cuves de lixiviation.',
    etapes: [
      { t: 'La vitesse de réaction', x: 'La vitesse est la quantité de réactif qui disparaît par unité de temps. Elle dépend de la concentration, de la température, de la surface de contact et des catalyseurs. Un minerai broyé fin réagit plus vite : plus de surface.' },
      { t: 'L’ordre de réaction', x: 'Pour une réaction d’ordre 1, la vitesse est proportionnelle à la concentration : v = k·C. La concentration diminue alors de façon exponentielle : C = C₀·e^(−kt).' },
      { t: 'La demi-vie', x: 'Pour l’ordre 1, le temps pour perdre la moitié du réactif est toujours le même : t½ = ln 2 / k. Après deux demi-vies il reste un quart, après trois un huitième.' },
      { t: 'La température : Arrhenius', x: 'k = A·e^(−Ea/RT). Ea est l’énergie d’activation : la marche à franchir. Plus T est haute, plus de molécules la franchissent. Près de la température ambiante, +10 °C double souvent la vitesse. Fais varier T à côté.' },
      { t: 'Équilibre et vitesse', x: 'La thermodynamique dit si une réaction est possible (ΔG < 0). La cinétique dit si elle est rapide. Une réaction peut être possible et pourtant très lente : le diamant devient graphite, mais sur des millions d’années.' }
    ],
    exemple: { q: 'Une réaction d’ordre 1 a k = 0,0231 min⁻¹. Demi-vie ?', pas: ['t½ = ln 2 / k.', 't½ = 0,693 / 0,0231.'], r: 't½ ≈ 30 min' },
    formules: [['Ordre 1', 'C = C₀ · e^(−k·t)'], ['Demi-vie (ordre 1)', 't½ = ln 2 / k'], ['Arrhenius', 'k = A · e^(−Ea / R·T)'], ['Deux températures', 'ln(k₂/k₁) = (Ea/R)(1/T₁ − 1/T₂)']],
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
    formules: [['Faraday', 'm = M · I · t / (n · F)'], ['Nernst (25 °C)', 'E = E° − (0,0592 / n) · log Q'], ['Constante de Faraday', 'F = 96 485 C/mol']],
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
    formules: [['Bilan matière', 'Entrée = Sortie + Accumulation'], ['Bilan sur un composant', 'Σ (débit × teneur) entrée = Σ (débit × teneur) sortie']],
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
    formules: [['CC', 'a = 4R / √3'], ['CFC', 'a = 2√2 · R'], ['Distance interréticulaire', 'd = a / √(h² + k² + l²)'], ['Bragg', 'n · λ = 2 · d · sin θ'], ['Masse volumique', 'ρ = n · M / (N_A · a³)']],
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
    formules: [['Règle des phases (P fixée)', 'V = C − P + 1'], ['Règle des leviers', 'w_α = (C_β − C₀) / (C_β − C_α)'], ['Perlite (hypoeutectoïde)', 'w_P = (C₀ − 0,022) / (0,77 − 0,022)']],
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
    formules: [['Récupération (deux produits)', 'R = c·(f − t) / [f·(c − t)] × 100'], ['Rapport de concentration', 'K = (c − t) / (f − t)']],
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
    formules: [['Newton', 'τ = η · γ̇'], ['Bingham', 'τ = τ₀ + ηp · γ̇'], ['Loi puissance', 'τ = K · γ̇ⁿ'], ['Viscosité apparente', 'η_app = τ / γ̇']],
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
    formules: [['Hydrostatique', 'p = p₀ + ρ · g · h'], ['Débit', 'Q = S · V'], ['Bernoulli', 'p + ½ρV² + ρgz = cte'], ['Reynolds', 'Re = ρ · V · D / μ'], ['Darcy-Weisbach', 'Δp = f · (L/D) · ρV²/2']],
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
    formules: [['Contrainte', 'σ = F / S₀'], ['Hooke', 'σ = E · ε'], ['Condition de résistance', 'σ ≤ Re / s'], ['Flexion', 'σ = M · y / I'], ['Rectangle', 'I = b · h³ / 12']],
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
    formules: [['Puissance', 'P = C · ω'], ['Vitesse angulaire', 'ω = 2π · N / 60'], ['Engrenages', 'i = N₁ / N₂ = Z₂ / Z₁'], ['Rendement', 'η = P_s / P_e']],
    retenir: ['P = C·ω : vitesse contre couple.', 'i = Z₂ / Z₁.', 'Les rendements se multiplient.', 'ω en rad/s, pas en tr/min.'],
    quiz: [
      { q: 'Pignon 20 dents, roue 60 dents. Rapport de réduction ?', c: ['1/3', '3', '40'], r: 1, e: 'i = Z₂ / Z₁ = 60 / 20 = 3.' },
      { q: 'À puissance égale, si la vitesse baisse, le couple…', c: ['baisse', 'augmente', 'ne change pas'], r: 1, e: 'P = C·ω : ω baisse, C augmente.' },
      { q: 'Deux étages de rendement 0,9. Rendement total ?', c: ['0,9', '0,81', '1,8'], r: 1, e: '0,9 × 0,9 = 0,81.' }
    ],
    cartes: [['Couple', 'Effet de rotation d’une force : force × bras de levier. En N·m.'], ['Réducteur', 'Mécanisme qui baisse la vitesse et augmente le couple.'], ['Roulement', 'Organe qui guide un arbre en rotation avec peu de frottement.']]
  },
  {
    id: 'thermo', ue: 'fdt', n: 12, titre: 'Thermodynamique appliquée', credits: 4, viz: 'pv',
    resume: 'Compter l’énergie qui entre et sort d’un système, en chaleur et en travail. Elle explique les fours, les chaudières, les compresseurs.',
    etapes: [
      { t: 'Système et état', x: 'Le système est ce que tu étudies, par exemple le gaz dans un cylindre. Son état : pression P, volume V, température T. Pour un gaz parfait : P·V = n·R·T.' },
      { t: 'Le travail', x: 'Quand le gaz pousse le piston, il fournit un travail. Sur un diagramme P-V, ce travail est l’aire sous la courbe. Regarde l’aire grandir à côté.' },
      { t: 'Le premier principe', x: 'ΔU = Q + W : l’énergie reçue en chaleur et en travail change l’énergie interne. Rien ne se crée, rien ne se perd.' },
      { t: 'Les transformations types', x: 'Isochore : V constant, W = 0. Isobare : P constante. Isotherme : T constante, ΔU = 0 pour un gaz parfait. Adiabatique : Q = 0, P·V^γ constant.' },
      { t: 'La combustion', x: 'Brûler un combustible libère sa chaleur de combustion. Il faut assez d’air : l’air contient environ 21 % d’oxygène en volume. On ajoute un excès d’air pour brûler tout, mais trop d’air refroidit la flamme.' },
      { t: 'Le rendement de Carnot', x: 'Aucun moteur ne change toute la chaleur en travail. Le meilleur rendement possible entre T_c et T_f (en kelvins) : η = 1 − T_f / T_c.' }
    ],
    exemple: { q: '1 mol de gaz parfait à 300 K passe de 1 L à 3 L à température constante. Travail fourni ?', pas: ['Isotherme : W fourni = n·R·T·ln(V₂/V₁).', 'W = 1 × 8,314 × 300 × ln 3.', 'ln 3 ≈ 1,099.'], r: 'W ≈ 2 740 J' },
    formules: [['Gaz parfait', 'P · V = n · R · T'], ['Premier principe', 'ΔU = Q + W'], ['Isotherme (travail fourni)', 'W = n·R·T·ln(V₂ / V₁)'], ['Adiabatique', 'P · V^γ = cte'], ['Carnot', 'η = 1 − T_f / T_c']],
    retenir: ['Travail = aire sous la courbe P-V.', 'Isochore : W = 0. Isotherme : ΔU = 0. Adiabatique : Q = 0.', 'Températures en kelvins.', 'Carnot = limite haute du rendement.'],
    quiz: [
      { q: 'Transformation isochore : travail échangé ?', c: ['n·R·T', '0', 'P·V'], r: 1, e: 'Le volume ne change pas : pas de travail.' },
      { q: 'Moteur entre 600 K et 300 K. Rendement de Carnot ?', c: ['25 %', '50 %', '100 %'], r: 1, e: '1 − 300/600 = 0,5.' },
      { q: 'Gaz parfait, isotherme : quelle grandeur est nulle ?', c: ['ΔU', 'Q', 'W'], r: 0, e: 'U ne dépend que de T.' }
    ],
    cartes: [['Énergie interne U', 'Énergie stockée dans le système. Pour un gaz parfait, dépend seulement de T.'], ['Excès d’air', 'Air ajouté au-delà de la quantité exacte pour brûler tout le combustible.'], ['γ (gamma)', 'Cp / Cv. Air ≈ 1,4.']]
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
    formules: [['Échelle', 'cote sur le plan = cote réelle × échelle'], ['Tolérance', 'cote = nominale ± écart (ex. 20 ± 0,1)']],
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
    formules: [['Régression linéaire', 'ŷ = a · x + b'], ['Erreur quadratique moyenne', 'EQM = (1/n) · Σ (yᵢ − ŷᵢ)²']],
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
    formules: [['Bilan', 'Actif = Passif'], ['Résultat', 'Produits − Charges'], ['Seuil de rentabilité', 'Q = CF / (P − CVu)'], ['Amortissement linéaire', '(Valeur − Valeur résiduelle) / Durée'], ['VAN', 'Σ Fₜ / (1 + i)ᵗ − I₀']],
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
    formules: [['Moyenne', 'x̄ = (1/n) · Σ xᵢ'], ['Écart-type (échantillon)', 's = √[ Σ (xᵢ − x̄)² / (n − 1) ]'], ['Cote z', 'z = (x − μ) / σ'], ['Union', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)']],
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
    formules: [['Bilan d’une section', 'Σ débits × teneurs (entrée) = Σ débits × teneurs (sortie)']],
    retenir: ['Préparer ses questions avant.', 'Sécurité : EPI, ne rien manipuler.', 'Carnet quotidien.', 'Un bilan matière dans le rapport.'],
    quiz: [
      { q: 'Avant d’intervenir sur une machine, on la…', c: ['consigne (arrêt et cadenas)', 'ralentit', 'nettoie'], r: 0, e: 'La consignation empêche un redémarrage pendant l’intervention.' },
      { q: 'Dans un rapport de stage, un bilan matière sert à…', c: ['décorer', 'montrer que tu comprends les flux de la section', 'remplacer la conclusion'], r: 1, e: 'C’est la preuve chiffrée de ta compréhension.' }
    ],
    cartes: [['EPI', 'Équipements de protection individuelle : casque, lunettes, chaussures, gilet, bouchons d’oreilles.'], ['Consignation', 'Mise à l’arrêt sûr d’une machine, verrouillée par cadenas.'], ['Point de prélèvement', 'Endroit où l’on prend un échantillon pour analyse.']]
  }
];
