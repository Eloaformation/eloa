import json,re,base64,subprocess
src=open('/home/claude/cours/entretien.py').read()
ns={}
exec(src[:src.index("CSS='''")],ns);E,X=ns['E'],ns['X']
N28=ns['N28'];n1=[z[5] for z in N28 if z[0]==1];n2=[z[5] for z in N28 if z[0]==2]
L=['exercice-1','exercice-2','exercice-3','exercice-5','exercice-7','exercice-10','exercice-11','exercice-12','exercice-13','exercice-14']+[f'exercice-{n}' for n in n1]+['defi-1','defi-2','defi-3','exercice-4','exercice-6','exercice-8','exercice-9','exercice-15','exercice-16','exercice-17','exercice-18','exercice-19']+[f'exercice-{n}' for n in n2]
VID={i for i,n in enumerate(L) if __import__('os').path.exists(f'/home/claude/eloa10/docs/video/{n}.mp4')}
K=[0,1,2,17,19,200,201,202,203,204]+[n+190 for n in n1]+[3,4,5,16,18,20,21,205,206,207,208,209]+[n+190 for n in n2]
G={0,1,5,6,9,25,26,27,32,34}
A=[dict(g=int(i in G),i=K[i],n=i+1 if i<25 else i-24,t=x[0],q=x[1],c=x[2],tb=x[4],l=L[i],v=int(i in VID),k=1 if i<25 else 2) for i,x in enumerate(E+X)]
b=lambda f:base64.b64encode(open('/home/claude/eloa10/docs/polices/'+f,'rb').read()).decode()
H='''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ton entretien SQL Server – ELOA Formation</title><meta name="robots" content="noindex"><script>/* lien du cours : ouvre les exercices, et retire le code de l'adresse avant les statistiques */{const m=location.hash.match(/^#membre-([A-Za-z0-9-]+)$/);if(m){try{localStorage.setItem('eloa_code',m[1])}catch(e){}self.MB=m[1];history.replaceState(null,'',location.pathname+location.search)}try{sessionStorage.setItem('eloa_cours','entretien')}catch(e){}}</script>@GA@<style>
@font-face{font-family:Jost;src:url(../polices/jost.woff2) format("woff2");font-weight:100 900}@font-face{font-family:JBM;src:url(../polices/mono.woff2) format("woff2");font-weight:100 800}
:root{color-scheme:light;--nuit:#1b2550;--ent:#bf5209;--exp:#b01e36;--or:#d9481f}*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--nuit);color:#fff;font:400 18px/1.5 Jost,"Century Gothic",system-ui,sans-serif;overflow-x:clip}h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}h1,h2,h3{line-height:1.08;font-weight:700;text-wrap:balance}a{color:inherit}button{font:inherit;cursor:pointer}:focus-visible{outline:3px solid #ffd9a8;outline-offset:3px}
.w{width:min(1240px,100% - 40px);margin-inline:auto}.haut{background:var(--ent)}.haut .bar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px}.logo{font-size:24px;font-weight:700}.bar a{padding:10px 0;font-weight:500;text-decoration:none}.bar a:hover{text-decoration:underline;text-underline-offset:6px}
.une{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:40px;align-items:end;padding-top:26px}.une>div:first-child{padding-bottom:58px}h1{font-size:clamp(40px,5vw,68px)}.une .so{font-size:21px;margin-top:18px;max-width:28em}
.av{margin-top:32px}.av p{font-size:22px;font-weight:600}.cases{display:flex;gap:3px;margin-top:12px}.cases i{flex:1;height:18px;background:#ffffff38;border-radius:3px;transition:background .3s}.cases i:nth-child(25){margin-right:12px}.cases i.f{background:#fff}.lg{display:flex;font-size:16px;margin-top:8px}.lg span:first-child{flex:1}.lg span+span{flex:1}
.b{display:inline-flex;align-items:center;min-height:58px;padding:10px 28px;margin-top:30px;border:0;border-radius:6px;background:var(--nuit);color:#fff;font-weight:600;font-size:20px;text-decoration:none}.b:hover{background:#0f1636}
.ouv{margin-top:18px;max-width:34em}canvas{display:block;width:100%;max-width:440px;margin-left:auto;aspect-ratio:880/760}
section{padding-top:64px}.tt{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 20px;margin-bottom:22px}.tt h2{font-size:clamp(32px,3.6vw,46px)}.tt p{color:#cdd4ee;font-size:19px}
ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.t{position:relative;display:flex;flex-direction:column;height:336px;padding:20px 22px 0;border-radius:8px;background:var(--k);color:#fff;text-decoration:none;overflow:hidden}.t:hover{background:color-mix(in srgb,var(--k) 82%,#fff)}.k1{--k:var(--ent)}.k2{--k:var(--exp)}.t.fait{--k:#1f7d4d}
.t .e{display:flex;justify-content:space-between;align-items:center;font-size:16px;font-weight:600;min-height:44px}.t .e b{font-size:40px;line-height:1}.t .e span{display:flex;align-items:center;gap:6px}.t svg{width:18px;height:18px;fill:currentColor}.t h3{font-size:23px;margin-top:8px}.t p{font-size:17px;line-height:1.35;margin-top:6px}
.mt{margin:auto -50px 0 0;background:#fff;color:var(--nuit);border-radius:5px 0 0 0;font-size:15px;line-height:28px;white-space:nowrap;transition:translate .2s}.t:hover .mt{translate:0 -6px}.mt div{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:8px;padding-left:14px;border-top:1px solid #dfe2ec}.mt div:first-child{border:0;font-weight:700;color:var(--k)}.mt span{overflow:hidden}
.bas{margin-top:72px;border-top:1px solid #ffffff2e;padding-block:28px 40px;color:#cdd4ee}
#u1,#u2{grid-template-columns:repeat(5,minmax(0,1fr))}#u1 .t,#u2 .t{padding-inline:18px 0}#u1 .t>:not(.mt),#u2 .t>:not(.mt){margin-right:14px}@media(max-width:1000px){ul,#u1,#u2{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:760px){.une{grid-template-columns:1fr;gap:0}.une>div:first-child{padding-bottom:26px}canvas{max-width:300px;margin:auto}ul,#u1,#u2{grid-template-columns:repeat(2,minmax(0,1fr))}.cases{gap:1px}.cases i:nth-child(25){margin-right:5px}}@media(max-width:520px){ul,#u1,#u2{grid-template-columns:1fr}.t{height:auto}.mt{margin-top:16px}.b{width:100%;justify-content:center}.logo{font-size:21px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body><header class="haut"><div class="w"><div class="bar"><span class="logo">ELOA.</span><a href="https://cours.eloaformation.com/353465bd-7eff-4f7d-ad0d-9a6ea0e5d4aa">Mes autres cours</a></div>
<div class="une"><div><h1>Ton entretien SQL Server</h1><p class="so">Fais les exercices dans l’ordre, ou choisis celui qui te fait peur. Chaque requête est corrigée tout de suite.</p><div class="av"><p id="nb"></p><div class="cases" id="cs" aria-hidden="true"></div><div class="lg" aria-hidden="true"><span>Entretien</span><span>Expert</span></div></div><a class="b" id="go"></a><p class="ouv" id="ouv" hidden>Certains exercices sont fermés. Pour tout ouvrir, passe par le bouton « Commencer » de <a href="https://cours.eloaformation.com/p/products/eda0ae74-80f0-441c-b0d6-2c16261b0672">ton cours</a>.</p></div><canvas id="hm" width="880" height="760" aria-hidden="true"></canvas></div></div></header>
<main class="w"><section><div class="tt"><h2>SQL Server, niveau Entretien</h2><p>25 exercices. Les classiques, avec leurs pièges.</p></div><ul id="u1"></ul></section><section><div class="tt"><h2>SQL Server, niveau Expert</h2><p>25 exercices. Ceux qui font la différence.</p></div><ul id="u2"></ul></section></main><footer class="bas"><div class="w">Une question ? <a href="mailto:contact@eloaformation.com">contact@eloaformation.com</a></div></footer>
<script>@HM@
const A=@A@,F=new Set,lire=x=>{try{return localStorage.getItem(x)}catch(e){return null}},CODE=self.MB||lire('eloa_code'),$=x=>document.getElementById(x),S=d=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`,OK=S('M9.2 16.6 4.900 12.300l-1.800 1.800 6.100 6.100L21.400 8 19.600 6.200z'),PL=S('M7 4v16l13-8z'),CA=S('M17 9V7A5 5 0 0 0 7 7v2H5v12h14V9zm-8 0V7a3 3 0 0 1 6 0v2z');
const U=x=>'../#'+x.l,T=(x,i)=>`<li><a class="t k${x.k}${F.has(i)?' fait':''}" href="${U(x)}"><div class="e"><b>${x.n}</b><span>${F.has(i)?OK+'Réussi':!CODE&&!x.g?CA+'Fermé':x.v?PL+'Vidéo':''}</span></div><h3>${x.t}</h3><p>${x.q}</p><div class="mt" aria-hidden="true">${x.tb.split(';').slice(0,4).map(r=>'<div>'+r.split('|').map(c=>`<span>${c}</span>`).join('')+'</div>').join('')}</div></a></li>`;
const voir=()=>{F.clear();try{const d=JSON.parse(lire('eloa_exos3')||'{}').done||[];A.forEach((x,i)=>{if(d[x.i])F.add(i)})}catch(e){}
$('u1').innerHTML=A.slice(0,25).map((x,i)=>T(x,i)).join('');$('u2').innerHTML=A.slice(25).map((x,i)=>T(x,i+25)).join('');$('cs').innerHTML=A.map((_,i)=>`<i class="${F.has(i)?'f':''}"></i>`).join('');$('ouv').hidden=!!CODE;
const n=F.size,s=A.findIndex((x,i)=>!F.has(i)&&(CODE||x.g));$('nb').textContent=n==0?'50 exercices t’attendent':n==50?'Bravo, les 50 exercices sont réussis !':n+(n>1?' exercices réussis':' exercice réussi')+' sur 50';$('go').href=U(A[Math.max(0,s)]);$('go').textContent=s<0?'Refaire le premier exercice':(n?'Continuer : ':'Commencer : ')+A[s].t};voir();addEventListener('pageshow',e=>{if(e.persisted)voir()});
const g=$('hm').getContext('2d'),dr=t=>{g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,880,760);g.translate(-28,0);HM(g,t,{k:.88,ac:'#ffd9a8'})};let vis=1,d=0;dr(2);if(!matchMedia('(prefers-reduced-motion:reduce)').matches){new IntersectionObserver(e=>vis=e[0].isIntersecting).observe($('hm'));const f=n=>{if(vis&&n-d>45){d=n;dr(n/1000)}requestAnimationFrame(f)};requestAnimationFrame(f)}
</script></body></html>'''
GA='\n'.join(open('/home/claude/eloa10/refonte/base.html').read().split('\n')[2:5]);GA=''.join(x for x in GA.split('\n') if 'gtag' in x)
import os;os.makedirs('/home/claude/eloa10/docs/entretien',exist_ok=True)
open('/home/claude/eloa10/docs/entretien/index.html','w').write(H.replace('@GA@',GA).replace('@HM@',open('/home/claude/cours/homme.js').read()).replace('@A@',json.dumps(A,ensure_ascii=False)))

