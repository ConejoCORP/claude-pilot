# Changelog

Chaque version publiée avec `uv run python release.py X.Y.Z` reprend la section correspondante :
c'est ce texte que Claude Pilot affiche quand il propose la mise à jour.

## 1.0.14

- **Dictée quasi instantanée** : chaque phrase apparaît d'un seul coup, courte ou longue, au lieu de défiler lettre
  par lettre dans certaines applis. Elle passe par le presse-papiers, qui retrouve juste après ce que tu avais copié.
- **La barre de dictée ne disparaît plus toute seule** : fini l'arrêt après 20 secondes de silence. Elle reste
  jusqu'à ce que tu rappuies sur le raccourci ou cliques sur Stop. Pense à l'arrêter : le micro écoute tant qu'elle
  est là.

## 1.0.13

- **Dictée réparée dans le Bloc-notes de Windows 11** : la phrase était bien comprise mais s'écrivait en
  « ssssss ». Le texte s'y insère maintenant directement là où est ton curseur, sans passer par le clavier ni
  toucher à ton presse-papiers. Rien ne change dans les autres applis.

## 1.0.12

- **Raccourcis clavier activables ou désactivables** : dans les Réglages, une case « Activé » à côté de chaque
  raccourci (Démarrer / terminer, Capturer, Dictée). Décochée, la touche n'est plus réservée par Claude Pilot et
  redevient libre pour tes autres applis. Recoche-la et le même raccourci revient. Sans raccourci, utilise les
  boutons de la fenêtre, ou un clic sur l'icône de la dictée près de l'horloge.

## 1.0.11

- **Pause dans la dictée** : passe la souris sur la barre de dictée, un bouton Pause apparaît à côté de Stop. En
  pause, le micro n'écoute plus rien et la phrase commencée s'écrit tout de suite. Le bouton lecture reste affiché
  pour reprendre, et la pause ne compte pas dans les 20 secondes de silence qui arrêtent la dictée.

## 1.0.10

