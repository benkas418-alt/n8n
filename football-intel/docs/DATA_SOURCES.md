# Sources de données

Tout ce qui suit a été vérifié par de vrais appels les 2026-10-21 et 2026-10-22.

## Actives

### football-data.co.uk — championnats

| Élément | Constat |
|---|---|
| Accès | Libre, sans clé. `/mmz4281/{yyYY}/{DIV}.csv` (format complet) et `/new/{PAYS}.csv` (un fichier par pays, toutes saisons). |
| Cibles | E0, SP1, I1, D1 : 2005-06 à 2026-27. Résultats, mi-temps, tirs, tirs cadrés, fautes, corners, cartons, cotes avant clôture et de clôture. |
| Contexte (format complet) | F1, N1, P1, B1, T1, SC0, G1 : 2005-06 à 2026-27, mêmes colonnes. |
| Divisions inférieures | E1, E2, E3, EC, SP2, I2, D2, F2, SC1, SC2, SC3 : 2005-06 à 2026-27, mêmes colonnes (90 688 matchs). |
| Contexte (`/new/`) | AUT, SWZ, DNK, NOR, SWE, POL : depuis 2012. **Résultats et cotes de clôture seulement**, pas de statistiques ni de cotes avant match. |
| Heure | Colonne `Time` à partir de 2019-20 ; fuseau non documenté (hypothèse Europe/London). |
| Matchs répétés | En Écosse, Suisse, Autriche, au Danemark, une affiche se rejoue sur le même terrain dans la saison : la clé des championnats de contexte inclut la date. |
| xG, compositions, blessures | **Absents.** |
| Conditions | Revu le 29/11/2026 (`contact.php`, « Fair data usage policy », et `data.php`) : usage réservé aux particuliers pour leurs paris personnels ou la recherche, par téléchargement manuel ou automatique **léger, deux fois par semaine au plus** ; « NOT intended for commercial or AI data training projects which may involve the use of automated bots/scrapers placing heavy data demands on the host server » ; pour tout autre usage, abonnement TheStatsAPI. Fréquence mise en conformité par D123 (mercredi et samedi, une tentative par fichier). |
| Entraînement de modèles | Lecture au 29/11/2026, pas un avis juridique. Ce qui est permis par le texte : un particulier, pour ses paris personnels, et le site dit lui-même que ses fichiers servent à « développer et analyser des systèmes de paris » ; nos modèles (Elo, Poisson, régression logistique, LightGBM) en sont un. Ce que le texte écarte : un **produit** ou un **projet d'entraînement d'IA** commercial, qui collecte en masse. Football Intel : un seul utilisateur, site privé à codes d'invitation, aucun revenu, téléchargements légers, aucun fichier de football-data dans le dépôt public (vérifié : seuls nos relevés betPawa et les alias d'équipes y sont), état chiffré. Point gris : la formule « AI data training projects » peut se lire largement ; rien dans le texte ne vise un modèle privé de paris personnels, mais ce n'est pas écrit noir sur blanc. Le site dit qu'une demande d'autorisation pour l'IA ne reçoit pas de réponse, et qu'un usage personnel n'en demande pas. Règles en conséquence : ne jamais publier leurs fichiers ni un jeu de données qui en est tiré ; ne pas ouvrir le site à d'autres personnes ni le rendre payant sans passer à TheStatsAPI ; ne pas s'en servir pour entraîner un modèle de langage. Les textes envoyés à GitHub Models pour la Lecture du jour (D77, D78) contiennent des chiffres calculés, pas les fichiers ; les conditions de GitHub Models sur l'usage des requêtes n'ont pas été relues ici. |

### openfootball / champions-league — coupes d'Europe