# deuxième cours : les 50 nouveaux (exercice-48 à exercice-97)
P2=[p for p in json.load(open('/home/claude/eloa10/refonte/membres-public.json')) if 238<=p['k']<=287];P2.sort(key=lambda p:(p['niv'],p['k']));assert len(P2)==50
A2=[dict(g=0,i=p['k'],n=i%25+1,t=p['t'].replace("'",'’'),q=p['q'].replace("'",'’'),c='',tb=p['tu'],l=f"exercice-{p['k']-190}",v=int('v' in p),k=p['niv']) for i,p in enumerate(P2)]
H2=H.replace("setItem('eloa_cours','entretien')","setItem('eloa_cours','entretien-2')").replace('<h1>Ton entretien SQL Server</h1><p class="so">','<h1>Ton entretien SQL Server, la suite</h1><p class="so">50 nouveaux exercices. ').replace('p/products/eda0ae74-80f0-441c-b0d6-2c16261b0672','p/products/50-nouveaux-exercices-pour-reussir-votre-entretien-sql-server')
assert H2.count('entretien-2')==1 and 'la suite' in H2
os.makedirs('/home/claude/eloa10/docs/entretien-2',exist_ok=True)
open('/home/claude/eloa10/docs/entretien-2/index.html','w').write(H2.replace('@GA@',GA).replace('@HM@',open('/home/claude/cours/homme.js').read()).replace('@A@',json.dumps(A2,ensure_ascii=False)))
json.dump([[p['t'],p['c'],f"exercice-{p['k']-190}",p['niv']] for p in P2],open('/home/claude/eloa10/docs/entretien-2/liste.json','w'),ensure_ascii=False)

