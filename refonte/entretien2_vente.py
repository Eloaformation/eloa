# page de vente du DEUXIÈME cours d'entretien : python3 entretien2_vente.py -> /home/claude/vente/entretien2/{page.js,index.html} (maquette). En ligne seulement après l'accord d'Olivier.
import json,re,os,sys
# espaces insécables françaises
NB=lambda s:re.sub(r'« ','«\u00a0',re.sub(r"([A-Za-zÀ-ÿ’0-9»)…]) ([?!»:;])(?=[\s<'\"`)]|$)",'\\1\u00a0\\2',s))
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
ICI='/home/claude/eloa10/refonte/'
P={x['v']:x for x in json.load(open(ICI+'membres-public.json')) if x.get('v')}
N=dict(zip([48,49,50,51,52,53,54,55,56,57,73,74,75,76,77,78,79,80,81,82],['Dernière ligne','COUNT DISTINCT','Sous-requête','Auto-jointure','Ex æquo','MAX et HAVING','LIKE et NULL','Dates et NULL','AND et OR','MIN par groupe','OVER','Fusion de périodes','NTILE','Séries','ROW_NUMBER','LAG','CTE récursive','Arbre et sommes','Remise à plat','FIRST_VALUE']))
ty=lambda s:NB(s.replace("'","’"))
def ligne(n):
    x=P[f'exercice-{n}'];return [ty(x['t']),ty(x['q']),N.get(n,''),'',x['tu'].replace('2026-','')]
E=[ligne(n) for n in range(48,73)];X=[ligne(n) for n in range(73,98)]
assert len(E)==len(X)==25
s=open(ICI+'entretien_vente.py',encoding='utf-8').read()
CSS=re.search(r"CSS='''(.*?)'''",s,re.S)[1].replace('--ent:#bf5209','--ent:#2a44b8').replace('--exp:#b01e36','--exp:#a8420a')
CSS+='''
.une .b{background:var(--or)}.une .b:hover{background:#bf3c16}
.pre{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:60px;align-items:center}.pre h2{font-size:clamp(30px,3.6vw,46px)}.pre p{margin-top:14px;font-size:20px;color:var(--gris)}.pre video{display:block;width:100%;aspect-ratio:16/9;border-radius:8px;background:var(--nuit)}.pre small{display:block;font-size:16px;color:var(--gris);margin-top:10px}
.prem{background:var(--ent);color:#fff}.prem .w{display:grid;grid-template-columns:1fr 1fr;gap:3px;padding-block:0}.prem a,.prem div>div{display:block}.prem .p{padding:44px 40px 44px 0}.prem .p+.p{padding-left:40px;border-left:2px solid #ffffff38}.prem h2{font-size:28px}.prem p{margin-top:8px;font-size:19px}.prem a{display:inline-flex;min-height:44px;align-items:center;margin-top:10px;font-weight:600;text-underline-offset:5px}
@media(max-width:860px){.pre{grid-template-columns:1fr;gap:26px}.prem .w{grid-template-columns:1fr}.prem .p{padding:32px 0}.prem .p+.p{padding-left:0;border-left:0;border-top:2px solid #ffffff38}}
'''
JS=s[s.index("JS=r'''")+7:s.index("HMJ=open")];JS=JS[:JS.rindex("'''")]
def ch(a,b,n=1):
    global JS
    assert JS.count(a)>=1,a[:80]
    JS=JS.replace(a,b)
