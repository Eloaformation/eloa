# Dépôt ELOA
- Carte du code (Graphify) : lire `carte/GRAPH_REPORT.md` avant d'explorer. Questions : `graphify explain "build.js" --graph carte/graph.json`.
- Installer : `pip install graphifyy`. Mettre à jour après un gros changement : `graphify update .`, puis copier graph.json et GRAPH_REPORT.md dans `carte/`. Code seulement, en local, sans tokens.
- Site d'exercices : sources dans `refonte/` (`node refonte/build.js` écrit `docs/index.html`), test obligatoire `refonte/melange.js`. Pages Podia : `docs/accueil/`.
- Dépôt public : jamais de code membre ni de solution réservée en clair.
- Défis des vidéos : `docs/defi/` (sans build). Page sans défilement, voix et silhouette du recruteur, Management Studio flou dessiné sur un canvas derrière. `donnees.js` tient 20 exercices : les 10 premiers sont affichés et ont leur vidéo (`docs/defi/video/N.mp4`), les 11 à 20 ne s'ouvrent que par leur lien (`/defi/#12`), pour les posts YouTube déjà programmés. Sons dans `son/`. Calendrier et légendes : `studio/calendrier-defis.json` (vidéo 1 sortie le 29/12/2026 ; vidéos 2 à 10, du 30/12/2026 au 07/01/2027).
- Accueils animés (29/12/2026) : haut de `refonte/corps.html` (Management Studio sur canvas, exercice des croissants, code dans `refonte/py.js`), bandeau « Développeur ou DBA ? » dans `docs/accueil/accueil.js`. Couvertures YouTube des défis : `docs/defi/couv/`.