# cours Python : deux fois 50 exercices (données : prive/pycours.json, bonnes réponses absentes)
PC=json.load(open('/home/claude/prive/pycours.json'))
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def rep(h,a,b,n=1):
    assert h.count(a)>=1,a;return h.replace(a,b)
for j,(dos,sl,suite) in enumerate([('entretien-python','50-exercices-pour-reussir-votre-entretien-python',''),('entretien-python-2','50-nouveaux-exercices-pour-reussir-votre-entretien-python',', la suite')]):
    A3=[dict(g=x['g'],i=x['k'],n=i%25+1,t=esc(x['t']),q=esc(x['q']),c='',tb='',p=esc('\n'.join(x['d'].split('\n')[:4])),l=f"python-{x['n']}",v=int(os.path.exists(f"/home/claude/eloa10/docs/video/python-{x['n']}.mp4")),k=x['niv']) for i,x in enumerate(PC[j])]
    P=rep(H,"setItem('eloa_cours','entretien')",f"setItem('eloa_cours','{dos}')")
    P=rep(P,'Ton entretien SQL Server','Ton entretien Python'+suite)
    P=rep(P,'SQL Server, niveau','Python, niveau');P=rep(P,'Chaque requête est corrigée tout de suite.','Ton code est corrigé tout de suite.')
    P=rep(P,'p/products/eda0ae74-80f0-441c-b0d6-2c16261b0672','p/products/'+sl)
    P=rep(P,'''${x.tb.split(';').slice(0,4).map(r=>'<div>'+r.split('|').map(c=>`<span>${c}</span>`).join('')+'</div>').join('')}''','<pre>${x.p}</pre>')
    P=rep(P,'.bas{','.mt{background:#14172b;color:#e8ecff}.mt pre{margin:0;padding:12px 14px 14px;font:400 14px/22px JBM,monospace;height:112px;overflow:hidden}.bas{')
    assert 'SQL' not in P.split('<body>')[1].split('<script>')[0],dos
    os.makedirs(f'/home/claude/eloa10/docs/{dos}',exist_ok=True)
    open(f'/home/claude/eloa10/docs/{dos}/index.html','w').write(P.replace('@GA@',GA).replace('@HM@',open('/home/claude/cours/homme.js').read()).replace('@A@',json.dumps(A3,ensure_ascii=False)))
    json.dump([[x['t'],x['c'] or x['q'],f"python-{x['n']}",x['niv']] for x in PC[j]],open(f'/home/claude/eloa10/docs/{dos}/liste.json','w'),ensure_ascii=False)

