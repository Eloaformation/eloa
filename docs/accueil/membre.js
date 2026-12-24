// L'élève a déjà ce cours (abonnement, essai ou achat) : le bouton d'achat devient « Ouvrir le cours »
(()=>{const BASE=new URL('.',document.currentScript.src).href;{const m=document.createElement('script');m.src=BASE+'menu.js?v=1';document.head.append(m)}let n=0;const essai=()=>{const b=document.getElementById('eloa-cours');if(!b)return false;const s=b.shadowRoot||b;if(!s.querySelector('a[href*="/buy"]'))return false;
const p=[...document.querySelectorAll('a[href]')].filter(a=>!b.contains(a)).map(a=>[a,a.getAttribute('href')]);
if(p.some(x=>/\/buy(\?|$)/.test(x[1])))return false;
const c=p.find(x=>/^(https:\/\/cours\.eloaformation\.com)?\/p\/courses\//.test(x[1])&&/^(start|view|continue|resume|commencer|voir|continuer|reprendre) /i.test(x[0].textContent.trim()));if(!c)return false;
s.querySelectorAll('a[href*="/buy"]').forEach(a=>{a.href=location.pathname+'?lire';/* notre page de lecture */a.textContent='Ouvrir le cours'});
s.querySelectorAll('a[href*="/p/join"]').forEach(a=>{(a.closest('p')||a).remove()});
const h=s.querySelector('.ach');if(h){[...h.children].forEach(x=>{if(x.tagName!=='A')x.remove()});const t=document.createElement('span');t.textContent='Vous avez déjà accès à ce cours.';h.append(t)}
const f=s.querySelector('.fin p');if(f)f.textContent='Vous avez déjà accès à ce cours.';return true};
const t=setInterval(()=>{if(essai()||++n>80)clearInterval(t)},150)})();
