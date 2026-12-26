# Met en ligne la page de vente du deuxième cours SQL Server (26/12/2026) : docs/accueil/c/entretien-2.js
exec(open('/home/claude/eloa10/refonte/entretien2_vente.py').read())
S='50-nouveaux-exercices-pour-reussir-votre-entretien-sql-server'
B="new URL('../',document.currentScript.src).href;{const lire=/[?&]lire\\b/.test(location.search),m=document.createElement('script');m.src=BASE+(lire?'lecteur.js?v=1':'membre.js?v=2');document.head.append(m);if(lire)return}"
open('/home/claude/eloa10/docs/accueil/c/entretien-2.js','w').write(page(B,'https://cours.eloaformation.com/'+S+'/buy','../video/solution-exercice-10').replace('affichée à la place','en ligne le 26/12, affichée à la place',1))
