"""Écrit docs/exercices-sql/ et docs/exercices-python/ (et docs/exercices-python-ia/ avec IA=1, en attente) : les exercices gratuits, avec énoncé, solution et résultat lisibles par Google.
Lit le site construit (docs/index.html) : le relancer après node build.js. Seuls les exercices gratuits (sans niv) y passent.
SQLJS=dossier contenant sql-wasm.js et sql-wasm.wasm."""
import http.server,threading,os,re,html
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SQLJS=os.environ['SQLJS'];h=html.escape
class Q(http.server.SimpleHTTPRequestHandler):
  def __init__(s,*a,**k):super().__init__(*a,directory=R+'/docs',**k)
  def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);g=b.new_page()
  g.route('**/cdnjs.cloudflare.com/**',lambda r:r.fulfill(path=SQLJS+'/'+r.request.url.split('/')[-1]))
  g.goto(f"http://127.0.0.1:{sv.server_port}/");g.wait_for_function("typeof db!='undefined'&&db");g.wait_for_timeout(1500)
  D=g.evaluate("""()=>{const lit=()=>{const t=document.querySelector('#res table');return t?[...t.rows].map(r=>[...r.cells].slice(t.rows[0].cells[0].textContent?0:1).map(c=>c.textContent)):null};
   const un=k=>{const e=EX[k];go(k);const j=S0.indexOf(k),lien=j>=0?'#echauffement-'+(j+1):k<2?'#exercice-'+(k+1):k<6?'#defi-'+(k-2):'#exercice-'+(k-190);q.value=e.s;run();const res=lit(),ok=msg.textContent.startsWith("C'est juste");
    const T=e.tbls.map(n=>{q.value='SELECT * FROM '+n;run();return[n,lit()]});return{k,lien,ok,t:e.t,c:e.c,d:e.d,h:e.h,s:e.s,x:e.x,lv:e.lv,res,T,bon:e.lk,cours:e.lkn}};
   let i=0;return[...ECH.map(t=>[t[0],t[1].map(()=>un(S0[i++]))]),["Questions d'entretien",[0,1,200,201,204].map(un)],["Niveau expert",[3,4,5,205,207].map(un)]]}""")
  P=g.evaluate("""()=>{const un=k=>{const e=EX[k];return{lien:k<1000?'#python-'+(k-21):k<2000?'#python-'+(k-1000):'#ia-'+(k-2000),t:e.t,c:e.c,d:e.d,data:e.data,s:e.s,x:e.x,res:e.tests[0]}},de=(a,n)=>Array.from({length:n},(_,i)=>un(a+i));
   return{py:[...PTH.map((t,i)=>[t,de(1006+i*5,5)]),["Questions d'entretien",[22,23,24,1056,1057].map(un)],["Niveau expert",de(1103,5)]],ia:[["Questions d'entretien",[2055,2062,2066,2098,2099].map(un)],["Niveau expert",de(2101,5)]]}}""");b.close()
N=sum(len(t[1]) for t in D);assert N==60 and all(e['ok'] and e['res'] and e['lien'] for t in D for e in t[1]),[(e['t'],e['ok'],bool(e['res']),e['lien']) for t in D for e in t[1] if not(e['ok'] and e['res'] and e['lien'])]
tab=lambda r,n='':'<div class="tb"><table>'+(f'<caption>{h(n)}</caption>' if n else '')+'<tr>'+''.join(f'<th>{h(c)}' for c in r[0])+''.join('<tr>'+''.join(f'<td>{h(c)}' for c in l) for l in r[1:])+'</table></div>'
INTRO={'Choisir des colonnes':"SELECT, DISTINCT et les calculs simples : tu choisis ce que la requête affiche.",'Filtrer les lignes':"WHERE, AND, OR, IN, LIKE et NULL : tu gardes seulement les lignes utiles.",'Trier et limiter':"ORDER BY et TOP : tu ranges le résultat, et tu gardes les premiers.",'Compter et regrouper':"COUNT, SUM, AVG, GROUP BY et HAVING : tu passes des lignes aux totaux.",'Relier les tables':"INNER JOIN et LEFT JOIN : tu lis plusieurs tables à la fois.","Questions d'entretien":"Les pièges classiques d'un recruteur : jointures, NULL et totaux faussés.",'Niveau expert':"Fonctions de fenêtre, cumuls, médiane : ce qu'on demande à un profil confirmé."}
ID=lambda t:re.sub(r'[^a-z]+','-',t.lower().replace('é','e').replace("d'",''))
vues=[];corps='';n=0
for t,l in D:
  corps+=f'<section id="{ID(t)}"><h2>{h(t)}</h2><p class="in">{INTRO[t]}</p>'
  if t in list(INTRO)[:5]:
    T=[x for e in l for x in e['T']];neuf=[]
    for x in T:
      if x[0] not in [y[0] for y in neuf]:neuf.append(x)
    corps+='<details class="don"'+(' open' if not n else '')+'><summary>Voir les tables utilisées</summary><div class="tbs">'+''.join(tab(x[1],x[0]) for x in neuf)+'</div></details>'
  for e in l:
    n+=1;src='' if t in list(INTRO)[:5] else '<div class="tbs">'+''.join(tab(x[1],x[0]) for x in e['T'])+'</div>'
    corps+=f'''<article id="ex{n}"><h3><span>{n}</span>{h(e['t'])}</h3><p>{e['c']} <strong>{e['d']}</strong></p>{src}<p class="ac"><a href="/{h(e['lien'])}">Écrire ma requête</a></p>
<details><summary>Voir la solution</summary><pre>{h(e['s'])}</pre>{tab(e['res'],'Résultat')}<ul>{''.join(f'<li>{x}</li>' for x in e['x'])}</ul></details></article>'''
  corps+='</section>'