# cours Python et IA : deux fois 50 exercices (ia-51 à ia-100 Entretien, ia-101 à ia-150 Expert), 25 + 25 par cours
PI=json.load(open('/home/claude/eloa10/refonte/pyia.json'));LB={x['k']:x for x in PI['ex']};PI={x['k']:{**LB.get(x['k'],{}),**x} for x in PI['pub']}
for j,(dos,sl,suite) in enumerate([('entretien-python-ia','50-exercices-pour-reussir-votre-entretien-python-et-ia',''),('entretien-python-ia-2','50-nouveaux-exercices-pour-reussir-votre-entretien-python-et-ia',', la suite')]):
    KS=[2000+n+25*j for n in [*range(51,76),*range(101,126)]]
    A4=[dict(g=int(k in LB),i=k,n=i%25+1,t=esc(PI[k]['t']),q=esc(PI[k]['q']),c='',tb='',p=esc('\n'.join(PI[k]['tu'].split('\n')[:4])),l=f"ia-{k-2000}",v=1,k=PI[k]['niv']) for i,k in enumerate(KS)]
    assert [a['k'] for a in A4]==[1]*25+[2]*25
    P=rep(H,"setItem('eloa_cours','entretien')",f"setItem('eloa_cours','{dos}')")
    P=rep(P,'Ton entretien SQL Server','Ton entretien Python et IA'+suite)
    P=rep(P,'SQL Server, niveau','Python et IA, niveau');P=rep(P,'Chaque requête est corrigée tout de suite.','Ton code est corrigé tout de suite.')
    P=rep(P,'p/products/eda0ae74-80f0-441c-b0d6-2c16261b0672','p/products/'+sl)
    P=rep(P,'''${x.tb.split(';').slice(0,4).map(r=>'<div>'+r.split('|').map(c=>`<span>${c}</span>`).join('')+'</div>').join('')}''','<pre>${x.p}</pre>')
    P=rep(P,'.bas{','.mt{background:#14172b;color:#e8ecff}.mt pre{margin:0;padding:12px 14px 14px;font:400 14px/22px JBM,monospace;height:112px;overflow:hidden}.bas{')
    assert 'SQL' not in P.split('<body>')[1].split('<script>')[0],dos
    os.makedirs(f'/home/claude/eloa10/docs/{dos}',exist_ok=True)
    open(f'/home/claude/eloa10/docs/{dos}/index.html','w').write(P.replace('@GA@',GA).replace('@HM@',open('/home/claude/cours/homme.js').read()).replace('@A@',json.dumps(A4,ensure_ascii=False)))
    json.dump([[PI[k]['t'],PI[k]['c'],f"ia-{k-2000}",PI[k]['niv']] for k in KS],open(f'/home/claude/eloa10/docs/{dos}/liste.json','w'),ensure_ascii=False)
