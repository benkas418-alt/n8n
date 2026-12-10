// Contenu des leçons. Chaque leçon : résumé, étapes, formules, à retenir, quiz, cartes.
// Les valeurs numériques sont des valeurs de manuel (diagramme Fe-C simplifié, sans la zone delta).
window.FORGE_COURSES = [
  {
    id: 'cristallo',
    titre: 'Cristallographie',
    niveau: 'Bac 2',
    couleur: '#5fb3ff',
    resume: "Un métal est un empilement d'atomes rangés comme des oranges sur un étal. La façon de les ranger (la maille) décide de sa densité, de sa ductilité et de ce que deviennent ses propriétés quand on le chauffe.",
    viz: 'crystal',
    etapes: [
      { t: 'Le réseau et la maille', x: "Un cristal répète le même petit motif dans les trois directions. Ce petit bloc qui se répète s'appelle la maille. Si tu connais la maille, tu connais tout le cristal." },
      { t: 'Les trois mailles des métaux', x: "Presque tous les métaux usuels prennent l'une de ces trois formes : cubique centrée (CC), cubique à faces centrées (CFC) et hexagonale compacte (HC). Fais tourner les modèles à côté : regarde où sont les atomes." },
      { t: 'Compter les atomes par maille', x: "Un atome au coin est partagé entre 8 mailles : il compte pour 1/8. Un atome sur une face est partagé entre 2 mailles : il compte pour 1/2. Un atome au centre compte pour 1. CC : 8×1/8 + 1 = 2. CFC : 8×1/8 + 6×1/2 = 4." },
      { t: 'La compacité', x: "La compacité est la part du volume de la maille occupée par les atomes. CC : 0,68. CFC et HC : 0,74, le maximum possible avec des sphères égales. Plus c'est compact, plus les plans glissent facilement : le CFC (cuivre, aluminium) est très ductile." },
      { t: "Lien avec l'acier", x: "Le fer change de maille avec la température : CC (fer α) sous 912 °C, CFC (fer γ, austénite) entre 912 et 1394 °C. Le CFC a de plus grands trous entre les atomes : il dissout beaucoup plus de carbone. C'est la base des traitements thermiques des aciers." },
      { t: 'Indices de Miller', x: "Pour nommer un plan : prends ses intersections avec les axes (en multiples de a), prends les inverses, multiplie pour avoir des entiers. Un plan qui coupe x à 1 et qui est parallèle à y et z : intersections (1, ∞, ∞), inverses (1, 0, 0), donc plan (100)." }
    ],
    formules: [
      ['CC : relation arête / rayon', 'a = 4R / √3'],
      ['CFC : relation arête / rayon', 'a = 2√2 · R'],
      ['Masse volumique', 'ρ = n · M / (N_A · a³)'],
      ['Compacité', 'C = n · (4/3)πR³ / a³']
    ],
    retenir: [
      'CC : 2 atomes, coordinence 8, compacité 0,68 (Fe α, Cr, W).',
      'CFC : 4 atomes, coordinence 12, compacité 0,74 (Cu, Al, Ni, Fe γ).',
      'HC : 6 atomes par prisme, coordinence 12, compacité 0,74 (Zn, Mg, Co, Ti α).',
      'Le fer passe de CC à CFC à 912 °C : c’est pour cela que la trempe marche.'
    ],
    quiz: [
      { q: 'Combien d’atomes compte une maille CFC ?', c: ['2', '4', '6', '8'], r: 1, e: '8 coins × 1/8 + 6 faces × 1/2 = 1 + 3 = 4.' },
      { q: 'Quelle maille a la compacité la plus faible ?', c: ['CC', 'CFC', 'HC'], r: 0, e: 'CC = 0,68 ; CFC et HC = 0,74.' },
      { q: 'Le cuivre extrait au Katanga cristallise en…', c: ['CC', 'CFC', 'HC'], r: 1, e: 'Le cuivre est CFC, ce qui explique sa grande ductilité (fils électriques).' },
      { q: 'Dans une maille CC, la relation entre a et R est…', c: ['a = 2R', 'a = 2√2·R', 'a = 4R/√3'], r: 2, e: 'En CC, les atomes se touchent le long de la grande diagonale : a√3 = 4R.' },
      { q: 'Un plan coupe x en 1, y en 1, et est parallèle à z. Ses indices sont…', c: ['(110)', '(100)', '(111)', '(001)'], r: 0, e: 'Intersections (1, 1, ∞) → inverses (1, 1, 0).' }
    ],
    cartes: [
      ['Coordinence', 'Nombre de plus proches voisins d’un atome. CC : 8. CFC et HC : 12.'],
      ['Allotropie', 'Un même élément peut avoir plusieurs mailles selon la température. Exemple : fer α (CC) ↔ fer γ (CFC) à 912 °C.'],
      ['Maille élémentaire', 'Plus petit volume qui, répété dans l’espace, reconstruit tout le cristal.']
    ]
  },
  {
    id: 'fec',
    titre: 'Diagramme Fer-Carbone',
    niveau: 'Bac 2 – Bac 3',
    couleur: '#ff8a3d',
    resume: "Le diagramme fer-carbone est la carte de l'acier. Avec deux nombres, le taux de carbone et la température, il te dit quelles phases sont présentes et en quelle quantité.",
    viz: 'fec',
    etapes: [
      { t: 'Lire la carte', x: "En horizontal : le pourcentage de carbone (en masse). En vertical : la température. Chaque zone est une phase ou un mélange de phases. Déplace le point sur le diagramme à côté : le nom de la zone s’affiche." },
      { t: 'Les phases', x: "Ferrite (α) : fer CC, presque pas de carbone (0,022 % au maximum), tendre. Austénite (γ) : fer CFC, jusqu’à 2,11 % de carbone, existe à chaud. Cémentite (Fe₃C) : 6,67 % de carbone, très dure et fragile." },
      { t: 'Le point eutectoïde', x: "À 727 °C et 0,77 % C, l’austénite se transforme d’un coup en perlite : des lamelles alternées de ferrite et de cémentite. Un acier à 0,77 % C est dit eutectoïde." },
      { t: 'Aciers et fontes', x: "Moins de 2,11 % C : acier. Plus de 2,11 % C : fonte. Sous 0,77 % C : acier hypoeutectoïde (ferrite + perlite). Entre 0,77 et 2,11 % : hypereutectoïde (perlite + cémentite)." },
      { t: 'Le point eutectique', x: "À 1147 °C et 4,3 % C, le liquide se transforme d’un coup en lédéburite (austénite + cémentite). C’est le point le plus bas où le mélange est encore liquide : les fontes coulent bien." },
      { t: 'La règle des leviers', x: "Dans une zone à deux phases, trace une horizontale à ta température. Elle coupe les deux bords de la zone. La quantité d’une phase est proportionnelle à la longueur du segment opposé. Exemple : acier à 0,4 % C juste sous 727 °C : perlite = (0,4 − 0,022) / (0,77 − 0,022) ≈ 51 %." }
    ],
    formules: [
      ['Règle des leviers (phase α)', 'w_α = (C_β − C₀) / (C_β − C_α)'],
      ['Perlite dans un acier hypoeutectoïde', 'w_P = (C₀ − 0,022) / (0,77 − 0,022)'],
      ['Ferrite totale sous 727 °C', 'w_α = (6,67 − C₀) / (6,67 − 0,022)']
    ],
    retenir: [
      'Eutectoïde : 727 °C, 0,77 % C → perlite.',
      'Eutectique : 1147 °C, 4,3 % C → lédéburite.',
      'Limite acier / fonte : 2,11 % C.',
      'Ferrite : CC, tendre. Austénite : CFC, à chaud. Cémentite : dure, fragile.'
    ],
    quiz: [
      { q: 'À quelle température a lieu la réaction eutectoïde ?', c: ['912 °C', '727 °C', '1147 °C', '1538 °C'], r: 1, e: 'L’austénite à 0,77 % C donne la perlite à 727 °C.' },
      { q: 'Un alliage Fe-C à 3 % C est…', c: ['un acier hypoeutectoïde', 'un acier hypereutectoïde', 'une fonte'], r: 2, e: 'Au-delà de 2,11 % C, c’est une fonte.' },
      { q: 'La perlite est faite de…', c: ['ferrite + austénite', 'ferrite + cémentite', 'austénite + cémentite'], r: 1, e: 'Des lamelles alternées de ferrite α et de cémentite Fe₃C.' },
      { q: 'Acier à 0,77 % C refroidi lentement sous 727 °C : structure ?', c: ['100 % perlite', '50 % ferrite, 50 % perlite', '100 % ferrite'], r: 0, e: 'C’est la composition eutectoïde : toute l’austénite devient perlite.' },
      { q: 'Quelle phase dissout le plus de carbone ?', c: ['Ferrite', 'Austénite'], r: 1, e: 'L’austénite (CFC) a de plus grands sites interstitiels : jusqu’à 2,11 % C.' }
    ],
    cartes: [
      ['Perlite', 'Mélange lamellaire ferrite + cémentite formé à 727 °C à partir d’austénite à 0,77 % C.'],
      ['Lédéburite', 'Mélange austénite + cémentite formé à 1147 °C à partir du liquide à 4,3 % C.'],
      ['Phase proeutectoïde', 'Phase qui se forme avant la réaction eutectoïde : ferrite (si C < 0,77 %) ou cémentite (si C > 0,77 %).']
    ]
  },
  {
    id: 'traction',
    titre: 'Essai de traction',
    niveau: 'Bac 2',
    couleur: '#7ee0a1',
    resume: "On tire sur une éprouvette jusqu'à la casser et on note la force et l'allongement. La courbe obtenue donne les nombres qu'un ingénieur utilise pour dimensionner une pièce.",
    viz: 'traction',
    etapes: [
      { t: 'Contrainte et déformation', x: "La contrainte σ est la force divisée par la section : σ = F / S₀ (en MPa = N/mm²). La déformation ε est l’allongement divisé par la longueur de départ : ε = ΔL / L₀. On divise pour que le résultat ne dépende pas de la taille de l’éprouvette." },
      { t: 'Le domaine élastique', x: "Au début, la courbe est une droite : si tu lâches, l’éprouvette revient à sa longueur. La pente est le module d’Young E : σ = E · ε. Acier : environ 210 GPa. Cuivre : environ 120 GPa. Aluminium : environ 70 GPa." },
      { t: 'La limite d’élasticité Re', x: "Au-delà de Re, la déformation devient permanente : des plans d’atomes glissent les uns sur les autres (les dislocations bougent). Une pièce de machine doit travailler sous Re, avec un coefficient de sécurité." },
      { t: 'La résistance maximale Rm', x: "La contrainte monte jusqu’à Rm, le sommet de la courbe. Ensuite l’éprouvette se rétrécit en un point : c’est la striction. La force baisse, puis l’éprouvette casse." },
      { t: 'L’allongement à la rupture A %', x: "A % = allongement permanent après rupture / L₀ × 100. Un grand A % veut dire un métal ductile, qui prévient avant de casser. Un petit A % veut dire un métal fragile." }
    ],
    formules: [
      ['Contrainte nominale', 'σ = F / S₀'],
      ['Déformation', 'ε = ΔL / L₀'],
      ['Loi de Hooke', 'σ = E · ε'],
      ['Allongement à la rupture', 'A % = (L_u − L₀) / L₀ × 100']
    ],
    retenir: [
      'Domaine élastique : réversible, pente = E.',
      'Re : début de la déformation permanente.',
      'Rm : contrainte maximale, début de la striction.',
      'A % grand = ductile ; A % petit = fragile.'
    ],
    quiz: [
      { q: 'Une éprouvette de section 50 mm² supporte 20 kN. Contrainte ?', c: ['40 MPa', '400 MPa', '4 MPa', '1000 MPa'], r: 1, e: '20 000 N / 50 mm² = 400 N/mm² = 400 MPa.' },
      { q: 'La pente de la partie droite de la courbe est…', c: ['Re', 'Rm', 'le module d’Young E', 'A %'], r: 2, e: 'σ = E · ε dans le domaine élastique.' },
      { q: 'La striction commence à…', c: ['Re', 'Rm', 'la rupture'], r: 1, e: 'Après Rm, la déformation se concentre en un point.' },
      { q: 'Acier, E = 210 GPa, σ = 210 MPa. Déformation élastique ?', c: ['0,1 %', '1 %', '10 %'], r: 0, e: 'ε = σ / E = 210 / 210 000 = 0,001 = 0,1 %.' }
    ],
    cartes: [
      ['Module d’Young', 'Rigidité du matériau : pente de la droite élastique. Acier ≈ 210 GPa.'],
      ['Ductilité', 'Capacité à se déformer beaucoup avant de casser. Mesurée par A %.'],
      ['Dislocation', 'Défaut linéaire du cristal. Son déplacement crée la déformation plastique.']
    ]
  },
  {
    id: 'thermo',
    titre: 'Thermodynamique appliquée',
    niveau: 'Bac 2',
    couleur: '#ffd166',
    resume: "La thermodynamique compte l'énergie qui entre et qui sort d'un système, sous forme de chaleur et de travail. Elle explique les moteurs, les fours et les compresseurs.",
    viz: 'pv',
    etapes: [
      { t: 'Système et état', x: "Le système est ce que tu étudies, par exemple le gaz dans un cylindre. Son état est décrit par la pression P, le volume V et la température T. Pour un gaz parfait : P·V = n·R·T." },
      { t: 'Le travail', x: "Quand le gaz pousse le piston, il fournit un travail. Sur un diagramme P-V, ce travail est l’aire sous la courbe. Regarde l’animation : l’aire colorée grandit pendant la détente." },
      { t: 'Le premier principe', x: "L’énergie ne se crée pas : ΔU = Q + W (convention : ce que reçoit le système est positif). Si le gaz reçoit de la chaleur Q et ne fait pas de travail, son énergie interne U augmente." },
      { t: 'Les transformations types', x: "Isobare : P constante. Isochore : V constant, donc W = 0. Isotherme : T constante, donc ΔU = 0 pour un gaz parfait. Adiabatique : aucun échange de chaleur, P·V^γ = constante." },
      { t: 'Le second principe et le rendement', x: "Aucun moteur ne transforme toute la chaleur en travail. Le meilleur rendement possible entre une source chaude T_c et une source froide T_f (en kelvins) est celui de Carnot : η = 1 − T_f / T_c." }
    ],
    formules: [
      ['Gaz parfait', 'P · V = n · R · T   (R = 8,314 J/mol·K)'],
      ['Premier principe', 'ΔU = Q + W'],
      ['Travail isotherme reçu', 'W = −n·R·T·ln(V₂ / V₁)'],
      ['Adiabatique réversible', 'P·V^γ = cte ; W = (P₂V₂ − P₁V₁) / (γ − 1)'],
      ['Rendement de Carnot', 'η = 1 − T_f / T_c']
    ],
    retenir: [
      'Travail = aire sous la courbe dans le diagramme P-V.',
      'Isochore : W = 0. Isotherme (gaz parfait) : ΔU = 0. Adiabatique : Q = 0.',
      'Les températures des formules sont en kelvins (T = θ + 273,15).',
      'Carnot donne la limite haute du rendement d’un moteur.'
    ],
    quiz: [
      { q: 'Dans une transformation isochore, le travail échangé vaut…', c: ['n·R·T', '0', 'P·V'], r: 1, e: 'Le volume ne change pas : le piston ne bouge pas, pas de travail.' },
      { q: 'Moteur entre 600 K et 300 K. Rendement de Carnot ?', c: ['25 %', '50 %', '100 %'], r: 1, e: 'η = 1 − 300/600 = 0,5.' },
      { q: 'Pour un gaz parfait en transformation isotherme…', c: ['ΔU = 0', 'Q = 0', 'W = 0'], r: 0, e: 'U ne dépend que de T pour un gaz parfait.' },
      { q: 'Sur un diagramme P-V, le travail est…', c: ['la pente de la courbe', 'l’aire sous la courbe', 'la valeur de P au début'], r: 1, e: 'W = ∫P dV, c’est une aire.' }
    ],
    cartes: [
      ['Énergie interne U', 'Énergie stockée dans le système (agitation des molécules). Pour un gaz parfait, dépend seulement de T.'],
      ['Adiabatique', 'Transformation sans échange de chaleur avec l’extérieur (Q = 0).'],
      ['γ (gamma)', 'Rapport Cp / Cv. Air ≈ 1,4. Gaz monoatomique ≈ 1,67.']
    ]
  },
  {
    id: 'electro',
    titre: 'Électrométallurgie du cuivre',
    niveau: 'Bac 3 – Master (aperçu)',
    couleur: '#e07a5f',
    resume: "Au Katanga, une grande partie du cuivre sort des usines sous forme de cathodes produites par électrolyse. La loi de Faraday dit combien de cuivre on dépose pour un courant et un temps donnés.",
    viz: 'faraday',
    etapes: [
      { t: 'Du minerai à la solution', x: "Le minerai oxydé est broyé puis lixivié à l’acide sulfurique : le cuivre passe en solution sous forme de Cu²⁺. L’extraction par solvant (SX) purifie et concentre cette solution." },
      { t: 'L’électrolyse (EW)', x: "Dans la cellule, on fait passer un courant entre une anode et une cathode. Les ions Cu²⁺ captent 2 électrons à la cathode et se déposent en cuivre métal : Cu²⁺ + 2e⁻ → Cu. Le procédé complet s’appelle SX-EW." },
      { t: 'La loi de Faraday', x: "La masse déposée est proportionnelle à la charge électrique qui passe : m = M·I·t / (n·F). M : masse molaire (63,55 g/mol pour Cu). n : électrons par ion (2). F : 96 485 C/mol. Joue avec le courant et le temps à côté." },
      { t: 'Le rendement de courant', x: "Une partie du courant part dans des réactions parasites (réduction du fer Fe³⁺, dégagement d’hydrogène). La masse réelle = masse de Faraday × rendement de courant, souvent autour de 85 à 95 % en électrolyse du cuivre." }
    ],
    formules: [
      ['Loi de Faraday', 'm = M · I · t / (n · F)'],
      ['Constante de Faraday', 'F = 96 485 C/mol'],
      ['Rendement de courant', 'η = m_réelle / m_théorique']
    ],
    retenir: [
      'Cu²⁺ + 2e⁻ → Cu à la cathode.',
      '1 A pendant 1 h dépose en théorie environ 1,19 g de cuivre.',
      'SX purifie, EW dépose : SX-EW.',
      'Le rendement de courant est toujours sous 100 %.'
    ],
    quiz: [
      { q: 'Combien d’électrons faut-il pour déposer un atome de cuivre à partir de Cu²⁺ ?', c: ['1', '2', '3'], r: 1, e: 'Cu²⁺ + 2e⁻ → Cu.' },
      { q: 'Si on double le courant, la masse déposée en 1 h…', c: ['reste la même', 'double', 'est divisée par 2'], r: 1, e: 'm est proportionnelle à I·t.' },
      { q: 'Que veut dire SX dans SX-EW ?', c: ['Extraction par solvant', 'Séchage', 'Sulfatation'], r: 0, e: 'Solvent eXtraction : on purifie et on concentre la solution de cuivre.' }
    ],
    cartes: [
      ['Lixiviation', 'Dissolution du métal du minerai dans une solution (ici acide sulfurique).'],
      ['Cathode', 'Électrode où a lieu la réduction : le cuivre s’y dépose.'],
      ['Constante de Faraday', 'Charge d’une mole d’électrons : 96 485 C/mol.']
    ]
  }
];
