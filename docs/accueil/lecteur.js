// Page de lecture ELOA (24/12/2026) : cours.eloaformation.com/<cours>?lire
// Podia garde l'accès et le lecteur vidéo ; la leçon s'affiche dans un cadre, et tout le reste (titre, suite, liste) est à nous.
(()=>{if(document.getElementById('eloa-lecteur'))return;
const ID=location.pathname.split('/')[1],PRO='/p/products/'+ID;
const H=x=>String(x).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const NOM=t=>{t=t.replace(/[*_]{2,}/g,'').replace(/\.(mp4|mov)$/i,'').replace(/\s+/g,' ').trim();return t.charAt(0).toUpperCase()+t.slice(1)};
const h=document.createElement('div');h.id='eloa-lecteur';const R=h.attachShadow({mode:'open'}),$=q=>R.querySelector(q);
const st=document.createElement('style');st.textContent='body>*:not(#eloa-lecteur){display:none!important}html,body{margin:0!important;background:#1b2550!important;overflow:auto!important;height:auto!important}';document.head.append(st);
const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700&display=swap';document.head.append(l);
R.innerHTML=`<style>
:host{all:initial;display:block;--nuit:#1b2550;--creux:#141b3d;--or:#e4572e;--ciel:#c9d4ff;--gris:#555d7c;--trait:#dfe2ec;color-scheme:light}
*{box-sizing:border-box;min-width:0}h1,h2,p,ol{margin:0;padding:0}ol{list-style:none}button{font:inherit;color:inherit;cursor:pointer;background:none;border:0;padding:0;text-align:left}a{color:inherit}
.p{font:18px/1.45 Jost,Futura,"Century Gothic",sans-serif;color:var(--nuit);background:#fff;min-height:100vh}
:focus-visible{outline:3px solid #ff9a6b;outline-offset:2px}
.w{width:min(1280px,100% - 48px);margin-inline:auto}
.haut{background:var(--nuit);color:#fff}
.tete{display:flex;align-items:center;gap:22px;padding:18px 0 16px}
.logo{font-weight:700;font-size:26px;text-decoration:none;letter-spacing:-.01em}.logo i{color:var(--or);font-style:normal}
.cours{flex:1;font-weight:500;font-size:18px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tete a.t{font-weight:500;text-underline-offset:5px;white-space:nowrap}
.scene{display:grid;grid-template-columns:minmax(0,1fr) 316px;gap:32px;align-items:start}
.cadre{position:relative;background:#0c1130;border-radius:10px;overflow:hidden;aspect-ratio:16/9}
.cadre.page{background:#fff;aspect-ratio:auto;min-height:220px}
.cadre iframe{display:block;width:100%;height:100%;border:0;opacity:0;transition:opacity .2s}.cadre.pret iframe{opacity:1}
.att{position:absolute;inset:0;display:grid;place-items:center;color:var(--ciel);font-size:18px}.page .att{color:var(--gris)}.pret .att{display:none}
.suite h2{font-size:20px;font-weight:600;margin-bottom:12px}
.suite button{display:block;width:100%;padding:13px 0;border-top:1px solid #ffffff2e;font-size:18px;line-height:1.3}.suite button:hover{color:#ff9a78}
.pied{display:flex;gap:24px;align-items:center;justify-content:space-between;padding:22px 0 30px}
h1{font-size:clamp(25px,2.7vw,36px);line-height:1.12;font-weight:600;text-wrap:balance}.sec{color:var(--ciel);font-size:17px;margin-top:5px}
.act{display:flex;gap:10px;flex:none}
.b{min-height:52px;padding:8px 24px;border-radius:6px;font-weight:600;font-size:18px;border:2px solid #ffffff70;display:inline-flex;align-items:center;gap:10px;white-space:nowrap}.b:hover{border-color:#fff}.b[disabled]{opacity:.35;cursor:default}
.b.o{background:var(--or);border-color:var(--or);color:var(--creux)}.b.o:hover{background:#ff6f45;border-color:#ff6f45}
.av{height:6px;background:var(--creux)}.av i{display:block;height:100%;background:var(--or);width:0;transition:width .4s}
.tout{padding:40px 0 80px}.barre{display:flex;gap:24px;align-items:end;justify-content:space-between;margin-bottom:22px}
.barre h2{font-size:clamp(28px,3vw,38px);line-height:1.1;font-weight:600}.barre p{color:var(--gris);margin-top:6px}
.barre input{font:18px Jost,sans-serif;width:320px;max-width:100%;height:52px;border:2px solid #8a91ab;border-radius:6px;padding:0 16px;color:var(--nuit);background:#fff}
details{border-top:2px solid var(--nuit)}details:last-child{border-bottom:2px solid var(--nuit)}
summary{display:flex;gap:16px;align-items:baseline;justify-content:space-between;padding:18px 0;font-size:22px;font-weight:600;line-height:1.2;cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}summary:hover{color:#bf3c16}
summary b{font-weight:600}summary span{flex:none;color:var(--gris);font-size:17px;font-weight:400;white-space:nowrap}
.l{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,380px),1fr));gap:2px 32px;padding-bottom:22px}
.l button{display:grid;grid-template-columns:30px 1fr;gap:12px;width:100%;padding:11px 10px;border-radius:6px;line-height:1.3;align-items:start}.l button:hover{background:#eef1fb}
.l svg{width:26px;height:26px;margin-top:-1px;display:block}
.l [aria-current=true]{background:var(--nuit)!important;color:#fff;font-weight:600}.vu{color:var(--gris)}
.rien{padding:24px 0;color:var(--gris)}
@media(max-width:1040px){.scene{grid-template-columns:minmax(0,1fr)}.suite{display:none}}
@media(max-width:700px){.w{width:calc(100% - 32px)}.tete{gap:14px;padding:14px 0}.logo{font-size:23px}.cours{display:none}.tete a.t{margin-left:auto}.scene{width:100%}.cadre{border-radius:0}.pied{flex-direction:column;align-items:stretch;gap:18px;padding:18px 0 24px}.act{display:grid;grid-template-columns:auto 1fr}.b{justify-content:center;padding:8px 18px}.b.v{grid-row:2;grid-column:1/-1}.barre{flex-direction:column;align-items:stretch}.barre input{width:100%}summary{font-size:20px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style><div class="p"><div class="haut"><div class="w tete"><a class="logo" href="/">ELOA<i>.</i></a><p class="cours"></p><a class="t" href="/toutes-les-formations?mes">Tous mes cours</a></div>
<div class="w scene"><div class="cadre"><iframe title="La leçon" allow="autoplay; fullscreen; picture-in-picture; clipboard-write" allowfullscreen></iframe><p class="att">La leçon arrive…</p></div><div class="suite"></div></div>
<div class="w pied"><div><h1></h1><p class="sec"></p></div><div class="act"><button class="b" id="pre">Précédente</button><button class="b v" id="vue"></button><button class="b o" id="nxt">Leçon suivante</button></div></div><div class="av"><i></i></div></div>
<div class="w tout"><div class="barre"><div><h2>Le programme</h2><p id="nb" aria-live="polite"></p></div><input type="search" id="q" placeholder="Chercher une leçon" aria-label="Chercher une leçon"></div><div id="liste"></div></div></div>`;
document.body.append(h);
const IC={vu:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#1f7a4c"/><path d="M7 12.4l3.4 3.4L17.2 9" fill="none" stroke="#fff" stroke-width="2.4"/></svg>',video:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 8.200v7.600l6-3.800z" fill="currentColor"/></svg>',doc:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0l-4.500-4.500M12 15l4.500-4.500M5 20h14" fill="none" stroke="currentColor" stroke-width="2.200"/></svg>'};
let S=[],T=[],i=-1,obs=0;const fr=$('iframe'),cad=$('.cadre'),num=u=>(u.match(/\/(\d+)-?[^/]*$/)||[])[1];
const doc=async u=>{const r=await fetch(u,{credentials:'include'});if(!r.ok||/\/(login|account)\b/.test(new URL(r.url).pathname))throw r.url;return new DOMParser().parseFromString(await r.text(),'text/html')};
const lire=d=>{S=[];T=[];const vus={};d.querySelectorAll('a[href*="/p/courses/"]').forEach(a=>{const u=a.getAttribute('href').split(/[?#]/)[0],n=num(u),dt=a.closest('details');if(!n||!dt||vus[n])return;vus[n]=1;
const t=(a.querySelector('.action-list-item__label')||a).cloneNode(true);t.querySelectorAll('svg.svg-grey-soft').forEach(x=>{const e=x.parentElement;e!==t?e.remove():x.nextSibling&&x.nextSibling.remove()});t.querySelectorAll('svg,.action-list-item__visual').forEach(x=>x.remove());const sm=dt.querySelector('summary');const s=NOM((sm?.textContent||'').trim());let g=S[S.length-1];if(!g||g.d!==dt){g={d:dt,t:s,l:[]};S.push(g)}
const brut=t.textContent.trim(),x={u,n,t:NOM(brut),vu:!!a.querySelector('.svg-green-bright'),doc:/\.(zip|pdf|sql|docx?|xlsx?|pptx?|txt|rar)$/i.test(brut),k:T.length,g};g.l.push(x);T.push(x)})};
const chiffre=()=>{const v=T.filter(x=>x.vu).length;$('.av i').style.width=(100*v/T.length)+'%';$('#nb').textContent=(v?v+(v>1?' leçons vues sur ':' leçon vue sur '):'')+T.length+(v?'':' leçons')};
const ligne=x=>`<button data-k="${x.k}" class="${x.vu?'vu':''}" aria-current="${x.k===i}">${x.vu?IC.vu:x.doc?IC.doc:IC.video}<span>${H(x.t)}</span></button>`;
const liste=()=>{const m=$('#q').value.trim().toLowerCase(),sa=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,''),q=sa(m);const ouv=new Set([...R.querySelectorAll('details[open]')].map(d=>+d.dataset.s));
const h=S.map((g,s)=>{const L=q?g.l.filter(x=>sa(x.t).includes(q)||sa(g.t).includes(q)):g.l;if(!L.length)return'';const v=g.l.filter(x=>x.vu).length;return`<details data-s="${s}" ${q||ouv.has(s)||g===T[i]?.g?'open':''}><summary><b>${H(g.t)}</b><span>${v?v+' sur ':''}${g.l.length} leçon${g.l.length>1?'s':''}</span></summary><div class="l">${L.map(ligne).join('')}</div></details>`}).join('');$('#liste').innerHTML=h||'<p class="rien">Aucune leçon ne correspond. Essayez un autre mot.</p>'};
const bas=()=>{const x=T[i];$('h1').textContent=x.t;$('.sec').textContent=x.g.t;$('#pre').disabled=!i;$('#nxt').textContent=i<T.length-1?'Leçon suivante':'Terminer';$('#vue').textContent=x.vu?'Déjà vue':'Marquer comme vue';
const n=T.slice(i+1,i+6);$('.suite').innerHTML=n.length?'<h2>Ensuite</h2>'+n.map(y=>`<button data-k="${y.k}">${H(y.t)}</button>`).join(''):'';chiffre()};
// ce qu'on garde de la page Podia : le contenu de la leçon
const CSSF=`header,h1.course-viewer__title,#pane-sidebar,#lesson-comments,[class*="course-viewer__lesson"],.course-viewer__navigation,[data-bridge-id]{display:none!important}
html,body,.sidebar-container,.sidebar-container__wrapper,.sidebar-container__main-content,.pane-shell,.pane-shell__body,.course-viewer,.course-viewer__content{display:block!important;position:static!important;height:auto!important;min-height:0!important;max-height:none!important;width:auto!important;max-width:none!important;margin:0!important;padding:0!important;border:0!important;background:transparent!important;overflow:visible!important;transform:none!important}
html,body{overflow:hidden!important}#lesson-content{gap:0!important}.eloa-p #lesson-content{padding:36px 40px 44px!important;font:18px/1.6 Jost,sans-serif!important;color:#1b2550!important;max-width:none}.eloa-p .rich-text--video-wrapper{margin-bottom:26px}.eloa-p .rich-text--button--link{text-decoration:none!important;background:#e4572e!important;border-color:#e4572e!important;color:#141b3d!important;font:600 19px Jost,sans-serif!important;padding:15px 26px!important;border-radius:6px!important}
@media(max-width:700px){.eloa-p #lesson-content{padding:22px 18px 30px!important}}.eloa-v .rich-text--video-wrapper,.eloa-v .rich-text--video,.eloa-v .text-longform,.eloa-v .text-longform>*{margin:0!important;padding:0!important}.eloa-v media-controller{display:block;border-radius:0!important}`;
fr.onload=()=>{let d;try{d=fr.contentDocument}catch(e){return}if(!d||!T[i])return;const c=d.querySelector('#lesson-content');
if(!c){if(d.location.href!=='about:blank')location.href=T[i].u;return}
const s=d.createElement('style');s.textContent=CSSF;d.head.append(s);const f=d.createElement('link');f.rel='stylesheet';f.href=l.href;d.head.append(f);
const reste=c.cloneNode(true);reste.querySelectorAll('.rich-text--video-wrapper,[class*="course-viewer__lesson"],script,style').forEach(x=>x.remove());
const nv=c.querySelectorAll('.rich-text--video-wrapper').length,seule=nv===1&&!reste.textContent.trim()&&!reste.querySelector('img,iframe,a,form,audio');
d.documentElement.classList.add(seule?'eloa-v':'eloa-p');cad.classList.toggle('page',!seule);
c.querySelectorAll('a[href]').forEach(a=>{if(!/^#/.test(a.getAttribute('href')))a.target='_blank'});
obs&&obs.disconnect();fr.style.height='';if(!seule){const m=()=>{fr.style.height=Math.ceil(c.getBoundingClientRect().height)+'px'};obs=new fr.contentWindow.ResizeObserver(m);obs.observe(c);m()}
d.addEventListener('ended',()=>marque(true),true);cad.classList.add('pret')};
const jeton=()=>{try{return fr.contentDocument.querySelector('meta[name=csrf-token]').content}catch(e){return''}};
const marque=async v=>{const x=T[i];if(x.vu===v)return;x.vu=v;bas();liste();try{const r=await fetch(x.u+'/completions',{method:v?'POST':'DELETE',credentials:'include',headers:{'X-CSRF-Token':jeton(),Accept:'text/vnd.turbo-stream.html, text/html'},redirect:'manual'});if(r.status>=400)throw 0}catch(e){x.vu=!v;if(T[i]===x)bas();liste()}};
const va=(k,hist=true)=>{if(!T[k])return;i=k;cad.classList.remove('pret');fr.contentWindow.location.replace(T[k].u);bas();liste();document.title=T[k].t+' – ELOA';if(hist)history.pushState({k},'','?lire='+T[k].n);try{localStorage.setItem('eloa_lire_'+ID,T[k].n)}catch(e){}};
R.addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(b){va(+b.dataset.k);scrollTo({top:0,behavior:'smooth'})}});
$('#pre').onclick=()=>va(i-1);$('#vue').onclick=()=>marque(!T[i].vu);
$('#nxt').onclick=async()=>{const p=marque(true);if(i<T.length-1){await p;va(i+1)}else{await p;location.href='/toutes-les-formations?mes'}};
$('#q').oninput=liste;
addEventListener('popstate',()=>{const n=new URLSearchParams(location.search).get('lire'),k=T.findIndex(x=>x.n===n);if(k>=0)va(k,false);else location.reload()});
(async()=>{try{const d=await doc(PRO);lire(d);if(!T.length)throw PRO;$('.cours').textContent=NOM(d.querySelector('h1')?.textContent||'');
let n=new URLSearchParams(location.search).get('lire');if(!n)try{n=localStorage.getItem('eloa_lire_'+ID)||localStorage.getItem('eloa_lire_'+window.ELOA_ID)}catch(e){}
let k=T.findIndex(x=>x.n===n);if(k<0)k=T.findIndex(x=>!x.vu);va(k<0?0:k,false);history.replaceState({},'','?lire='+T[i].n)}catch(e){location.replace(PRO)}})();
})();