i=JS.index("const ID=");j=JS.index('\n',i)
JS=JS[:i]+"const BUY='@BUY@';"+JS[j:]
i=JS.index('const PIEGE=');j=JS.index("\nR.innerHTML",i)
JS=JS[:i]+r'''const PIEGE="SELECT nom\nFROM fichiers\nWHERE nom LIKE 'tmp_%';",BON="SELECT nom\nFROM fichiers\nWHERE nom LIKE 'tmp[_]%';";'''+JS[j:]
i=JS.index('<div class="page">');j=JS.index('</div>`;\nsec.before(h)',i)
JS=JS[:i]+'''<div class="page"><section class="une"><div class="w"><div class="gau"><h1>50 nouveaux exercices pour ton entretien SQL Server</h1><p class="so">Aucun n’est dans le premier cours. Tu tapes ta requête, elle est corrigée tout de suite, et une vidéo te montre la solution pas à pas.</p><div class="ach"><a class="b" href="${BUY}">M’inscrire au cours</a><b>50 $</b><span>une seule fois, accès à vie</span></div><p style="margin-top:14px"><a href="https://cours.eloaformation.com/p/join" style="display:inline-block;padding:8px 0;color:#fff;text-decoration:underline;text-underline-offset:5px;font-weight:500">Ou 3 jours gratuits, avec l’abonnement</a></p><div class="mec"><canvas id="hm" width="880" height="632" aria-hidden="true"></canvas><p class="bul" id="bul" aria-hidden="true">Je peux tout effacer, là ?</p></div></div>
<div class="lab"><div class="q"><h2>Trouve les fichiers qui commencent par « tmp_ »</h2><p>On va les effacer. Cette requête en prend deux de trop : lance-la, puis corrige-la.</p>${tab(['nom','taille'],[['tmp_ventes.csv',120],['tmp_clients.csv',80],['tmpl_facture.docx',45],['tmp2026.csv',300],['ventes.csv',210]])}</div><div class="ed"><textarea id="q" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Ta requête SQL"></textarea><div class="bas"><button class="b" id="go">Exécuter</button><button class="lien" id="ind">Un indice</button><button class="lien" id="sol">La solution</button></div></div><div class="ret" id="ret" aria-live="polite"><p>Le résultat s’affiche ici.</p></div></div></div></section>
<section class="s"><div class="w pre"><div><h2>La solution, en vidéo, pour les 50</h2><p>On part de l’erreur que tout le monde fait. On la corrige, ligne après ligne, et on finit par ce qu’il faut retenir.</p><p>Environ une minute par exercice. L’énoncé aussi est en vidéo.</p></div><div><video controls preload="none" playsinline poster="${BASE}@VID@.jpg" src="${BASE}@VID@.mp4"></video><small>Un exemple : la solution d’un exercice gratuit, « Ils n’ont parrainé personne ».</small></div></div></section>
<section class="s" style="background:var(--fond)"><div class="w"><h2>Les 50 exercices</h2><p class="so">Des demandes de bureau, avec leurs tables. Les plus classiques d’abord, puis ceux qui font hésiter les habitués.</p>
<div class="niv e1" style="--n:5"><header><h3>Niveau Entretien</h3><span>25 exercices. La question a l’air simple, le piège est dedans.</span></header><ul>${ENT.map(tuile).join('')}</ul></div><div class="niv e2" style="--n:5"><header><h3>Niveau Expert</h3><span>25 exercices. Périodes, séries, trajets, soldes.</span></header><ul>${EXP.map(tuile).join('')}</ul></div></div></section>
<section class="s"><div class="w duo"><div><h2>Une correction qui t’explique le piège</h2><ol class="etp"><li><b>Tu lis la situation</b><span>Ou tu regardes l’énoncé en vidéo, une trentaine de secondes.</span></li><li><b>Tu écris ta requête</b><span>Dans la page, sans rien installer. Tu recommences autant que tu veux.</span></li><li><b>Tu regardes la solution</b><span>La requête expliquée, le piège à éviter, et la vidéo.</span></li></ol></div>
<div class="cor" style="background:var(--fond)"><h3>La correction de l’exercice du haut</h3><pre>${H(BON)}</pre><ul><li><b>Le piège :</b> dans un LIKE, le tiret du bas ne veut pas dire « tiret du bas ». Il veut dire « n’importe quel caractère ».</li><li><b>Donc</b> « tmp_% » accepte aussi tmpl_facture.docx et tmp2026.csv.</li><li><b>[_]</b> entre crochets, SQL Server cherche enfin le vrai tiret du bas.</li></ul><p class="dit" style="background:#fff"><b>À dire au recruteur :</b> « Avant un DELETE, je lance toujours le même WHERE dans un SELECT. »</p></div></div></section>
<section class="prem"><div class="w"><div class="p"><h2>Tu n’as pas fait le premier cours ?</h2><p>50 autres exercices, 25 Entretien et 25 Expert. Tu peux commencer par l’un ou par l’autre.</p><a href="https://cours.eloaformation.com/eda0ae74-80f0-441c-b0d6-2c16261b0672">Voir le premier cours</a></div><div class="p"><h2>Tu préfères essayer avant ?</h2><p>Dix exercices de ces deux niveaux sont gratuits, avec leur solution en vidéo.</p><a href="https://exercices.eloaformation.com/#exercice-1" target="_blank" rel="noopener">Faire un exercice gratuit</a></div></div></section>
<section class="s"><div class="w prof"><img src="${BASE}olivier.jpg" alt="Olivier Thuillier"><div><h2>Olivier Thuillier</h2><p>Plus de 20 ans de bases de données sur le terrain : référent technique à Canal+, 6 ans sur l’antenne de TF1, et plus de 10 certifications Microsoft.</p></div></div></section>
<section class="fin"><div class="w"><div><h2>Le jour de l’entretien, la question ne sera pas nouvelle.</h2><p>50 exercices, 50 solutions en vidéo, 50 $, accès à vie.</p></div><a class="b" href="${BUY}">M’inscrire au cours</a></div></section>'''+JS[j:]
ch("moteur=()=>ch||=new Promise(","moteur=()=>ch||=self.initSqlJs?self.initSqlJs():new Promise(")
ch('https://exercices.eloaformation.com/#exercice-10" target','https://exercices.eloaformation.com/#exercice-1" target')
ch('Fais cet exercice <a','Essaie un exercice <a')
i=JS.index('if(db)db.close()');j=JS.index("$('#go').onclick",i)
JS=JS[:i]+r'''if(db)db.close();db=new S.Database();db.create_function('LEFT',(s,n)=>s===null?null:String(s).slice(0,n));db.create_function('CHARINDEX',(a,b)=>String(b).toLowerCase().indexOf(String(a).toLowerCase())+1);db.run("CREATE TABLE fichiers(nom,taille);INSERT INTO fichiers VALUES('tmp_ventes.csv',120),('tmp_clients.csv',80),('tmpl_facture.docx',45),('tmp2026.csv',300),('ventes.csv',210)");
// les crochets de SQL Server : LIKE 'tmp[_]%'
const t2=q.value.replace(/\bLIKE\s+N?'([^']*)'(?!\s*ESCAPE)/gi,(m,a)=>/\[[_%]\]/.test(a)?"LIKE '"+a.replace(/\[([_%])\]/g,'\\$1')+"' ESCAPE '\\'":m);
let r;if(/\b(delete|update|insert|drop|truncate|alter)\b/i.test(q.value))return dit('Doucement !'),dire(ROUGE,'On n’efface rien pour l’instant.','Trouve d’abord les bons fichiers, avec un SELECT.');try{r=db.exec(t2).pop()}catch(e){dire(ROUGE,'La base ne comprend pas cette requête.','Son message : '+H(e.message));return}
if(!r)return dit('Plus rien du tout ?'),dire(ROUGE,'Zéro ligne.','Il devrait y avoir deux fichiers. Essaie encore.');
const n=r.values.map(v=>v.map(String).join('|')).sort().join(),t=tab(r.columns,r.values.slice(0,6)),B=['tmp_clients.csv','tmp_ventes.csv'];
if(n===B.join())dit('Ouf. Rien de perdu !'),dire(VERT,'C’est juste !','Seulement les deux bons fichiers. Il t’en reste 50 à faire dans le cours.',t);else if(r.values.length===2&&B.every(x=>n.includes(x)))dire(VERT,'Presque : ce sont les bons fichiers.','On te demande seulement la colonne nom.',t);else dit(r.values.length>2?'Stop ! N’efface rien !':'Hmm, il en manque.'),dire(ROUGE,r.values.length===4?'Quatre fichiers. Deux de trop.':'Pas encore.','On veut seulement tmp_ventes.csv et tmp_clients.csv.',t)};
'''+JS[j:]
i=JS.index("$('#ind').onclick");j=JS.index("$('#sol').onclick",i)
JS=JS[:i]+"$('#ind').onclick=()=>dire(BLEU,'L’indice','Dans un LIKE, le signe <code>_</code> remplace n’importe quel caractère. Pour chercher le vrai signe, SQL Server le veut entre crochets.');"+JS[j:]
ch("ac:'#ffd9a8'","ac:'#ffd166'")
ch('#page_header section{background-color:#bf5209!important}#page_header [data-eloa]{background-color:#1b2550!important','#page_header section{background-color:#2a44b8!important}#page_header [data-eloa]{background-color:#d9481f!important')
JS=NB(JS)
HMJ=open('/home/claude/cours/homme.js').read()
def page(base,buy,vid):
    return "// 50 nouveaux exercices, entretien SQL Server (25/12/2026), affichée à la place des sections Podia\n(()=>{if(document.getElementById('eloa-cours'))return;\nconst BASE="+base+";\nconst CSS="+D(CSS)+",ENT="+D(E)+",EXP="+D(X)+";\n"+HMJ+"\n"+JS.replace('@BUY@',buy).replace('@VID@',vid)+"\n})();\n"
