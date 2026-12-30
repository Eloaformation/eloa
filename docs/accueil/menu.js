// Menu du haut, sur toutes les pages publiques : plus gros, « Les cours » en bouton orange, « Exercices » ajouté, tout en français
(()=>{if(document.getElementById('eloa-menu'))return;{const m=document.createElement('script');m.src=new URL('titres.js?v=1',document.currentScript.src).href;document.head.append(m)}
const s=document.createElement('style');s.id='eloa-menu';s.textContent=`
header nav a{font-size:19px!important;font-weight:600!important;line-height:1.3!important}
header nav ul{align-items:center!important}
header>nav ul,header>div>nav ul{column-gap:32px!important}
header>nav a[data-eloa=cours]{display:inline-flex!important;align-items:center;min-height:46px;padding:0 22px!important;border-radius:8px;background:#e4572e!important;color:#171c36!important;font-weight:700!important;text-decoration:none!important;transition:background .15s}
header>nav a[data-eloa=cours]:hover{background:#e8704c!important}
html.eloa-c header>nav a[data-eloa=cours]{background:#fff!important}html.eloa-c header>nav a[data-eloa=cours]:hover{background:#ffffffd9!important}
/* accueil : le menu suit la largeur de la page */
@media(min-width:1101px){html.eloa-l section>div:has(>header[data-testid=header-container]){box-sizing:border-box!important;width:100%!important;max-width:none!important;margin-inline:0!important;padding-inline:clamp(18px,2.6vw,56px)!important}}
header nav a:focus-visible{outline:3px solid #ffb59f;outline-offset:3px}
header>div>a[href='/p/join']{font-size:18px!important;font-weight:700!important;background:none!important;color:#fff!important;border:0!important;box-shadow:inset 0 0 0 2px #fff!important;border-radius:8px!important}
header>div>a[href='/p/join']:hover{background:#ffffff1c!important}
@media(max-width:1250px){header nav a,header>div>a[href='/p/join']{font-size:17px!important}header>nav ul,header>div>nav ul{column-gap:20px!important}header>nav a[data-eloa=cours]{padding:0 16px!important}}`;document.head.append(s);
const FR={'Cart':'Panier','Log in':'Se connecter','Login':'Se connecter','Sign in':'Se connecter','Get started':'Commencer','Join':'Commencer','Log out':'Se déconnecter'};
const pose=()=>{/* pages de cours en couleur : bouton blanc, l'orange s'y perdrait */document.documentElement.classList.toggle('eloa-c',!!document.getElementById('eloa-cours'));document.documentElement.classList.toggle('eloa-l',!!document.getElementById('eloa-accueil'));
for(const a of document.querySelectorAll('a[href]'))if(a.getAttribute('href')!==CX&&cx(a))a.href=CX;
for(const h of document.querySelectorAll('header')){
for(const a of h.querySelectorAll('nav a')){if(a.dataset.eloa||!/\/(353465bd-[^/?]*|toutes-les-formations)$/.test(a.getAttribute('href')||''))continue;a.dataset.eloa='cours';
const li=a.closest('li')||a;/* téléphone : liens sans <li> */if(li.parentElement.querySelector('[data-eloa=exos]'))continue;
const n=li.cloneNode(true),b=n.matches('a')?n:n.querySelector('a');b.dataset.eloa='exos';b.href='https://exercices.eloaformation.com/';b.textContent='Exercices';li.after(n);const g=li.cloneNode(true),y=g.matches('a')?g:g.querySelector('a');y.dataset.eloa='blog';y.href='https://exercices.eloaformation.com/blog/';y.textContent='Blog';n.after(g)}
// le rond de l'élève connecté mène à notre page « Mes cours », pas à l'espace blanc de Podia
for(const a of h.querySelectorAll('a[href="/p/home"]')){a.href='/toutes-les-formations?mes';a.title='Mes cours';a.setAttribute('aria-label','Mes cours')}
const w=document.createTreeWalker(h,4);let t;while(t=w.nextNode()){const m=/^(\s*)([A-Za-z ]+?)(\s*(?:\(\d+\))?\s*)$/.exec(t.data);if(m&&FR[m[2]])t.data=m[1]+FR[m[2]]+m[3]}}};
// « Se connecter » : après la connexion, l'élève arrive sur notre page « Mes cours », pas dans l'espace blanc de Podia (28/12)
const CX='/account/sessions/new?redirect='+encodeURIComponent('/toutes-les-formations?mes');
const cx=a=>{const t=a.textContent.trim();let p='';try{p=new URL(a.getAttribute('href')||'',location.origin)}catch(e){}return p&&p.host===location.host&&/^\/(p\/)?(login|account\/sessions\/new)\/?$/.test(p.pathname)||(a.closest('header,nav')&&/^(Se connecter|Log ?in|Sign in)$/i.test(t))};
addEventListener('click',e=>{if(e.button||e.metaKey||e.ctrlKey)return;const a=e.composedPath().find(x=>x.matches?.('a,button'));if(a&&!a.closest('form')&&cx(a)){e.preventDefault();e.stopImmediatePropagation();location.href=CX}},true);
// Podia redessine le menu après le chargement : on repasse à chaque changement
pose();let d;new MutationObserver(()=>{clearTimeout(d);d=setTimeout(pose,60)}).observe(document.body,{childList:true,subtree:true})})();