| Élément | Constat |
|---|---|
| Licence | Domaine public. |
| Couverture | C1 2011-12 à 2025-26 (15 saisons) ; C3 2020-21 à 2024-25 ; C4 2021-22 à 2024-25. 3 390 matchs importés, nombre identique à l'en-tête de chaque fichier. |
| Manque | **Saison en cours 2026-27 absente.** C3 2025-26 et C4 2025-26 absentes. Aucune cote, aucune statistique, aucune composition. |
| Format | Score à 90 minutes, prolongation, tirs au but ; « [awarded] » et « [cancelled] » écartés ; finale sur terrain neutre. Heures en heure d'Europe centrale. |
| Noms d'équipes | 224 noms. Correspondance avec football-data : automatique si sûre, sinon alias manuel relu (`reference/team_aliases.csv`, 35 alias). 2 erreurs automatiques trouvées à la relecture (PSG → Paris FC, Başakşehir → Istanbulspor) et corrigées. 72 clubs de pays non importés (Tchéquie, Serbie, Croatie, Chypre…) restent des équipes à part, avec peu d'historique. |

### OpenLigaDB — saison en cours des coupes d'Europe et DFB-Pokal

| Élément | Constat (2026-10-22) |
|---|---|
| Accès | `https://api.openligadb.de/getmatchdata/{ligue}/{saison}`. Sans clé, sans compte. Limite publiée : 60 requêtes par minute et par IP. |
| Licence | **ODbL 1.0, confirmée sur le site officiel** (`openligadb.de/lizenz`, 2026-10-22) : usage, copie, modification et diffusion permis, y compris commercial, avec trois conditions : citer « Daten von OpenLigaDB (www.openligadb.de), lizenziert unter ODbL 1.0 » ; redistribuer une base dérivée sous la même licence (un affichage ou un rapport n'en est pas une) ; pas de verrou technique. Noms de clubs, logos et images liées ne sont pas couverts : le système ne les utilise pas. |
| Usage équitable | `openligadb.de/nutzungsbedingungen` : peu de requêtes par jour hors matchs, départ décalé au hasard, cache local, attente croissante sur 429 et 5xx. Appliqué : 1 requête par compétition, 2 fois par jour (8 au total), départ décalé de 0 à 90 s, réponse brute gardée dans `data/raw/openligadb/`. |
| Ligues utilisées (2026) | `ucl` (C1), `uel2026` (C3), `uecl2026` (C4), `dfb` (DFB-Pokal). Choisies à la main : `ucl2026` est une copie vide de la C1. À revoir à chaque saison (`catalog.OPENLIGADB_LEAGUES`). |
| Couverture réelle | 444 matchs : C1 144 (53 résultats retenus), C3 144 (35), C4 108 (17), DFB-Pokal 48 (32). Heures en UTC, score à la mi-temps, prolongation, tirs au but, liste des buts. |
| Qualité | Saisie par des bénévoles. Chaque résultat est comparé à la liste des buts (score après le dernier but, ou nombre de buts quand les minutes manquent). 3 résultats contradictoires écartés sur 137, par exemple AZ Alkmaar–Hapoel Beer-Sheva saisi 0-0 avec trois buts. Un match écarté reste « programmé » jusqu'à correction. |
| Noms d'équipes | En allemand, sans pays (« Inter Mailand », « FC Brügge »). Correspondance **uniquement par alias manuels relus** (135 alias). L'automatique aurait rattaché « Viktoria Köln » à « Viktoria Plzeň ». 30 clubs absents de la base restent des équipes à part (clubs amateurs de la DFB-Pokal, petits clubs européens). |
| Doublons | Un match déjà connu d'une autre source (même compétition, mêmes équipes, à deux jours près) est réutilisé, jamais recréé. |
| Manque | Pas de cotes, pas de statistiques, pas de compositions. |

### football-data.org — contrôle des résultats de la Ligue des champions

| Élément | Constat (2026-10-22, clé gratuite) |
|---|---|
| Accès | `https://api.football-data.org/v4`, en-tête `X-Auth-Token`, clé en variable d'environnement `FOOTBALL_DATA_ORG_KEY` (jamais dans le dépôt). 10 requêtes par minute. |
| Couverture gratuite | 13 compétitions dont la C1, les 5 grands championnats, Championship, Eredivisie, Primeira Liga. **Pas de C3, C4 ni de coupes nationales. Pas de cotes** (option payante : réponse « Activate Odds-Package »). |
| Rôle | Source de contrôle de la C1 : elle se rattache aux matchs existants (OpenLigaDB), ne crée ni équipe ni match, complète un résultat manquant ou écarté, et journalise tout désaccord. |
| Résultat réel | 144 matchs rattachés sur 144, 54 résultats identiques sur le score final. 1 désaccord à la mi-temps (OpenLigaDB 0-0, football-data.org 0-1) et 1 résultat écarté par OpenLigaDB (Viking–Bayern, deux scores de mi-temps) rétabli : 3-3. |
| Noms d'équipes | Anglais complets avec pays (« Sporting Clube de Portugal », PRT). Alias manuels relus (36) : l'automatique aurait rattaché Sporting à Porto. |
| Conditions | `football-data.org/about` : mention « Data provided by football-data.org » visible (ajoutée au tableau de bord et aux rapports) ; après résiliation du compte, ses données ne doivent plus être affichées. |
| Priorité des scores | football-data.co.uk = football-data.org > openfootball > OpenLigaDB. Une source moins fiable n'écrase jamais un résultat. |

### The Odds API — cotes 1X2 des coupes

| Élément | Constat (2026-10-29, premier passage réel : 54 matchs de C1, C3 et C4 rattachés, 20 bookmakers, 3 crédits) |
|---|---|
| Accès | `https://api.the-odds-api.com/v4`, clé en variable d'environnement `ODDS_API_KEY` (jamais dans le dépôt). La clé passe dans l'URL : elle est masquée dans les erreurs et les journaux `httpx` sont coupés. |
| Quota | Offre gratuite : 500 crédits par mois. `/sports` est gratuit ; un appel `/odds` en `h2h` sur une région (`eu`) coûte 1 crédit ; une compétition hors saison ou une réponse vide ne coûte rien. 14 compétitions, un passage par jour (cycle du matin) : 14 crédits par jour au plus, environ 420 par mois. Arrêt automatique sous 40 crédits restants. |
| Couverture | Ligue des champions, Ligue Europa, Conference League, DFB-Pokal ; depuis D64 aussi les 5 championnats, FA Cup, EFL Cup, Copa del Rey, Coppa Italia et Coupe de France. Clé de compétition vérifiée sur `/sports` avant chaque appel. Pas de betPawa (bookmakers européens). |
| Rattachement | Jamais d'équipe ni de match créé, jamais de match modifié. Noms d'équipes par alias relus à la main (source `the_odds_api`), sinon la seule équipe récente de la compétition au nom normalisé identique (« Real Madrid CF » = « Real Madrid »), jamais le nom le plus proche. Un nom inconnu est signalé avec le nom le plus proche, pour relecture. |
| Usage | Référence de marché dans le vérificateur de cotes (probabilité moyenne des bookmakers, marge retirée, meilleure cote). **Pas lue par le modèle actif** (D49). |
| Conditions | `the-odds-api.com/terms-and-conditions.html` : stockage et affichage dans un tableau de bord autorisés ; revente comme service de données interdite. Mention non obligatoire, ajoutée quand même. |

### OddsPapi — cotes betPawa et Pinnacle (en préparation, D68)

| Élément | Constat (2026-10-30 ; clé créée le 30/10, secret GitHub `ODDS_PAPI_KEY` ; revu le 27/11/2026) |
|---|---|
| Accès | `https://api.oddspapi.io/v4`, clé en variable d'environnement `ODDS_PAPI_KEY` (secret GitHub, jamais dans le dépôt). La clé passe dans l'URL. |
| Quota | Offre gratuite : 250 requêtes par mois, 1 par appel quel que soit le contenu. `/v4/historical-odds` est gratuit et ne compte pas (un appel toutes les 5 secondes, 3 bookmakers au plus, matchs terminés seulement en gratuit). Historique depuis janvier 2026, chaque cote avec son heure (`createdAt`). Remise à zéro le 1er du mois. |
| Couverture | betPawa Cameroun (`betpawa.cm`), pas la RD Congo ; Pinnacle. Marchés réels de betPawa à confirmer par la sonde `scripts/oddspapi_probe.py` (workflow « OddsPapi probe », 4 requêtes). |
| Conditions | `oddspapi.io/en/legal/terms` : revente ou redistribution des données comme produit interdites ; clé personnelle. Usage personnel et calculs affichés aux invités du site : autorisés. |
| Usage prévu | Comparer les cotes betPawa à la cote juste de Pinnacle sur des matchs joués (historique gratuit), puis avant les matchs. |

### betPawa RD Congo — relevés du propriétaire (D68)

Cotes lues sur les captures d'écran que le propriétaire envoie dans la conversation, écrites à la main
dans `reference/betpawa_prices.csv` (heure du relevé, match, marché, sélection, cote). Aucun robot :
les conditions de betPawa l'interdisent (D64). Évaluées par `scripts/betpawa_value.py`, chaque matin
dans le résumé du cycle quotidien.

### OneFootball — compositions et événements des grands championnats

| Élément | Constat (2026-10-29) |
|---|---|
| Accès | Pages publiques `onefootball.com`, sans clé. Données lues dans le bloc JSON `__NEXT_DATA__` de chaque page. `robots.txt` autorise les pages de compétition et de match. |
| Couverture | Premier League, LaLiga, Serie A, Bundesliga : saison en cours, matchs terminés (page des résultats + bouton « Show all results »). |
| Contenu | Compositions confirmées (11 titulaires, formation déduite des lignes), buts avec passeur, cartons, remplacements, possession, tirs, tirs cadrés. Pas de remplaçants non entrés, pas de blessures, pas d'xG. Les événements nomment les joueurs sans identifiant : seuls les titulaires sont reliés à un joueur. |
| Volume | 4 pages de résultats + 4 appels « load more », puis 1 page par match jamais lu ; 150 pages au plus par passage. Planifiée dans le cycle du matin (09:00, Africa/Lubumbashi) : environ 8 à 40 requêtes par jour. |
| Rattachement | Jamais d'équipe, de match ni de score créé. Noms d'équipes par alias relus à la main (source `onefootball`). |
| Conditions | `static.onefootball.com/legal/terms-of-use/en` : usage personnel seulement ; interdiction de « copy, record, or save » le contenu (7.4) et de tout « processing » (7.2). **Utilisée malgré tout par décision du propriétaire (D50)**, avec garde-fous. Arrêt immédiat si le projet devient public ou commercial. |
| Usage | Stockée (`lineups`, `team_match_tactics`, `match_events`, `team_match_statistics`). **Pas lue par le modèle actif.** |

### martj42/international_results — sélections nationales (D82)

| Élément | Constat |
|---|---|
| Accès | Libre, sans clé. `raw.githubusercontent.com/martj42/international_results/master/results.csv` et `goalscorers.csv`. Téléchargés chaque matin dans `DATA_DIR/international` ; la dernière copie sert si le téléchargement échoue. |
| Couverture | 49 941 matchs de sélections masculines de 1872 au 6 octobre 2026 (vérifié le 16/11/2026), tous tournois : Coupe du monde et éliminatoires, Euro, Ligue des nations, CAN, Copa América, matchs amicaux… Colonne « terrain neutre ». Buteurs et minutes jusqu'en juillet 2026. |
| Mise à jour | Après chaque fenêtre internationale, avec quelques semaines de retard. Les résultats plus récents viennent du calendrier OneFootball. |
| Contenu absent | Pas de cotes, pas de matchs à venir. |
| Conditions | Licence CC0 1.0 (domaine public). |
| Usage | Classement Elo des sélections et modèle de buts (`models/national.py`). Les lignes `teams` des sélections portent `country = 'International'` ; un nom déjà pris par un club reçoit « (sélection) » (Andorra, Monaco). |

Les matchs à venir et les résultats récents des sélections viennent des pages OneFootball (`NATIONAL_SLUGS`) : Ligue des nations, matchs amicaux, Coupe du monde, CAN, Copa América, Coupe d'Asie, Gold Cup. L'identifiant d'une nouvelle compétition se trouve avec `onefootball.com/en/competition/x-<id>`, qui redirige vers la page nommée. Les éliminatoires de la CAN n'ont pas été trouvés (identifiants 1 à 900 et 2300 à 2420 parcourus).

## Prévue, désactivée

### API-Football (api-sports.io)

Sans clé : HTTP 403, enveloppe `{get, parameters, errors, results, paging, response}`.
C'est la **seule source testée légalement utilisable** qui pourrait fournir : la saison en cours
des coupes d'Europe, les coupes nationales, les compositions, les formations, les événements,
les statistiques par joueur, les blessures et suspensions. Couverture et quotas du plan gratuit
non vérifiables sans clé. Inscription : https://dashboard.api-football.com/register

### football-data.org

Sans clé : HTTP 403 (« restricted »). Clé gratuite à l'inscription (https://www.football-data.org/client/register).
Couverture du plan gratuit non vérifiée sans clé. Candidat de secours pour le calendrier
et les résultats de la C1.

## Écartées

| Source | Test | Raison |
|---|---|---|
| ESPN (`site.api.espn.com`) | HTTP 200 sans clé ; C1 depuis 2005 avec compositions, formations depuis ~2010, 28 statistiques d'équipe, cotes. | **Conditions d'utilisation Disney/ESPN** : interdiction d'extraire les contenus « using a robot, spider, script, or other automated means […] compiling, building […] any collection of data, data set or database ». Non utilisée malgré sa richesse. |
| Understat (xG) | HTTP 200. | `robots.txt` : `Disallow: /` pour tous les robots. |
| FBref | HTTP 403. | Accès bloqué. |
| TheSportsDB (clé publique « 3 ») | HTTP 403. | Clé publique refusée. |
| Sofascore | HTTP 403 sur le site et l'API. | **Conditions d'utilisation** : « Using website content through embedding, aggregating, scraping, or reproducing without explicit consent is prohibited » ; requêtes automatiques interdites. Les bibliothèques qui y accèdent imitent le navigateur Chrome pour franchir la protection anti-robot. Non utilisée. |
| FotMob | `robots.txt` : `Disallow: /api/*`. | API interdite aux robots. |
| ClubElo | `Fixtures API deactivated` ; classement du jour HTTP 502 ; le 2026-10-28, coupure HTTPS et vérification anti-robot sur le site. | Non joignable depuis le conteneur. L'historique (copie MIT de `xgabora/Club-Football-Match-Data`, réel jusqu'au 2025-06-01) a servi au test D48. À retester depuis le VPS. |
| openfootball football.json | C1 2024-25 seulement, finale sans score. | Couverture trouée ; le dépôt `champions-league` est utilisé à la place. |