O='/home/claude/vente/entretien2/';os.makedirs(O,exist_ok=True)
open(O+'page.js','w').write(page("''",'#','solution'))
T='50 nouveaux exercices, entretien SQL Server'
open(O+'index.html','w').write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{T}</title><meta name="claude:search" content="Maquette de la page de vente du deuxième cours d'entretien SQL Server d'ELOA Formation. Le visiteur corrige une vraie requête dans la page, regarde un exemple de solution en vidéo, puis parcourt les 50 exercices. Bleu et orange, avec un personnage dessiné."><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{{margin:0;background:#fff}}#page_header section{{color:#fff;font:500 18px Jost,"Century Gothic",system-ui,sans-serif}}#page_header div{{width:min(1240px,100% - 40px);margin:auto;padding:16px 0;display:flex;gap:8px 28px;align-items:center}}#page_header b{{font-size:30px;margin-right:auto}}#page_header em{{font-style:normal;background:#d9481f;border-radius:6px;padding:10px 18px}}@media(max-width:640px){{#page_header span{{display:none}}}}.couv{{background:#1b2550;padding:56px 0 64px;color:#fff;font:400 20px/1.5 Jost,"Century Gothic",system-ui,sans-serif}}.couv div{{width:min(1240px,100% - 40px);margin:auto}}.couv h2{{font-size:32px;margin:0 0 6px;line-height:1.1}}.couv p{{margin:0 0 22px;color:#dbe0f5}}.couv img{{display:block;width:100%;max-width:900px;border-radius:8px}}</style></head><body><div id="page_header"><section><div><b>ELOA.</b><span>Exercices</span><span>Les cours</span><em>Commencer</em></div></section></div><div class="page-sections"></div><section class="couv"><div><h2>La couverture du cours</h2><p>Cette partie est seulement dans la maquette. L’image s’affichera dans la liste des cours.</p><img src="couverture.jpg" alt="Couverture : Entretien SQL Server, la suite, 50 nouveaux exercices"></div></section><script src="sql-asm.js"></script><script src="page.js"></script></body></html>''')
