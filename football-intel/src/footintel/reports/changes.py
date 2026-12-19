"""Changes made with the owner, in plain French, for the weekly report.

One entry for each change that alters what he sees or bets: the date it went live and one or
two sentences on what changed and why. The weekly report lists the entries of its week. Add an
entry with each decision of docs/DECISIONS.md that changes the tickets, the site or the model.
"""

from datetime import date

NEWS: list[tuple[str, str]] = [
    ("2026-11-21", ("Le site affiche des anneaux de résultats, une barre par ticket et un bouton "
                   "« Copier le ticket ».")),
    ("2026-11-21", ("Le DC 2UP ne va plus dans les tickets, à ta demande. Les paris « pas de nul » nomment "
                   "maintenant les deux équipes, par exemple « Betis ou Real Madrid (pas de nul) ».")),
    ("2026-11-21", ("Manchester City, Chelsea et Aston Villa ne vont plus dans les tickets : tu les trouves "
                   "trop instables. Leurs matchs restent visibles dans Matchs.")),
    ("2026-11-25", ("Le courriel des tickets explique chaque match : le style des deux équipes, leur forme, "
                   "et pourquoi le modèle a choisi ce pari plutôt que la victoire simple. Ce bilan compare "
                   "aussi chaque semaine à la précédente et dit pourquoi un pari a perdu.")),
    ("2026-11-27", ("Test d'un réseau de neurones (apprentissage profond) sur 5 saisons : il fait moins bien que le modèle actuel et que les bookmakers. Il n'est pas mis en service. Tes 45 cotes betPawa du 24 au 26/11 sont enregistrées.")),
    ("2026-11-27", ("Deux autres méthodes testées sur 5 saisons, venues des dépôts que tu as envoyés : LightGBM et les réglages d'un modèle de sélections. Elles font au mieux aussi bien que les bookmakers, pas mieux : rien n'est changé. Notre modèle des sélections fait déjà 62,6 % de bons résultats sur les matchs officiels.")),
    ("2026-11-27", ("Tes cotes betPawa ont maintenant un registre : pour chaque sélection, la cote proposée, la cote juste, le résultat et le gain. Une sélection relevée deux fois ne compte qu'une fois. C'est lui qui dira, marché par marché, si betPawa paie au-dessus de la cote juste.")),
    ("2026-11-27", ("Le registre betPawa sépare tes vrais paris (tes coupons) des simples relevés de cotes, et calcule pour tes paris le gain net et le ROI par marché et par compétition.")),
    ("2026-11-27", ("Tes 6 coupons sont enregistrés avec leur mise et leur paiement. Le bilan de la semaine montre maintenant l'argent réel, coupon par coupon, à part de la qualité des cotes prises.")),
    ("2026-11-27", ("Nouvelle page « Valeur de mes paris » (menu, Analyses) : tes coupons, ton gain cumulé, la qualité des cotes que tu prends marché par marché, et les données qui manquent.")),
    ("2026-11-27", ("Sur la page d'un match, l'encadré « Ce que disent les modèles » montre côte à côte le modèle "
                   "actuel, LightGBM et les bookmakers, et combien de fois chacun a vu juste sur les mêmes "
                   "matchs. Seul le modèle actuel fait tes tickets.")),
    ("2026-11-27", ("Le modèle des tickets s'appelle maintenant Hermès 1.0 sur tout le site. Les "
                   "entraînements de chaque semaine gardent ce numéro : c'est toi qui décides quand il change.")),
    ("2026-11-27", ("Nouveau bouton « Hermès / LightGBM » en haut du site. Sur LightGBM, la page Aujourd'hui, "
                   "les matchs, les tickets et Vérifier une cote suivent l'avis de LightGBM. Ton e-mail du matin "
                   "reste sur Hermès. Sur 5 saisons, LightGBM voit un peu mieux les buts (plus de 2,5 buts, "
                   "les deux équipes marquent) quand il y a des cotes ; pour le vainqueur, les deux font jeu égal.")),
    ("2026-11-27", ("Hermès passe en 1.1 : le vainqueur reste celui d'Hermès ; pour les buts (plus/moins, les "
                   "deux équipes marquent), le site prend l'avis des bookmakers sans leur marge quand il existe, "
                   "sinon celui de LightGBM si le match a des cotes, sinon Hermès. La page du match dit qui a "
                   "donné les buts.")),
    ("2026-11-27", ("Le calcul du 27/11 a échoué à cause d'une nouvelle table ajoutée la veille : pas d'e-mail ce "
                   "jour-là et le site est resté sur les données du 26/11. C'est corrigé et testé ; tes données "
                   "n'ont rien perdu.")),
    ("2026-11-27", ("Les tableaux « Après le premier but » et « par tranche de 15 minutes » ne comptent plus "
                   "un match dont les minutes des buts manquent comme un 0-0. Le handicap asiatique a été testé "
                   "pour mieux estimer 1UP, 2UP et premier but : il n'apporte rien, rien n'est changé.")),
    ("2026-11-27", ("Dans l'onglet Moments du match, le site dit maintenant combien de matchs il a écartés parce "
                   "que les minutes des buts manquaient.")),
    ("2026-11-27", ("Les cotes justes « marché » sont plus exactes : la marge des bookmakers est maintenant retirée "
                   "davantage sur les outsiders que sur les favoris, comme ils la répartissent en réalité. Un "
                   "favori à 1,50 environ a une cote juste un peu plus basse qu'avant ; un outsider, un peu plus "
                   "haute. Testé sur 78 000 matchs.")),
    ("2026-11-27", ("Un ticket ne parie plus contre l'équipe que l'analyse du match donne favorite. Avant, il "
                   "pouvait prendre « Venezia ou nul » alors que la page du match penchait pour Bologna, "
                   "seulement pour atteindre sa cote totale. Les paris sans camp (buts, les deux marquent, "
                   "pas de nul) restent permis.")),
    ("2026-11-27", ("À ta demande, les tickets choisissent de nouveau comme avant : un ticket peut prendre le "
                   "camp que la page du match ne donne pas favori (par exemple « Venezia ou nul ») quand ce "
                   "choix l'aide à atteindre sa cote.")),
    ("2026-11-29", ("Les fichiers de football-data.co.uk (résultats des championnats, cotes des matchs à venir) "
                   "ne sont plus téléchargés que le mercredi et le samedi matin, comme le demande ce site. Les "
                   "autres jours, le système relit la dernière copie. Rien ne change dans les prédictions.")),
    ("2026-11-29", ("Les scores de vos 5 championnats arrivent de nouveau le lendemain matin sur le site (Hier, "
                   "Bilan), même les jours sans téléchargement de football-data.co.uk.")),
    ("2026-11-29", ("Nouveau look du site : fond crème, menu vert avec icônes, une page Aujourd'hui qui résume la "
                   "journée, un calendrier de vos tickets et des cartes de ticket plus lisibles. Le mode sombre "
                   "reste à un clic.")),
    ("2026-11-29", ("Les fichiers de football-data.co.uk sont maintenant pris le matin qui suit chaque mise à jour "
                   "du site : les résultats le lundi et le jeudi, les cotes des matchs à venir le mercredi et le "
                   "samedi. Les données arrivent aussi vite qu'avant, sans téléchargements inutiles.")),
    ("2026-12-02", ("Les petits textes gris du site sont un peu plus foncés, donc plus lisibles en plein jour, et les "
                   "pastilles du calendrier des tickets apparaissent sans rebondir.")),
    ("2026-12-02", ("Le site s'installe comme une appli sur le téléphone (icône sur l'écran d'accueil) et garde "
                   "une copie des pages déjà ouvertes : sans réseau, il montre les derniers tickets et matchs "
                   "avec la mention « Hors connexion ».")),
    ("2026-12-03", ("La page Bilan du site revient : une cote mal relevée (match déjà en cours) la bloquait "
                   "depuis le 3 décembre. Cette cote est maintenant ignorée.")),
    ("2026-12-03", ("La page Aujourd'hui ne s'ouvrait plus quand le jour même n'avait aucun ticket. Elle montre "
                   "maintenant les tickets du prochain jour qui en a.")),
    ("2026-12-05", ("Chaque match a maintenant une carte « Scénario et contre-scénario » : ce que les cotes attendent, "
                   "ce qui pourrait les faire mentir, et ce que chaque signal a vraiment donné sur 11 saisons. "
                   "Tes scénarios y sont testés, et le rapport du lundi dit quels retournements se sont réalisés.")),
    ("2026-12-10", ("Nouveau bilan sur 30, 60 et 90 jours, dans ce rapport et sur la page Performance : qui trouve le "
                    "plus souvent le bon favori entre Hermès, LightGBM et les bookmakers, sur les mêmes matchs, et les "
                    "tickets gagnés sur joués. Les tickets sont maintenant gardés pour toujours.")),
    ("2026-12-10", ("Nouvelle page « Relevé betPawa » (menu du bas) : copie le texte d'une page betPawa, colle-le, "
                    "vérifie le tableau et enregistre. Les cotes servent aux tickets et au rapport « Valeur de mes paris » "
                    "dès le calcul du lendemain matin.")),
    ("2026-12-10", ("Site vérifié de bout en bout : la page d'un match ne glisse plus sur le côté sur téléphone, deux "
                    "liens sont plus faciles à toucher, et la page Valeur parle clairement (« tu as récupéré ta mise et "
                    "gagné 160 % de plus ») au lieu de « ROI ».")),
    ("2026-12-10", ("Mode sombre : même police (Figtree) que le mode clair ; avant, le téléphone affichait sa police "
                    "à lui. Le code du style a aussi été allégé, sans rien changer à l'affichage.")),
    ("2026-12-11", ("La « Lecture du jour » revient : depuis le 20 novembre, une heure de match mal lue l'empêchait "
                    "d'être écrite chaque matin.")),
    ("2026-12-18", ("Nouvelle page « Scénarios du week-end » : pour chaque match de tes équipes, le scénario attendu, "
                   "le contre-scénario et les retournements, avec combien de fois c'est arrivé dans des matchs du même genre "
                   "et à quel moment (avant ou après la pause).")),
    ("2026-12-18", ("Nouveau ticket E, cote 5 en 3 à 5 sélections, affiché en premier : sur 2023-2026 il a gagné environ "
                   "1 fois sur 5 et a rendu à peu près la mise. Le bonus gagnant de betPawa est revu à la baisse "
                   "(environ 26 % pour 12 sélections, pas 39 %), d'après tes coupons.")),
    ("2026-12-19", ("Le pari « Les deux ne marquent pas » s'appelle maintenant « Au moins une équipe ne marque pas » : "
                   "l'ancien nom faisait croire à un match sans but, alors qu'un 3-0 le fait gagner.")),
    ("2026-12-19", ("Nouveau ticket R « raisonné », affiché en premier : il ne prend que des sélections qui passent "
                   "4 contrôles (chances des bookmakers, le passé confirme ce type de pari, aucun signal contre, "
                   "betPawa garde peu). Sous chaque sélection, le site écrit maintenant la raison du choix. "
                   "S'il n'y a pas assez de bonnes sélections, pas de ticket R : c'est voulu.")),
    ("2026-12-19", ("Le calcul de « les deux équipes marquent » est corrigé : le site l'annonçait environ 3 fois "
                   "sur 100 trop bas (et « au moins une équipe ne marque pas » trop haut). Testé sur 4 saisons "
                   "qu'il n'avait pas vues : il est maintenant juste dans toutes les tranches.")),
    ("2026-12-19", ("Navigation : un nom d'équipe ouvre son profil, une compétition ouvre sa page, et un ticket "
                   "d'hier ouvre le ticket entier dans le Bilan. La page Valeur montre « Mes paris en chiffres » : "
                   "plus grosse chute, plus longue série de pertes, série en cours.")),
    ("2026-12-19", ("Le site déménage chez Cloudflare : nouvelle adresse https://benkassiyfootball.pages.dev. "
                   "Les liens des e-mails y mènent. L'ancienne adresse Vercel marche encore quelques jours.")),
    ("2026-12-19", ("Chaque compte choisit ses championnats, ses équipes et son pari préféré (page « Mes choix ») ; "
                   "un nouveau venu le fait en trois étapes à sa première connexion. Trois fonds d'écran : Clair, "
                   "Nuit verte, Gris-noir. Les liens d'invitation mènent maintenant à l'adresse Cloudflare.")),
    ("2026-12-19", ("Nouvel écran de connexion : une petite scène animée (deux joueurs qui se passent le ballon), "
                   "un logo animé, un ballon qui rebondit pendant le chargement et un bouton pour afficher le mot de passe.")),
    ("2026-12-19", ("Sur l'écran de connexion, un joueur en 3D (fait avec Blender) jongle avec le ballon. "
                   "Mot de passe faux : il laisse tomber le ballon. Connexion réussie : il l'envoie dans le ciel.")),
    ("2026-12-19", ("Le joueur de la connexion est présenté seul, dans un studio éclairé qui suit le thème. "
                   "Le site s'ouvre maintenant en Gris-noir par défaut ; chacun peut changer dans « Mes choix ».")),
    ("2026-12-19", ("Connexion : le joueur a de nouveaux mouvements (jongle pied, genou ; ballon raté qu'il récupère ; "
                    "retourné quand la connexion réussit). La carte de connexion apparaît en douceur, tremble sur "
                    "un mot de passe faux, et les boutons rebondissent quand on appuie.")),
    ("2026-12-19", ("Le fond Gris-noir devient un noir profond, en dégradé vers le noir pur, sur tout le site et "
                    "l'écran de connexion. Les cartes restent un peu plus claires pour bien se lire.")),
    ("2026-12-19", ("L'appli installée sur le téléphone se met maintenant à jour toute seule : quand une nouvelle "
                    "version sort, elle se recharge une fois en revenant à l'écran. Sa barre du haut passe au noir.")),
]


def news_between(start: date, end: date) -> list[str]:
    """Entries dated from `start` to `end`, oldest first."""
    return [text for day, text in NEWS if start.isoformat() <= day <= end.isoformat()]