## Audit « informations absentes des cotes » (27/11/2026, D116)

But : trouver une information qui améliore les prédictions au-delà des cotes, pas ajouter des données.
Vérifié le 27/11/2026 sur les pages des fournisseurs ; les offres gratuites changent souvent.

### Ce que nous avons déjà testé

| Information | Source | Résultat |
|---|---|---|
| Tirs, tirs cadrés (5 derniers matchs) | football-data.co.uk (22 divisions depuis 2017-18, 5 grands championnats depuis 2005) | Déjà dans Hermès |
| xG | Understat (fichiers republiés) | Aucun gain (D55) |
| Rotation, cadres absents (en nombre) | Transfermarkt CC0 | Aucun gain contre la clôture ; +0,19 millième contre le prix du vendredi, non prouvé (D78) |
| Compositions, événements, possession | OneFootball (D50) | Saison en cours seulement (300 matchs dans la copie locale) : aucune saison indépendante pour un test avant 2028 |

### Sources candidates

| Source | Coût | Contenu utile | Historique | Conditions | Verdict |
|---|---|---|---|---|---|
| Transfermarkt CC0 (`dcaribou/transfermarkt-datasets`) | Gratuit | Compositions (titulaires, remplaçants), valeur marchande datée des joueurs, événements | 2012-13 à juillet 2026 ; **mises à jour arrêtées** depuis juillet 2026 | CC0, domaine public | **Premier test** : poids des absents selon leur valeur. Pas utilisable en direct. |
| API-Football, offre gratuite | Gratuit, inscription sans carte | Compositions, événements, statistiques, blessures et suspensions, notes des joueurs | Saisons 2022, 2023 et 2024 seulement ; la saison en cours est refusée | Clé personnelle | **Test historique** sur 3 saisons. En direct : 19 $ par mois. |
| SportMonks, offre gratuite | Gratuit, inscription sans carte | Compositions officielles, événements, absents (blessés, suspendus) | Historique inclus | Clé personnelle | **Écosse (Premiership) et Danemark seulement**, utilisable en direct. Pour la priorité 3. |
| football-data.org | 29 € par mois pour les compositions | Compositions, buteurs, cartons | 10 saisons (offre payante) | Clé personnelle | Écartée : payante. |
| Fantasy Premier League (API publique) | Gratuit, sans clé | Blessures et doutes par joueur, avec l'heure de la nouvelle ; xG par joueur | Saison en cours seulement | Usage privé permis ; **créer une base de données demande l'accord écrit de la Premier League** | Écartée pour le stockage ; consultation manuelle seulement. |
| StatsBomb open data | Gratuit | Événements complets, xG | Saisons choisies (Bundesliga 2015-16 et 2023-24, Liga de Barcelone) | Non commercial, citation | Écartée : pas de saisons complètes récentes. |
| StrikerAPI (vérifié le 27/11/2026, D117) | Gratuit : 500 crédits par mois ; une composition coûte 5 crédits, soit 100 matchs par mois | Compositions (titulaires, remplaçants, changements), événements, tirs, xG calculé par eux | Depuis 2001-02 (5 championnats, C1) | Stockage et modèles permis ; revente interdite. **Données reprises des pages publiques d'ESPN**, dont nous avons écarté la collecte directe (conditions ESPN) | Écartée pour l'instant : son historique double Transfermarkt (gratuit, sans limite) ; il faudrait 19 ans de crédits gratuits pour couvrir notre test ; aucune heure de publication des compositions. |
| Soccer Data (vérifié le 27/11/2026, D117) | Gratuit : 50 requêtes par jour, saison en cours seulement | Composition probable, puis feuille de match officielle (environ 1 h avant), puis composition jouée, avec le type de chaque version | Saison en cours (gratuit) | Stockage permis tant que le compte est ouvert, à effacer ensuite | **Candidate pour l'étape 2** : donne le moment où la feuille officielle arrive. Demande un relevé près de chaque coup d'envoi, pas un seul passage le matin. |
| Données physiques (distance, sprints, vitesse) et IMPECT, SkillCorner (vu le 27/11/2026) | Sofascore et FotMob : collecte interdite (conditions) ; SkillCorner : payant, échantillon ouvert de 10 matchs d'A-League ; IMPECT open data : gratuit, non commercial | Charge physique par joueur ; IMPECT : événements, progression du ballon (packing), compositions | Physique : depuis août 2025 seulement ; IMPECT : une saison (Bundesliga 2023-24, 306 matchs) | Voir colonne coût | Écartées pour un test : il faut environ 5 000 à 6 000 matchs pour prouver un gain de 0,002 (écart type des différences appariées 0,07 à 0,08 en 2021-2025) ; sur 306 matchs l'incertitude est de ±0,008 à ±0,009, quatre fois le seuil. La fatigue d'équipe (jours de repos, matchs en 14 jours) est déjà dans Hermès. À revoir si une source autorisée offre au moins 4 saisons. |
| SportAPI (sportapi.ai, vu le 27/11/2026) | Gratuit : 2 000 requêtes par jour jusqu'au 30/11/2026, puis 1 000 par jour et 7 000 par mois | Résultats, classements, événements, compositions et statistiques d'équipe (147 compétitions) ; ni cotes ni xG | 43 000 matchs au total ; compositions ajoutées environ une heure **après** le match | Données reprises de sources publiques (logos ESPN) ; conseille de ne pas s'en servir pour parier | Écartée : compositions publiées après le match, donc inutilisables pour prévoir ; rien que nous n'ayons déjà (football-data.co.uk, OneFootball, Transfermarkt). Compte créé par le propriétaire le 27/11, aucune clé utilisée. |
| Big Balls Sports Data (vu le 27/11/2026) | Gratuit : 1 000 requêtes par jour, saison en cours et précédente | Scores, classements, statistiques ; compositions et blessures annoncées ; cotes seulement à partir de 149 $ par mois | 5 saisons à partir de 19 $ par mois | Page des conditions introuvable (erreur 404) ; origine des données non dite | Rien de neuf pour nous : les compositions et blessures sont déjà intégrées par la clôture (D117, D118), et son historique gratuit ne permet aucun test sur des saisons indépendantes. La clé que le propriétaire a montrée en photo le 27/11 doit être révoquée. |
| OddsRelay (vérifié le 27/11/2026, D118) | Essai de 14 jours, 50 000 jetons, sans carte ; ensuite 49 £ par mois | Cotes **betPawa RD Congo** (`betpawa_cd`), avec chaque changement et son heure | Depuis le 16/11/2026 hors Royaume-Uni | Usage personnel seulement : rien de ce qui en sort ne peut être montré à d'autres (site, invités) | **Vérification ponctuelle** : comparer betPawa RD Congo à betPawa Cameroun sur les mêmes matchs. Essai à ouvrir quand on est prêt à tout lire, à la fin des 14 jours (l'historique grossit chaque jour). Pas de solution permanente (pas de carte). |
| OddsPapi (D68) | Gratuit, 250 requêtes par mois ; historique gratuit | Cotes betPawa (Cameroun) et Pinnacle, avec l'heure | Historique | Clé personnelle | **Clé du test « betPawa tarde-t-il ? »** (voir plus bas). Clé pas encore créée. |
| Understat, FBref, Sofascore, FotMob, ESPN | — | xG, compositions | — | Robots interdits ou accès bloqué (voir « Écartées ») | Toujours écartées. |

