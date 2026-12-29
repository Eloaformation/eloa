"""Écrit docs/exercices-sql/index.html : les 60 exercices SQL gratuits, avec énoncé, solution et résultat lisibles par Google.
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
   let i=0;return[...ECH.map(t=>[t[0],t[1].map(()=>un(S0[i++]))]),["Questions d'entretien",[0,1,200,201,204].map(un)],["Niveau expert",[3,4,5,205,207].map(un)]]}""");b.close()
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
TITRE='Exercices SQL corrigés : 60 requêtes gratuites en ligne';DESC="60 exercices SQL corrigés et gratuits, du premier SELECT aux fonctions de fenêtre. Énoncé, solution expliquée, et tu tapes ta requête en ligne, sans rien installer."
page=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITRE} | ELOA</title><meta name="description" content="{DESC}"><link rel="canonical" href="https://exercices.eloaformation.com/exercices-sql/">
<meta property="og:title" content="{TITRE}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://exercices.eloaformation.com/defi/couv/large-01.jpg">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BNPSP28VW4"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-BNPSP28VW4')</script>
<style>@font-face{{font-family:Jost;src:url(../polices/jost.woff2) format("woff2");font-weight:100 900;font-display:swap}}@font-face{{font-family:JBM;src:url(../polices/mono.woff2) format("woff2");font-weight:100 800;font-display:swap}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;font:400 18px/1.55 Jost,"Century Gothic",system-ui,sans-serif;color:#1b2550;background:#fff}}h1,h2,h3,p{{margin:0}}.l{{width:min(860px,calc(100% - 36px));margin:auto}}
header{{background:#0b0d12;color:#fff;padding:18px 0 56px}}header nav{{display:flex;gap:22px;align-items:center;flex-wrap:wrap}}header a{{color:#fff;text-decoration:none;font-weight:600}}header nav a:first-child{{font-size:24px;font-weight:700;margin-right:auto}}
h1{{font-size:clamp(46px,8.4vw,92px);line-height:.93;letter-spacing:-.035em;font-weight:800;margin-top:52px;text-wrap:balance}}header p{{font-size:21px;margin-top:22px;max-width:34em;color:#d5d9e3}}.go{{display:inline-block;background:#d9481f;padding:14px 26px;border-radius:8px;margin-top:26px;font-size:19px}}
.som{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:0 32px;padding:34px 0 0;margin:0 auto;list-style:none}}.som a{{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid #dfe2ec;color:inherit;text-decoration:none;font-weight:600}}.som a:hover{{color:#d9481f}}.som i{{font-style:normal;color:#555d7c;font-weight:400}}
section{{padding-top:64px}}h2{{font-size:clamp(32px,5vw,46px);line-height:1.05;letter-spacing:-.025em}}.in{{color:#555d7c;margin-top:10px;font-size:20px}}article{{padding:34px 0 30px;border-bottom:1px solid #dfe2ec;scroll-margin-top:12px}}h3{{font-size:25px;line-height:1.15;display:flex;gap:14px;margin-bottom:10px}}h3 span{{color:#d9481f;min-width:1.2em}}
.ac{{margin-top:14px}}.ac a{{color:#b93a15;font-weight:600;text-underline-offset:5px}}summary{{cursor:pointer;font-weight:600;padding:10px 0;min-height:44px}}pre{{font:500 16px/1.6 JBM,ui-monospace,Consolas,monospace;font-variant-ligatures:none;background:#141a38;color:#fff;padding:18px 20px;border-radius:10px;overflow-x:auto;margin:6px 0 16px}}
.tbs{{display:flex;flex-wrap:wrap;gap:14px 30px;margin:14px 0 6px}}.tb{{overflow-x:auto;max-width:100%}}table{{border-collapse:collapse;font-size:16px}}caption{{text-align:left;font-weight:600;padding-bottom:4px}}td,th{{text-align:left;padding:5px 18px 5px 0;border-bottom:1px solid #dfe2ec}}th{{color:#555d7c;font-weight:600}}li{{margin-top:6px}}ul{{padding-left:20px}}.don{{margin-top:14px}}
.fin{{background:#0b0d12;color:#fff;margin-top:72px;padding:56px 0 64px}}.fin p{{margin-top:14px;font-size:20px;color:#d5d9e3;max-width:34em}}.fin a{{color:#fff;font-weight:600}}a.go{{color:#fff;text-decoration:none}}:focus-visible{{outline:3px solid #ff8a5c;outline-offset:3px}}</style></head><body>
<header><div class="l"><nav aria-label="Menu"><a href="/">ELOA.</a><a href="/defi/">Défis</a><a href="/#python">Python</a><a href="https://cours.eloaformation.com/">Les cours</a></nav>
<h1>Exercices SQL corrigés</h1><p>{N} exercices gratuits, du premier SELECT aux fonctions de fenêtre. Cherche d'abord, puis ouvre la solution. Tu peux aussi taper ta requête en ligne : elle est corrigée tout de suite.</p><p>Écrits par Olivier Thuillier, DBA depuis 20 ans (Canal+, TF1).</p><a class="go" href="#ex1">Commencer l'exercice 1</a></div></header>
<main class="l"><ul class="som">{''.join(f'<li><a href="#{ID(t)}">{h(t)}<i>{len(l)}</i></a></li>' for t,l in D)}</ul>{corps}</main>
<div class="fin"><div class="l"><h2>Tu veux aller plus loin ?</h2><p>150 exercices SQL, dont 90 réservés aux membres, et les cours SQL Server, PostgreSQL, MySQL, Oracle et Python en vidéo.</p><p><a class="go" href="https://cours.eloaformation.com/p/join?essai=1">3 jours gratuits</a></p><p><a href="https://cours.eloaformation.com/7b4e4f66-24c2-4b7c-93da-18dff662b4c4">La formation SQL Server de 30 heures</a></p></div></div></body></html>'''
os.makedirs(R+'/docs/exercices-sql',exist_ok=True);open(R+'/docs/exercices-sql/index.html','w').write(page);print(N,len(page),[ (t,len(l)) for t,l in D],[(e['t'],e['lien']) for e in D[5][1]+D[6][1]])
