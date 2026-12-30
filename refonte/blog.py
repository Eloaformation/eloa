"""Écrit le site blog.eloaformation.com (dépôt Eloaformation/blog, à côté de celui-ci) à partir de refonte/blog/*.html (réglages en JSON dans le premier commentaire, puis le texte).
Un article daté du futur est ignoré : le relancer chaque jour suffit pour le mettre en ligne."""
import json,glob,os,datetime,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S='https://blog.eloaformation.com';E='https://exercices.eloaformation.com';B=os.environ.get('BLOG','/home/claude/blog');C='https://cours.eloaformation.com/';J=os.environ.get('JOUR') or datetime.date.today().isoformat()
css=open(R+'/refonte/blog/_style.css',encoding='utf-8').read();q=lambda t:t.replace('"','&quot;')
MOIS='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split();jour=lambda d:f"{int(d[8:])} {MOIS[int(d[5:7])-1]} {d[:4]}"
def page(url,titre,desc,tete,corps,extra=''):
  os.makedirs(B+url,exist_ok=True)
  open(B+url+'index.html','w',encoding='utf-8').write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre} | ELOA</title><meta name="description" content="{q(desc)}"><link rel="canonical" href="{S}{url}"><meta property="og:title" content="{q(titre)}"><meta property="og:description" content="{q(desc)}"><meta property="og:url" content="{S}{url}">{extra}
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BNPSP28VW4"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-BNPSP28VW4')</script>
<style>@font-face{{font-family:Jost;src:url(/polices/jost.woff2) format("woff2");font-weight:100 900;font-display:swap}}@font-face{{font-family:"JetBrains Mono";src:url(/polices/mono.woff2) format("woff2");font-weight:100 800;font-display:swap}}{css}</style></head><body>
<div class="h"><div class="l"><nav aria-label="Menu"><a href="/">ELOA.</a><a href="/">Blog</a><a href="{E}/">Exercices</a><a href="{C}">Les cours</a></nav>{tete}</div></div>
{corps}</body></html>''')
A=[]
for f in sorted(glob.glob(R+'/refonte/blog/[!_]*.html')):
  t=open(f,encoding='utf-8').read();m=json.loads(t[4:t.index('-->')]);m['slug']=os.path.basename(f)[:-5];m['corps']=t[t.index('-->')+3:].strip()
  if m['date']<=J:A.append(m)
A.sort(key=lambda m:m['date'],reverse=True)
for m in A:
  u=f"/{m['slug']}/";img=f"{S}/{m['slug']}.jpg";v,vt=m['video'];c=m['cours']
  ld={'@context':'https://schema.org','@type':'TechArticle','headline':m['titre'],'description':m['desc'],'datePublished':m['date'],'inLanguage':'fr','image':img,'author':{'@type':'Person','name':'Olivier Thuillier'},'publisher':{'@type':'Organization','name':'ELOA Formation'}}
  autres=[x for x in A if x is not m][:4]
  page(u,m['titre'],m['desc'],f'''<div class="g"><div class="t"><h1>{m['titre']}</h1><p>{m['intro']}</p><p class="s">Par Olivier Thuillier, DBA depuis 20 ans (Canal+, TF1), le {jour(m['date'])}</p></div>
<div class="ss"><div class="o"><b>SQLQuery1.sql</b><span>master</span></div><pre>{m['code']}</pre><div class="m"><b>Messages</b>{m['msg']}</div></div></div>''',
  f'''<main class="l a"><div class="x">{m['corps']}</div>
<aside class="d"><a class="vi" href="https://www.youtube.com/watch?v={v}" data-v="{v}"><div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5l16 9.5-16 9.5z"/></svg></div><p>{vt}</p></a>
<div class="co"><b>{c[0]}</b><p>{c[1]}</p><a class="go" href="{C}{c[2]}?utm_source=blog">Voir le cours</a></div>
<div class="co"><b>Entraîne-toi</b><p>60 exercices SQL gratuits, corrigés tout de suite, dans ton navigateur.</p><a href="{E}/exercices-sql/">Faire un exercice</a></div>
{'<div class="co"><b>À lire aussi</b>'+''.join(f'<p><a href="/{x["slug"]}/">{x["titre"]}</a></p>' for x in autres)+'</div>' if autres else ''}</aside></main>
<script>document.querySelectorAll('.cd button').forEach(b=>b.onclick=()=>navigator.clipboard.writeText(b.nextElementSibling.textContent).then(()=>{{b.textContent='Copié';setTimeout(()=>b.textContent='Copier',1500)}}));
document.querySelector('.vi').onclick=e=>{{e.preventDefault();const a=e.currentTarget,f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.v+'?autoplay=1';f.allow='autoplay; encrypted-media; fullscreen';f.allowFullscreen=true;f.title=a.innerText.trim();a.firstElementChild.replaceWith(f)}}</script>''',
  f'<meta property="og:type" content="article"><meta property="og:image" content="{img}"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>')
page('/','Blog SQL Server : une panne, une solution','Un problème SQL Server précis par article : le message d’erreur, le script à copier et l’explication, par un DBA.','<div class="t" style="padding-top:44px"><h1>Une panne, une solution</h1><p>Un problème SQL Server par article : le message, le script à copier, et pourquoi ça marche.</p></div>',
 '<main class="l li">'+''.join(f'<article><h2><a href="/{m["slug"]}/">{m["titre"]}</a></h2><p>{m["intro"]}</p><small>{jour(m["date"])}</small></article>' for m in A)+'</main>')
open(B+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{S}{u}</loc><lastmod>{d}</lastmod></url>\n' for u,d in [('/',A[0]['date'])]+[(f"/{m['slug']}/",m['date']) for m in A])+'</urlset>\n')
open(B+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {S}/sitemap.xml\n')
print(len(A),'article(s) :',[m['slug'] for m in A])
