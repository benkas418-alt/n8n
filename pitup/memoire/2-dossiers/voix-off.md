# Dossier : voix off

## Recette de référence (validée le 14 nov. 2026)

Le fondateur a renvoyé `PitUp-Motion-point-voix.mp4` : « Celle-ci, elle est claire, la clarté que moi je cherche… elle humanise vraiment la voix. »

1. **Génération phrase par phrase**, clone de la sœur en mode « référence + style » :
   `pitup/tools/vox_clone_texts.py audio/soeur/ref.wav "voix claire et naturelle, débit normal, avec le sourire" sortie "phrase 1" "phrase 2" …`
   (VoxCPM2, cfg 2, 10 pas, environ 40 s par phrase sur ce processeur).
2. **Trois prises par phrase.** Garder celle dont le texte est exact (transcription whisper) et dont la hauteur reste entre 195 et 220 Hz. Écarter les prises à 245–275 Hz. **Puis contrôler aux phonèmes** (`pitup/tools/phones.py prise.wav 0 durée`) : whisper corrige vers le mot attendu et laisse passer une syllabe en trop (4 déc. : « Chaque » dit « cha-keu »).
3. **Aucun traitement** : ni débruitage, ni égaliseur, ni pause ajoutée. Voix brute.
4. **Silences entre phrases** : 0,3 s dans un même sujet, 0,55 à 0,6 s entre deux sujets.
5. **Mixage** : `pitup/tools/motion_mix.py bed.wav out.wav places.json` (phrases au même niveau, musique d'un seul tenant, à environ 10–15 dB sous la voix depuis le 4 déc. (avant : −20 à −24 dB, jugé « morose »), bande 300 Hz–4 kHz creusée de 8 dB, gain linéaire).
6. Caler l'image sur les mots (temps des mots par whisper).

## Ce qui a été refusé

- **Mode « continuation » d'un seul bloc + chaîne studio** (`vox_cont.py` + `mc_voice.sh`) : « pas assez claire, robotique » (14 nov.).
  Mesures face à la vraie voix : intonation 7 demi-tons contre 12, 30 % de pauses ajoutées contre aucune, aigus à −22 dB contre −11 dB.
- Pauses ajoutées à chaque virgule : effet « liste lue ».
- Étirement temporel : entendu comme un grésillement.
- ElevenLabs : interdit.

## Pièges connus

- « PitUp » se dit à l'anglaise, d'un trait (« pit-ap »). Ne pas finir une phrase courte sur ce mot.
- Fautes fréquentes du modèle : « à vente », « Est-ce que tu as », « Je cherche », « Il faut juste », « Téléchargez ». Toujours transcrire chaque prise.
- Une consigne de style entre parenthèses est **lue à voix haute** en mode continuation.
- « photographe, vidéaste » : le f avale le v.
- La transcription corrige en silence ; pour un mot douteux, vérifier les phonèmes (`pitup/tools/phones.py`).
- Changer de passage de référence, de réglage cfg ou de ponctuation n'élargit pas l'intonation (12 prises testées).

## Si la voix ne convient toujours pas

La seule voie sûre est un vrai enregistrement : la sœur lit le texte au téléphone (pièce calme, téléphone à 20 cm). Le montage se recale sur ses mots.

## Fichiers hors dépôt nécessaires

`audio/soeur/ref.wav` (21,3 s de sa vidéo TikTok), `audio/soeur/full.wav` (99 s). À redemander au fondateur ; garder son accord écrit.

## Histoire détaillée

Les essais d'octobre et novembre (voix Rémy, Vivienne, voix dessinées, v21 à v44 de « Ah, Lubumbashi ») sont dans `historique-complet.md` : chercher « Voix », « v3 » ou « studio ».

## Voix spontanée pour les vlogs (19 nov.)

- Retour : « un peu plus spontané… trop normal… ça fait genre préparé. Rends la voix un peu plus spontanée, et l'intonation. »
- Recette essayée : texte écrit à l'oral (« Bon ! », « Et hop », « franchement », questions) + consigne « voix spontanée et décontractée, comme une vlogueuse qui raconte sa journée à ses amis, intonation vivante et souriante, rythme naturel ». Choix de la prise : texte exact, hauteur médiane 185-240 Hz, puis la plus grande variation de hauteur (intonation vivante). Résultat jugé par le fondateur : en attente.

## Cadence homogène entre les phrases (19 nov.)

- Retour sur commande-livraison v11 : « la première phrase n'est pas générée dans le bon temps… beaucoup trop aigu… régénérer la voix pour qu'elle suive la même cadence instaurée par le reste de la vidéo ».
- Mesure : la phrase 1 était à 291 Hz, les autres de 190 à 232 Hz (moyenne 213), 6,5 à 7,9 syllabes/s.
- Règle de choix : après le choix du texte exact, mesurer la hauteur médiane et le débit de **toutes** les phrases ; toute prise à plus de ±25 Hz de la médiane du film, ou hors 6 à 8 syllabes/s, se régénère. Remplacée par p24 (225 Hz, 6,3 syll./s).

## « Lushois » (28 nov.)

VoxCPM lit « lushois » « lu-ssois ». Écrire « louchois » dans le texte de la voix (affichage : « Lushois »). Contrôle : `phones.py` doit donner [l u ʃ w a].

## Vitesse maîtrisée (28 nov.)

- Ne jamais demander « posée », « calme », « douce » : la voix tombe à 4 syllabes/s et « fait la fille douce ». Consigne : « voix naturelle, directe et dynamique, débit vif et régulier, bien articulée, avec le sourire ».
- Pas de points de suspension dans le texte de la voix (ils la font traîner). Virgules et points nets.
- Choisir chaque prise aussi sur sa vitesse : 6 à 8 syllabes/s en général, un peu moins (5,5 à 6) sur une phrase d'appui (« Et pourtant… », « Fièrement… »), plus vif sur une énumération (« tu choisis, tu commandes… »). Jamais sous 5.

## Un nom propre au début d'une génération (28 nov.)

VoxCPM rate souvent le premier mot d'une génération quand c'est un nom propre (« Pit-ap, le commerce… » donne « Étape », « qui tapent »). Le générer enchaîné après une phrase (« Fièrement congolais. Pit-ap, le commerce, simplement. »).

- **Prononcer « Lubumbashi » (3 déc.)** : écrit « Lubumbashi », la voix de la sœur dit « Bombachi » (whisper entend « Allo Bombachi »). Écrire « À Louboumbachi » dans le texte donné à VoxCPM : 2 prises sur 3 sont entendues « à Lubumbashi ». Vérifier avec whisper sans `initial_prompt`.