### Combien d'information arrive avant le coup d'envoi

`scripts/late_information_check.py` compare, pour chaque match de 2019-20 à 2025-26 (53 270 matchs,
22 divisions), le prix du vendredi (ou du mardi) au prix de clôture. Le prix de clôture est meilleur de
3,5 millièmes de log loss en moyenne : c'est l'information arrivée entre les deux (compositions,
blessures, argent des parieurs informés). Cet écart est 4 à 9 fois plus grand que l'écart entre Hermès
et le marché (0,4 à 0,9 millième, D113 à D115). Il est plus fort en Grèce (8,1), Belgique
(7,4), Pays-Bas (6,1) et Turquie (5,7) que dans les 4 championnats cibles (Premier League 3,9,
Serie A 2,3, Bundesliga 2,1, Liga 1,8). Détail dans RESULTS.md.

Lecture : l'information de dernière minute existe et elle compte. Le marché de clôture l'a déjà.
Un avantage n'est donc possible que contre un prix qui ne l'a pas encore, par exemple un prix
betPawa qui bouge en retard.

### Règle anti-fuite

- Les compositions officielles sont publiées environ une heure avant le coup d'envoi. Un indicateur
  construit avec elles se compare au prix de clôture (pris après). Contre le prix du vendredi, il
  mesure la taille de l'information, pas un avantage jouable.
