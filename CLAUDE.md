# Dépôt ELOA
- Carte du code (Graphify) : lire `carte/GRAPH_REPORT.md` avant d'explorer. Questions : `graphify explain "build.js" --graph carte/graph.json`.
- Installer : `pip install graphifyy`. Mettre à jour après un gros changement : `graphify update .`, puis copier graph.json et GRAPH_REPORT.md dans `carte/`. Code seulement, en local, sans tokens.
- Site d'exercices : sources dans `refonte/` (`node refonte/build.js` écrit `docs/index.html`), test obligatoire `refonte/melange.js`. Pages Podia : `docs/accueil/`.
- Dépôt public : jamais de code membre ni de solution réservée en clair.
- Défis des vidéos : `docs/defi/` (sans build). `donnees.js` tient les 20 exercices, dans l'ordre des vidéos (une normale, une sport) ; adresse `/defi/#N`. La page montre 10 exercices et avance toute seule d'un exercice par jour à partir de la 11e vidéo (09/01/2027) ; un exercice sorti donne un indice et renvoie vers la formation. Pour la suite : ajouter les exercices 21 et plus dans `donnees.js`, avec leurs sons dans `son/`. Calendrier et légendes : `studio/calendrier-defis.json`.