- **Barre de dictée déplaçable** : glisse-la où tu veux, elle revient au même endroit aux prochaines dictées
  (sur l'écran où tu travailles). Double-clic dessus pour la remettre en bas. Pendant que tu la déplaces, le
  texte continue d'aller là où est ton curseur.
- **Nouvelle icône**, plus simple : juste l'onde de voix.

## 1.0.9

- **Dictée partout avec Maj+Win+H** : dans n'importe quelle appli, appuie sur le raccourci et parle. Chaque
  phrase s'écrit là où est ton curseur dès que tu marques une pause, avec le même moteur que Claude Pilot.
  Rappuie pour arrêter, ou tais-toi 20 secondes.
- Elle tourne en arrière-plan, lancée avec Windows, et ne consomme rien entre deux dictées : micro coupé, et le
  moteur se libère après 10 minutes (réglable dans Réglages → Dictée). Si le moteur doit se recharger, parle
  quand même : le texte arrive dès qu'il est prêt. Claude Pilot te la propose au premier lancement.

## 1.0.8

- **Micro surveillé** : si Windows change de micro par défaut (une carte d'acquisition rebranchée, par exemple),
  Claude Pilot te le dit au lancement et propose de garder ton micro habituel en un clic. Avant, il enregistrait
  du silence sans rien dire, et la transcription semblait ne plus marcher.
- La liste Micro affiche le vrai nom du micro par défaut de Windows, un micro choisi puis débranché est signalé,
  et l'alerte « le micro ne capte rien » arrive au bout de 4 secondes au lieu de 8.

## 1.0.7

- **Importer un audio ou une vidéo** déjà enregistré : mp3, m4a, wav, mp4, mkv, mov… Bouton sous « Démarrer un
  retour », ou glisse le fichier sur la fenêtre. Il est transcrit comme un retour, et le message pour Claude Code
  est copié. Pour une vidéo, les images sont prises aux mêmes mots qu'en direct (« regarde », « capture »…), et
  s'il n'y en a aucun, une image toutes les 30 secondes environ.
- **Créer un zip** d'un retour : `retour.md` et ses captures. Le zip est copié : colle-le (Ctrl+V) dans un chat,
  un mail ou un dossier.

## 1.0.6

- **« là » ne prend plus de capture** : trop courant à l'oral, il en déclenchait à tout bout de champ. « regarde »,
  « tu vois », « ici » et « capture » restent. Tu peux toujours le remettre dans Réglages → Captures.

## 1.0.5

- **« Démarrer un retour » en haut à gauche**, au-dessus de la liste de tes retours : le nouveau retour vient
  s'y ajouter. Pendant l'enregistrement, ce bouton devient « Terminer le retour », et le bandeau avec Capturer,
  Pause et le chrono n'apparaît qu'à ce moment-là : plus de place pour lire tes retours le reste du temps.

## 1.0.4

- **Plus de cercle rouge autour de la souris** sur les captures : l'IA pouvait le prendre pour un élément de
  l'écran. Il reste disponible en option : Réglages → Captures → « Entourer ma souris en rouge ».

## 1.0.3

- **Mise à jour depuis l'appli réparée** : elle s'arrêtait sur « Claude Pilot est ouvert », alors que l'appli
  était bien fermée. L'installateur, lancé depuis le dossier de l'appli, empêchait lui-même de le remplacer.

Si tu passes directement de la 1.0.1 à cette version, tu as aussi les nouveautés de la 1.0.2 :

- « tu vois », « là » et « ici » capturent l'écran, seulement s'il a changé ou si la souris a bougé.
- « Retire la capture » (ou annule, supprime, efface…) retire la dernière capture et disparaît du texte.
- Clique sur une capture dans la fenêtre pour la voir en plein écran.

## 1.0.2

- **Nouveaux mots pour capturer** : « tu vois », « là » et « ici », en plus de « capture » et « regarde ». Ce sont
  des mots de tous les jours : ils restent dans le texte et ne capturent que si l'écran ou la souris ont bougé
  depuis la dernière capture. Un « regarde » juste après un « là » garde le moment du « regarde ».
- **« Retire la capture »** retire bien la dernière capture, comme « annule », « supprime » ou « efface la
  capture (d'écran) ». Avant, cette phrase en prenait une nouvelle. Les commandes disparaissent entièrement du
  texte, même quand le mot « capture » est mal reconnu.
- **Parler d'une capture n'en prend plus** : « comme sur la capture d'avant » reste tel quel dans le texte.
- **Captures en grand** : clique sur une capture dans la fenêtre pour l'afficher en plein écran, puis passe aux
  autres avec les flèches ou la molette. Échap ou un clic pour fermer.

## 1.0.1

- **Désinstallation corrigée** : elle pouvait s'arrêter sur certains fichiers du Python privé (chemins de
  plus de 260 caractères, raccourci de dossier créé par uv) et laisser le dossier d'installation en place.

## 1.0.0

Première version publique.

- **Retours vocaux pour Claude Code** : tu parles en montrant ton écran, la transcription arrive phrase par
  phrase, et chaque capture est placée au mot près (`[C2 · 0:31]`). À l'arrêt, le message est copié :
  `Ctrl+V` dans Claude Code, et il lit le texte puis chaque capture.
- **Captures** au raccourci (`F8`), au bouton ou à la voix (« capture », « screen », « regarde » à
  l'impératif). Une « boîte noire » garde les dernières secondes d'écran : la capture vocale prend l'image
  du moment exact du mot. Seul l'écran sous la souris est capturé, avec la souris entourée en rouge.
- **Commandes vocales** : « annule la capture », « point suivant ».
- **Transcription locale** avec trois moteurs au choix : Parakeet TDT v3 (par défaut), Whisper large-v3 et
  Whisper large-v3 turbo, sur carte graphique NVIDIA ou sur processeur. Comparaison et retranscription
  d'un retour dans Réglages → Transcription.
- **Fenêtre** avec transcription en direct, miniatures, historique des retours et test du micro ; barre
  flottante invisible dans les captures pendant l'enregistrement.
- **Bruitages** discrets pour suivre chaque action.
- **Commande `/retour`** pour Claude Code, à installer depuis les Réglages.
- **Installateur** qui récupère la dernière version, et **mises à jour** proposées au lancement avec ce
  changelog.
