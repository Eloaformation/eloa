// « Mes cours » (24/12/2026) : cours.eloaformation.com/353465bd-…?mes — la liste Podia de l'élève (/p/products), à nos couleurs
(()=>{const SRC=document.currentScript.src;if(document.getElementById('eloa-mes'))return;
const H=x=>String(x).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const h=document.createElement('div');h.id='eloa-mes';const R=h.attachShadow({mode:'open'}),$=q=>R.querySelector(q);
const st=document.createElement('style');st.textContent='body>*:not(#eloa-mes){display:none!important}html,body{margin:0!important;background:#f3f5fb!important;overflow:auto!important;height:auto!important}';document.head.append(st);
const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700&display=swap';document.head.append(l);
R.innerHTML=`<style>
:host{all:initial;display:block;--nuit:#1b2550;--creux:#141b3d;--or:#e4572e;--ciel:#c9d4ff;--gris:#555d7c;color-scheme:light}
*{box-sizing:border-box;min-width:0}h1,h2,h3,p{margin:0}a{color:inherit}
.p{font:18px/1.45 Jost,Futura,"Century Gothic",sans-serif;color:var(--nuit);background:#f3f5fb;min-height:100vh}:focus-visible{outline:3px solid #ff9a6b;outline-offset:3px}
.w{width:min(1280px,100% - 48px);margin-inline:auto}.haut{background:var(--nuit);color:#fff;padding-bottom:52px}
.tete{display:flex;align-items:center;gap:30px;padding:22px 0}.logo{font-weight:700;font-size:28px;text-decoration:none;margin-right:auto}.logo i{color:var(--or);font-style:normal}.tete a:not(.logo){font-weight:500;text-underline-offset:5px}
.rep{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:52px;align-items:center;padding-top:26px}.rep img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px;display:block}
h1{font-size:clamp(34px,4.2vw,58px);line-height:1.05;font-weight:600;letter-spacing:-.01em;text-wrap:balance}.rep p{font-size:21px;margin:16px 0 0;color:var(--ciel)}.rep h2{font-size:24px;line-height:1.25;font-weight:500;margin-top:18px}
.b{display:inline-flex;align-items:center;min-height:58px;padding:10px 32px;border-radius:7px;background:var(--or);color:var(--creux);font-weight:600;font-size:20px;text-decoration:none;margin-top:26px}.b:hover{background:#ff6f45}
.j{height:8px;border-radius:4px;background:#ffffff26;overflow:hidden;margin-top:18px}.j i{display:block;height:100%;background:var(--or)}
.barre{display:flex;gap:24px;justify-content:space-between;align-items:center;padding:48px 0 24px}.barre h2{font-size:clamp(27px,3vw,36px);font-weight:600;line-height:1.1}
input{font:18px Jost,sans-serif;width:300px;max-width:100%;height:52px;border:2px solid #8a91ab;border-radius:6px;padding:0 16px;color:var(--nuit);background:#fff}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:38px 28px;padding-bottom:90px}
.c{display:block;text-decoration:none}.c .im{border-radius:10px;overflow:hidden;background:var(--nuit);aspect-ratio:16/9;position:relative}.c img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .25s}.c:hover img{transform:scale(1.035)}
.c .im i{position:absolute;left:0;bottom:0;height:7px;background:var(--or)}.c .im b{position:absolute;inset:0;display:grid;place-items:center;text-align:center;color:#fff;font-size:26px;line-height:1.15;padding:20px}
.c h3{font-size:20px;line-height:1.25;font-weight:600;margin-top:14px;text-wrap:pretty}.c:hover h3{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:2px}.c p{color:var(--gris);font-size:17px;margin-top:4px}.rien{color:var(--gris);padding-bottom:80px}
@media(max-width:860px){.w{width:calc(100% - 32px)}.tete{gap:18px;padding:16px 0;font-size:17px}.logo{font-size:24px}.rep{grid-template-columns:minmax(0,1fr);gap:26px;padding-top:6px}.haut{padding-bottom:36px}.b{width:100%;justify-content:center}.barre{flex-direction:column;align-items:stretch;padding:34px 0 20px}input{width:100%}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style><div class="p"><div class="haut"><div class="w tete"><a class="logo" href="/">ELOA<i>.</i></a><a id="ex" href="/p/products/exercices-sql-et-python">Exercices</a><a href="https://my.podia.com/account">Mon compte</a></div><div class="w rep"><h1>Vos cours arrivent…</h1></div></div><div class="w" id="bas"></div></div>`;
document.body.append(h);
// cours qui ont notre page de lecture ; les autres s'ouvrent dans Podia
const LIRE=/^([0-9a-f]{8}-|oracle-21c|sql-server-2022-la-haute|50-(nouveaux-)?exercices-pour)/,CACHE=/^02e61694/; // 02e61694 : cours en anglais, encore vide
// nos couvertures d'abord : le code de Podia change souvent et les images disparaissaient (26/12)
const BC=new URL('couv/',SRC).href,CV=' 042cea28 1c1da21d 2cc95405 3d78fad3 472c3a27 498c47ab 53361f24 654c2c59 6de40bdc 70d558af 73ee5d20 75e4eaed 7b4e4f66 8040ef72 81f9d515 a15f9e23 aaf6c8ed adff7114 bae20da4 eda0ae74 d52c0ee8 entretien-2 exercices-sql-et-python ff50cec1 haute-dispo oracle-2 python-1 python-2 ',couv=id=>{const k=id.startsWith('oracle-21c')?'oracle-2':id.startsWith('sql-server-2022-la-haute')?'haute-dispo':/^50-nouveaux.*sql-server$/.test(id)?'entretien-2':/^50-nouveaux.*python$/.test(id)?'python-2':/^50-exercices.*python$/.test(id)?'python-1':/^[0-9a-f]{8}-/.test(id)?id.slice(0,8):id;return CV.includes(' '+k+' ')?BC+k+'.jpg':''};
const NOM=t=>t.replace(/\(y compris/,' (y compris').replace(/\s+/g,' ').trim();
const lis=async r=>new DOMParser().parseFromString(await r.text(),'text/html');
// Podia bloque l'élève sur « Set up your profile » tant que ce formulaire n'est pas validé, même quand l'étape est désactivée (28/12).
// On le valide avec les valeurs déjà remplies par Podia (nom, profil masqué). Sans nom, on demande seulement le prénom.
let prof=0;const nomme=()=>new Promise(ok=>{$('.rep').innerHTML='<form><h1>Bienvenue !</h1><p>Comment vous appelez-vous ?</p><p><input name="n" required maxlength="60" autocomplete="name" aria-label="Votre prénom" placeholder="Votre prénom"></p><button class="b" style="border:0;cursor:pointer;font-family:inherit">Voir mes cours</button></form>';$('.rep input').focus();$('.rep form').onsubmit=e=>{e.preventDefault();ok($('.rep input').value.trim())}});
const profil=async r=>{if(prof++)throw 0;const d=await lis(r),f=[...d.forms].find(x=>/profiles\/setup/.test(x.getAttribute('action')||''));if(!f)throw 0;const D=new FormData(f);for(const[k,v]of[...D])if(v instanceof File)D.delete(k);const k='account_default_profile[name]';if(!(D.get(k)||'').trim())D.set(k,await nomme()||'Élève');const x=await fetch(new URL(f.getAttribute('action'),location.origin),{method:'POST',body:D,credentials:'include'});if(!x.ok)throw 0};
const page=async u=>{let r=await fetch(u,{credentials:'include'});if(/\/account\/profiles\/setup/.test(r.url)){await profil(r);r=await fetch(u,{credentials:'include'})}if(!r.ok||/\/(login|account)\b/.test(new URL(r.url).pathname))throw 0;return lis(r)};
(async()=>{let T=[],ex='';try{const vus={};let u='/p/products';for(let n=0;n<8&&u;n++){const d=await page(u);d.querySelectorAll('.resource').forEach(r=>{const a=r.querySelector('a.resource__title')||r.querySelector('a[href*="/p/products/"]');if(!a)return;const id=(a.getAttribute('href').match(/\/p\/products\/([^/?#]+)/)||[])[1];if(!id||vus[id])return;vus[id]=1;
const c=r.cloneNode(true);c.querySelectorAll('template,.resource__actions').forEach(x=>x.remove());const m=c.textContent.match(/(\d+)\s+\D{1,14}\s(\d+)\D*\(\s*\d+\s*%/),im=(r.querySelector('.resource__image')?.getAttribute('style')||'').match(/url\(['"]?([^'")]+)/);
T.push({id,t:NOM(a.textContent),v:m?+m[1]:0,n:m?+m[2]:0,im:couv(id)||(im?im[1]:r.querySelector('.resource__image img,img[src*="cdn"]')?.src||'')})});u=[...d.querySelectorAll('turbo-frame[src*="/p/products"]')].map(f=>f.getAttribute('src'))[0]}
if(!T.length)throw 0}catch(e){return location.replace('/p/products')}
// le bouton des exercices réservés est lu dans la leçon de l'élève, jamais écrit ici
if(T.some(c=>c.id==='exercices-sql-et-python'))try{const d=await page('/p/products/exercices-sql-et-python'),a=d.querySelector('a[href*="/p/courses/"]');const e=await page(a.getAttribute('href'));ex=e.querySelector('#lesson-content a[href*="exercices.eloaformation.com"]')?.href||'';if(ex)$('#ex').href=ex}catch(e){}
T=T.filter(c=>!CACHE.test(c.id)).map(c=>({...c,u:c.id==='exercices-sql-et-python'?ex||'/p/products/'+c.id:LIRE.test(c.id)?'/'+c.id+'?lire':'/p/products/'+c.id}));
const E=T.filter(c=>c.id!=='exercices-sql-et-python'),p=E.find(c=>c.v&&c.v<c.n)||E.find(c=>/^ff50cec1/.test(c.id))||E[0],av=c=>c.v?`${c.v} leçon${c.v>1?'s':''} vue${c.v>1?'s':''} sur ${c.n}`:c.n>1?c.n+' leçons':'';
$('.rep').innerHTML=`<div><h1>${p.v?'On reprend ?':'On commence ?'}</h1><h2>${H(p.t)}</h2><div class="j"><i style="width:${p.n?100*p.v/p.n:0}%"></i></div><p>${av(p)}</p><a class="b" href="${H(p.u)}">${p.v?'Reprendre le cours':'Commencer le cours'}</a></div><a href="${H(p.u)}" tabindex="-1" aria-hidden="true">${p.im?`<img src="${H(p.im)}" alt="">`:''}</a>`;
$('#bas').innerHTML='<div class="barre"><h2>Vos '+T.length+' cours</h2><input type="search" placeholder="Chercher un cours" aria-label="Chercher un cours"></div><div class="g"></div>';
const sa=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,''),montre=()=>{const q=sa($('input').value.trim()),L=T.filter(c=>sa(c.t).includes(q));$('.g').innerHTML=L.map(c=>`<a class="c" href="${H(c.u)}"><div class="im">${c.im?`<img src="${H(c.im)}" alt="" loading="lazy">`:`<b>${H(c.t)}</b>`}<i style="width:${c.n?100*c.v/c.n:0}%"></i></div><h3>${H(c.t)}</h3><p>${c.id==='exercices-sql-et-python'?'150 exercices corrigés tout de suite':av(c)}</p></a>`).join('')||'<p class="rien">Aucun cours ne correspond. Essayez un autre mot.</p>'};
$('input').oninput=montre;montre();document.title='Mes cours – ELOA'})();
})();