def ecrit(DOS,TITRE,DESC,H1,INTRO1,D,corps,FIN,NAV):
 page=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITRE} | ELOA</title><meta name="description" content="{DESC}"><link rel="canonical" href="https://exercices.eloaformation.com/{DOS}/">
<meta property="og:title" content="{TITRE}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://exercices.eloaformation.com/defi/couv/large-01.jpg">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BNPSP28VW4"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-BNPSP28VW4')</script>
<style>@font-face{{font-family:Jost;src:url(../polices/jost.woff2) format("woff2");font-weight:100 900;font-display:swap}}@font-face{{font-family:JBM;src:url(../polices/mono.woff2) format("woff2");font-weight:100 800;font-display:swap}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;font:400 18px/1.55 Jost,"Century Gothic",system-ui,sans-serif;color:#1b2550;background:#fff}}h1,h2,h3,p{{margin:0}}.l{{width:min(860px,calc(100% - 36px));margin:auto}}
header{{background:#0b0d12;color:#fff;padding:18px 0 56px}}header nav{{display:flex;gap:22px;align-items:center;flex-wrap:wrap}}header a{{color:#fff;text-decoration:none;font-weight:600}}header nav a:first-child{{font-size:24px;font-weight:700;margin-right:auto}}
h1{{font-size:clamp(46px,8.4vw,92px);line-height:.93;letter-spacing:-.035em;font-weight:800;margin-top:52px;text-wrap:balance}}header p{{font-size:21px;margin-top:22px;max-width:34em;color:#d5d9e3}}.go{{display:inline-block;background:#d9481f;padding:14px 26px;border-radius:8px;margin-top:26px;font-size:19px}}
.som{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:0 32px;padding:34px 0 0;margin:0 auto;list-style:none}}.som a{{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid #dfe2ec;color:inherit;text-decoration:none;font-weight:600}}.som a:hover{{color:#d9481f}}.som i{{font-style:normal;color:#555d7c;font-weight:400}}
section{{padding-top:64px}}h2{{font-size:clamp(32px,5vw,46px);line-height:1.05;letter-spacing:-.025em}}.in{{color:#555d7c;margin-top:10px;font-size:20px}}article{{padding:34px 0 30px;border-bottom:1px solid #dfe2ec;scroll-margin-top:12px}}h3{{font-size:25px;line-height:1.15;display:flex;gap:14px;margin-bottom:10px}}h3 span{{color:#d9481f;min-width:1.2em}}
.ac{{margin-top:14px}}.ac a{{color:#b93a15;font-weight:600;text-underline-offset:5px}}summary{{cursor:pointer;font-weight:600;padding:10px 0;min-height:44px}}pre{{font:500 16px/1.6 JBM,ui-monospace,Consolas,monospace;font-variant-ligatures:none;background:#141a38;color:#fff;padding:18px 20px;border-radius:10px;overflow-x:auto;margin:6px 0 16px}}
.tbs{{display:flex;flex-wrap:wrap;gap:14px 30px;margin:14px 0 6px}}.tb{{overflow-x:auto;max-width:100%}}table{{border-collapse:collapse;font-size:16px}}caption{{text-align:left;font-weight:600;padding-bottom:4px}}td,th{{text-align:left;padding:5px 18px 5px 0;border-bottom:1px solid #dfe2ec}}th{{color:#555d7c;font-weight:600}}li{{margin-top:6px}}ul{{padding-left:20px}}.don{{margin-top:14px}}.cl{{background:#f3f5fb;color:#1b2550}}code{{font:500 16px JBM,ui-monospace,monospace}}
.fin{{background:#0b0d12;color:#fff;margin-top:72px;padding:56px 0 64px}}.fin p{{margin-top:14px;font-size:20px;color:#d5d9e3;max-width:34em}}.fin a{{color:#fff;font-weight:600}}a.go{{color:#fff;text-decoration:none}}@media(max-width:560px){{header nav{{gap:6px 13px;font-size:16px}}}}:focus-visible{{outline:3px solid #ff8a5c;outline-offset:3px}}</style></head><body>
<header><div class="l"><nav aria-label="Menu"><a href="/">ELOA.</a><a href="/defi/">Défis</a>{NAV}<a href="https://exercices.eloaformation.com/blog/">Blog</a><a href="https://cours.eloaformation.com/">Les cours</a></nav>
<h1>{H1}</h1><p>{INTRO1}</p><p>Écrits par Olivier Thuillier, DBA depuis 20 ans (Canal+, TF1).</p><a class="go" href="#ex1">Commencer l'exercice 1</a></div></header>
<main class="l"><ul class="som">{''.join(f'<li><a href="#{ID(t)}">{h(t)}<i>{len(l)}</i></a></li>' for t,l in D)}</ul>{corps}</main>
<div class="fin"><div class="l"><h2>Tu veux aller plus loin ?</h2>{FIN}</div></div></body></html>'''
 os.makedirs(f'{R}/docs/{DOS}',exist_ok=True);open(f'{R}/docs/{DOS}/index.html','w').write(page);print(DOS,sum(len(l) for _,l in D),len(page))
ESSAI='<p><a class="go" href="https://cours.eloaformation.com/p/join?essai=1">3 jours gratuits</a></p>';C='https://cours.eloaformation.com/'
nav=lambda *l:''.join(f'<a href="/{d}/">{t}</a>' for d,t in l);SQL,PYT,IA=('exercices-sql','SQL'),('exercices-python','Python'),('exercices-python-ia','Python IA')
ecrit('exercices-sql','Exercices SQL corrigés : 60 requêtes gratuites en ligne',"60 exercices SQL corrigés et gratuits, du premier SELECT aux fonctions de fenêtre. Énoncé, solution expliquée, et tu tapes ta requête en ligne, sans rien installer.",'Exercices SQL corrigés',"60 exercices gratuits, du premier SELECT aux fonctions de fenêtre. Cherche d'abord, puis ouvre la solution. Tu peux aussi taper ta requête en ligne : elle est corrigée tout de suite.",D,corps,
 f'<p>150 exercices SQL, dont 90 réservés aux membres, et les cours SQL Server, PostgreSQL, MySQL, Oracle et Python en vidéo.</p>{ESSAI}<p><a href="{C}formation-sql-server">La formation SQL Server de 30 heures</a></p>',nav(PYT))
def corps_py(D):
 c='';n=0
 for t,l in D:
  c+=f'<section id="{ID(t)}"><h2>{h(t)}</h2>'
  for e in l:
   n+=1;c+=f'''<article id="ex{n}"><h3><span>{n}</span>{h(e['t'])}</h3><p>{e['c']} <strong>{h(e['d'])}</strong></p><pre class="cl">{h(e['data'])}</pre><p class="ac"><a href="/{e['lien']}">Écrire mon code</a></p>
<details><summary>Voir la solution</summary><pre>{h(e['s'])}</pre><p>Le résultat : <code>{h(e['res'][1])}</code></p><ul>{''.join(f'<li>{x}</li>' for x in e['x'])}</ul></details></article>'''
  c+='</section>'
 return c
assert [sum(len(l) for _,l in P[k]) for k in('py','ia')]==[60,10]
ecrit('exercices-python','Exercices Python corrigés : 60 exercices gratuits',"60 exercices Python corrigés et gratuits : calculs, texte, listes, dictionnaires, boucles, puis questions d'entretien. Solution expliquée, et tu codes en ligne.",'Exercices Python corrigés',"60 exercices gratuits, de la première fonction aux questions d'entretien. Cherche d'abord, puis ouvre la solution. Tu peux aussi écrire ton code en ligne : il est testé tout de suite.",P['py'],corps_py(P['py']),
 f'<p>150 exercices Python, dont 90 réservés aux membres, et les cours Python et SQL en vidéo.</p>{ESSAI}<p><a href="{C}python-debutant">La formation Python pour débutants</a></p>',nav(SQL))
if os.environ.get('IA'):ecrit('exercices-python-ia','Exercices Python IA corrigés : RAG, agents, softmax',"10 exercices Python et IA corrigés et gratuits : recherche de textes, agents, consigne cachée, softmax, température. Solution expliquée, et tu codes en ligne.",'Exercices Python IA corrigés',"10 exercices gratuits pour comprendre ce qui se passe dans une IA, en écrivant le code toi-même. Cherche d'abord, puis ouvre la solution. Ton code est testé en ligne, tout de suite.",P['ia'],corps_py(P['ia']),
 f'<p>100 exercices Python et IA, dont 90 réservés aux membres : RAG, agents, évaluation, modèles.</p>{ESSAI}',nav(SQL,PYT))