- Les valeurs des joueurs : seulement la dernière estimation datée avant le match.
- Les blessures d'API-Football n'ont pas d'heure de publication : elles peuvent avoir été complétées
  après le match. On les teste à part et on ne les compare qu'au prix de clôture.
- Une source future enregistre l'heure de chaque relevé (colonne `collected_at`).

### Ordre recommandé

1. **Valeur des absents** (Transfermarkt CC0, déjà autorisé, aucune inscription) : pour chaque équipe,
   la valeur marchande des cadres absents du onze. Test saison par saison 2013-2026 contre Hermès, le
   prix du vendredi et la clôture. Règle D9 fixée avant.
2. **betPawa tarde-t-il ?** (OddsPapi, clé gratuite à créer par le propriétaire) : prix betPawa avant
   et après les compositions, contre la clôture de Pinnacle. C'est la seule question qui touche
   directement l'argent du propriétaire.
3. **Blessures et événements 2022-2024** (API-Football gratuit, clé à créer) : seulement si l'étape 1
   montre un signal.
4. **Compétitions moins couvertes** : Hermès contre le marché hors des championnats cibles (données
   déjà en base), puis SportMonks pour l'Écosse et le Danemark.

## Mode dégradé

Sans clé API, le système fonctionne sur football-data.co.uk et openfootball, plus les données
déjà en base. `footintel status` et `/api/status` l'indiquent explicitement.
