import json,sys
sys.path.insert(0,'/home/claude/s17')
from plan import dit
def L(show,say=None,**k): return dict(show=show,say=dit(show,say),scene=k.pop('scene','corps'),**k)
def H(a,b=None): return L(a,b,scene='hook')
def T(h,W,r,t=''): return dict(t=t,h=h,W=W,r=r.split(';'))
def fin(mot,n): return [L('Mets la vidéo en pause, et écris ta requête !',pause=1,low=['pause']),L('La solution t’attend sur mon site d’exercices.',scene='cta'),L('Tu tapes ta requête, et elle est corrigée tout de suite, sans rien installer.',scene='cta'),L(f'C’est le défi numéro {n}. Le lien est en description !',f'C’est le défi numéro {mot}. Le lien est en description !',scene='cta'),L('Et donne-moi ton résultat juste en dessous, en commentaire !',scene='cta')]
W3=[150,330,400]
def P(a): return [T('id|nom|parrain_id',W3,a)]
V=[
dict(n=4,gros='90 %',petit='des devs y arrivent ?',slug='NOT_IN_NULL',titre='Ils n’ont parrainé personne',chips=['NOT IN','0 ligne'],sous='Où sont-ils passés ?',L=[
H('90 % des développeurs y arrivent ? Pas si sûr !','Quatre-vingt-dix pour cent des développeurs y arrivent ? Pas si sûr !'),H('Ta requête a l’air juste. Et pourtant, elle ne renvoie rien !'),
L('Voici tes clients. Certains ont été parrainés par un autre client.',g=P('1|Léa|NULL;2|Karim|1;3|Inès|1;4|Hugo|2;5|Nora|NULL'),low=['lab','Karim a été parrainé par Léa']),
L('Ton défi : affiche ceux qui n’ont parrainé personne.',low=['defi','Affiche les clients qui n’ont parrainé personne']),
L('À l’œil, c’est facile : Inès, Hugo, et Nora.',g=P('1|Léa|NULL:x;2|Karim|1:x;3|Inès|1:g;4|Hugo|2:g;5|Nora|NULL:g'),low=['lab','Trois clients']),
L('Mais avec NOT IN, le résultat est vide. Zéro ligne !','Mais avec notte ine, le résultat est vide. Zéro ligne !',g=P('1|Léa|NULL:x;2|Karim|1:x;3|Inès|1:x;4|Hugo|2:x;5|Nora|NULL:x'),low=['sql','SELECT nom FROM clients\nWHERE id [[NOT IN]] (\n  SELECT parrain_id\n  FROM clients);','LA REQUÊTE PIÈGE']),
L('Le coupable, c’est la case vide. Deux clients n’ont pas de parrain.',g=P('1|Léa|NULL:k;2|Karim|1;3|Inès|1;4|Hugo|2;5|Nora|NULL:k'),low=['lab','NULL, la case vide']),
L('Est-ce que 3 est différent d’une case vide ? SQL répond : je ne sais pas !','Est-ce que trois est différent d’une case vide ? Esse cu elle répond : je ne sais pas !',low=['lab','3 <> NULL : inconnu']),
L('L’indice : une autre façon de l’écrire n’a pas peur des cases vides.',low=['sql','SELECT c.nom FROM clients c\nWHERE NOT [[???]] (\n  SELECT 1 FROM clients f\n  WHERE ???);'])]+fin('quatre',4)),
dict(n=5,gros='ET TOI ?',petit='Même des pros se font avoir',slug='LEFT_JOIN_WHERE',titre='Le client qui disparaît',chips=['LEFT JOIN','?'],sous='Et pourtant, ils existent !',L=[
H('Même des pros se font avoir. Et toi ?'),H('Tu fais un LEFT JOIN, et des clients disparaissent quand même !','Tu fais un lefte djoïne, et des clients disparaissent quand même !'),
L('Quatre clients. Et leurs commandes, sur deux années.',g=[T('nom',[260],'Léa;Karim;Inès;Hugo','clients'),T('client|jour',[250,370],'Léa|2026-02-10;Léa|2026-06-01;Léa|2025-11-20;Karim|2025-08-14;Hugo|2026-12-31','commandes')],low=['lab','Inès n’a jamais commandé']),
L('Ton défi : le nombre de commandes de l’année, pour chaque client.',low=['defi','Affiche chaque client et son nombre de commandes en 2026']),
L('Karim et Inès doivent afficher zéro.',g=[T('nom|nb',[400,300],'Léa|2:g;Karim|0:g;Inès|0:g;Hugo|1:g')],low=['lab','Zéro, mais bien présents']),
L('Mais avec cette requête, ils ne sont plus là !',g=[T('nom|nb',[400,300],'Léa|2;Karim|0:k;Inès|0:k;Hugo|1')],low=['sql','FROM clients c\nLEFT JOIN commandes o\n  ON o.client_id = c.id\n[[WHERE o.jour >= \'2026-01-01\']]','LA REQUÊTE PIÈGE']),
L('Le filtre passe après la jointure, et il jette les lignes vides.',low=['lab','Le LEFT JOIN est annulé !']),
L('L’indice : la condition sur la date n’est pas au bon endroit. Où la mettre ?',g=[T('nom|nb',[400,300],'Léa|2;Karim|0:g;Inès|0:g;Hugo|1')],low=['sql','LEFT JOIN commandes o\n  ON o.client_id = c.id\n  [[???]]']),
L('Et attention au comptage : une ligne vide, ça compte pour un !',low=['lab','COUNT(*) ou COUNT(id) ?'])]+fin('cinq',5)),
dict(n=6,gros='60 s',petit='Tu tiens le pari ?',slug='TOTAL_MULTIPLIE',titre='Le total qui gonfle',chips=['150 €','300 € ?'],sous='Une jointure de trop',L=[
H('Soixante secondes pour trouver. Tu tiens le pari ?'),H('Ton rapport affiche 300 euros. Le client n’en a commandé que 150 !','Ton rapport affiche trois cents euros. Le client n’en a commandé que cent cinquante !'),
L('Une commande, avec deux lignes : 100 et 50.','Une commande, avec deux lignes : cent, et cinquante.',g=[T('commande|montant',[230,220],'1|100;1|50','lignes')],low=['lab','Total : 150 €']),
L('Et deux paiements : 60 et 40.','Et deux paiements : soixante, et quarante.',g=[T('commande|montant',[230,220],'1|100;1|50','lignes'),T('commande|montant',[230,220],'1|60;1|40','paiements')],low=['lab','Payé : 100 €']),
L('Tu relies tout d’un coup, et SQL fabrique quatre lignes !','Tu relies tout d’un coup, et esse cu elle fabrique quatre lignes !',g=[T('ligne|paiement',[380,380],'100|60:k;100|40:k;50|60:k;50|40:k')],low=['lab','2 × 2 = 4 lignes']),
L('Le total passe de 150 à 300. C’est faux !','Le total passe de cent cinquante à trois cents. C’est faux !',low=['big','300 €']),
L('Ton défi : affiche le total, ce qui est payé, et ce qui reste.',g=[T('total|payé|reste',[290,290,290],'150|100|50:g')],low=['defi','Affiche le total, le total payé et le reste à payer']),
L('L’indice : additionne d’abord. Et relie seulement après.',low=['sql','FROM commandes c\nJOIN ([[SELECT ???, SUM(???)\n      FROM lignes\n      GROUP BY ???]]) l\n  ON ???']),
L('Et non, enlever les doublons ne règle rien. Ça cache le problème !',low=['lab','DISTINCT n’est pas la solution'])]+fin('six',6)),
dict(n=7,gros='1 MOT',petit='Et pourtant, ça bloque',slug='SOLDE_ROWS_RANGE',titre='Le solde du compte',chips=['70','ou','120 ?'],sous='Le piège de la même date',L=[
H('Un seul mot à trouver. Et pourtant, ça bloque !'),H('Deux opérations le même jour, et ton solde devient faux !'),
L('Voici un compte en banque, avec quatre opérations.',g=[T('jour|montant|solde',[340,300,300],'2 janvier|+100|;5 janvier|−30|;5 janvier|+50|;9 janvier|−20|')],low=['lab','Deux opérations le 5 janvier']),
L('Ton défi : affiche le solde après chaque opération, comme à la banque.',low=['defi','Affiche le solde après chaque opération']),
L('Résultat attendu : 100, 70, 120, et 100.','Résultat attendu : cent, soixante-dix, cent vingt, et cent.',g=[T('jour|montant|solde',[340,300,300],'2 janvier|+100|100:g;5 janvier|−30|70:g;5 janvier|+50|120:g;9 janvier|−20|100:g')],low=['lab','Ligne après ligne']),
L('L’indice : une somme, avec OVER, qui avance dans l’ordre des dates.','L’indice : une somme, avec le mot oveur, qui avance dans l’ordre des dates.',low=['sql','SELECT jour, montant,\n  SUM(montant) [[OVER]] (\n    ORDER BY ???) AS solde\nFROM operations;']),
L('Mais regarde le 5 janvier : les deux lignes affichent 120. Faux !','Mais regarde le cinq janvier : les deux lignes affichent cent vingt. Faux !',g=[T('jour|montant|solde',[340,300,300],'2 janvier|+100|100;5 janvier|−30|120:k;5 janvier|+50|120:k;9 janvier|−20|100')],low=['lab','70 a disparu !']),
L('Par défaut, les lignes de la même date sont comptées ensemble.',low=['lab','Même date, même solde']),
L('Deuxième indice : un seul mot suffit, pour avancer ligne par ligne.',g=[T('jour|montant|solde',[340,300,300],'2 janvier|+100|100;5 janvier|−30|70:g;5 janvier|+50|120:g;9 janvier|−20|100')],low=['sql','SUM(montant) OVER (\n  ORDER BY jour, id\n  [[???]] UNBOUNDED PRECEDING)'])]+fin('sept',7)),
dict(n=8,gros='LE NIVEAU ?',petit='On va voir ça !',slug='MEDIANE',titre='Le salaire du milieu',chips=['4 667 €','?'],sous='Personne ne gagne ça !',L=[
H('Tu penses avoir le niveau ? On va voir ça !'),H('La moyenne te ment, et je vais te le prouver !'),
L('Trois salaires : 2 000, 3 000, et 9 000 euros.','Trois salaires : deux mille, trois mille, et neuf mille euros.',g=[T('nom|salaire',[400,400],'Léa|2 000;Karim|3 000;Inès|9 000')],low=['lab','Le service des ventes']),
L('La moyenne dépasse 4 600 euros. Mais personne ne gagne ça !','La moyenne dépasse quatre mille six cents euros. Mais personne ne gagne ça !',low=['big','4 667 €']),
L('La médiane, elle, prend le salaire du milieu.',g=[T('nom|salaire',[400,400],'Léa|2 000:x;Karim|3 000:g;Inès|9 000:x')],low=['lab','La médiane : 3 000 €']),
L('Ton défi : trouve le salaire du milieu, dans chaque service.',low=['defi','Affiche le salaire médian de chaque service']),
L('Et avec quatre salaires ? Tu prends la moyenne des deux du centre.',g=[T('nom|salaire',[400,400],'Hugo|3 000:x;Sami|3 500:g;Zoé|4 000:g;Nora|5 000:x')],low=['lab','La médiane : 3 750 €']),
L('L’indice : numérote les salaires, et compte-les en même temps.',low=['sql','ROW_NUMBER() OVER (\n  PARTITION BY ??? ORDER BY ???)\n[[COUNT(*) OVER (???)]]']),
L('Ensuite, garde la ligne du milieu, ou les deux. À toi de trouver la formule !',low=['lab','WHERE … ?'])]+fin('huit',8)),
dict(n=9,gros='STOP !',petit='Résous ça',slug='TROIS_MOIS_DE_SUITE',titre='Trois mois de suite',chips=['1','2','3'],sous='Sans en sauter un',L=[
H('Arrête de faire défiler, et résous ça !'),H('Trois achats, ce n’est pas trois mois de suite !'),
L('Léa achète en janvier, en février, et en mars. Trois mois de suite, bravo !',g=[T('client|janv.|fév.|mars|avril|mai',[210,155,155,155,155,155],'Léa|✔|✔|✔||:g')],low=['lab','Aucun trou']),
L('Hugo a trois achats aussi. Mais il saute un mois à chaque fois.',g=[T('client|janv.|fév.|mars|avril|mai',[210,155,155,155,155,155],'Léa|✔|✔|✔||;Hugo|✔||✔||✔:k')],low=['lab','Deux trous']),
L('Ton défi : trouve les clients qui ont acheté trois mois d’affilée.',low=['defi','Trouve les clients qui ont acheté 3 mois d’affilée']),
L('Compter ne suffit pas : ils ont trois achats tous les deux.',g=[T('client|janv.|fév.|mars|avril|mai',[210,155,155,155,155,155],'Léa|✔|✔|✔||;Hugo|✔||✔||✔')],low=['lab','COUNT(*) = 3, partout']),
L('L’indice : regarde deux lignes plus loin. Es-tu bien deux mois plus tard ?',g=[T('client|mois',[350,350],'Léa|1:a;Léa|2;Léa|3:a')],low=['sql','SELECT client, mois,\n  [[LEAD(mois, ???)]] OVER (\n    PARTITION BY ???\n    ORDER BY mois)\nFROM achats;']),
L('Mais voilà le piège : Inès achète deux fois en juin, et sa série disparaît !',g=[T('client|mois',[350,350],'Inès|5;Inès|6:k;Inès|6:k;Inès|7')],low=['lab','5, 6, 6, 7']),
L('Il faut donc faire le ménage, avant de chercher.',low=['lab','Une seule ligne par mois'])]+fin('neuf',9)),
dict(n=10,gros='CHICHE ?',petit='Il n’est pas facile',slug='PARETO_80',titre='Les produits qui font 80 %',chips=['50 %','30 %','…'],sous='Deux produits suffisent',L=[
H('Je te lance un défi. Et il n’est pas facile !'),H('Deux produits font 80 % de tes ventes. Lesquels ?','Deux produits font quatre-vingts pour cent de tes ventes. Lesquels ?'),
L('Cinq produits, et leur chiffre d’affaires.',g=[T('produit|total|part|cumul',[330,200,210,210],'Ordinateur|500||;Écran|300||;Casque|100||;Clavier|60||;Souris|40||')],low=['lab','1 000 € au total']),
L('L’ordinateur fait la moitié, et l’écran presque un tiers. À eux deux, presque tout !',g=[T('produit|total|part|cumul',[330,200,210,210],'Ordinateur|500|50 %|:g;Écran|300|30 %|:g;Casque|100|10 %|:x;Clavier|60|6 %|:x;Souris|40|4 %|:x')],low=['big','80 %']),
L('Ton défi : la part de chaque produit, et le pourcentage cumulé.',low=['defi','Affiche la part de chaque produit et le cumul']),
L('Le cumul doit arriver exactement à 100.','Le cumul doit arriver exactement à cent.',g=[T('produit|total|part|cumul',[330,200,210,210],'Ordinateur|500|50 %|50 %:g;Écran|300|30 %|80 %:g;Casque|100|10 %|90 %:g;Clavier|60|6 %|96 %:g;Souris|40|4 %|100 %:g')],low=['lab','Du plus gros au plus petit']),
L('L’indice : une somme avec OVER, et des parenthèses vides.','L’indice : une somme avec oveur, et des parenthèses vides.',low=['sql','total * 100.0\n  / SUM(total) [[OVER ()]] AS part']),
L('Elle met le total général sur chaque ligne, sans perdre le détail.',low=['lab','1 000 sur chaque ligne']),
L('Et attention aux nombres entiers : la division coupe les décimales !',low=['lab','100.0 et pas 100'])]+fin('dix',10))]
for v in V: v['mot']='DÉFI SQL'
json.dump(V,open('/home/claude/exo2/plan.json','w'),ensure_ascii=False,indent=0)
if __name__=='__main__':
    U=set()
    for v in V:
        print(v['n'],len(v['L']),round(sum(len(l['say']) for l in v['L'])/18.5+len(v['L'])*.45+5.5),'s');U|={l['say'] for l in v['L']}
    import re;print(len(U),'phrases');print({w for x in U for w in re.findall(r"\S*[A-Z]{2,}\S*|\S*\d\S*",x)})
