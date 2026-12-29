# Dépôt ELOA
- Carte du code (Graphify) : lire `carte/GRAPH_REPORT.md` avant d'explorer. Questions : `graphify explain "build.js" --graph carte/graph.json`.
- Installer : `pip install graphifyy`. Mettre à jour après un gros changement : `graphify update .`, puis copier graph.json et GRAPH_REPORT.md dans `carte/`. Code seulement, en local, sans tokens.
- Site d'exercices : sources dans `refonte/` (`node refonte/build.js` écrit `docs/index.html`), test obligatoire `refonte/melange.js`. Pages Podia : `docs/accueil/`.
- Dépôt public : jamais de code membre ni de solution réservée en clair.
- Défis des vidéos : `docs/defi/` (écrit à la main, sans build). `donnees.js` tient les 10 exercices gratuits, dans l'ordre des vidéos ; adresse `/defi/#N`. À la 11e vidéo, retirer le premier exercice et mettre son indice dans `D.retires={1:'indice'}` : la page renvoie alors vers la formation.
