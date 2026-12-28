// Pont ELOA (28/12/2026) : page chargée en arrière-plan par exercices.eloaformation.com.
// Elle lit une leçon avec la session de l'élève et renvoie l'adresse du lecteur vidéo. Sans accès au cours, Podia ne donne pas la leçon et on répond « rien ».
// La solution est toujours la dernière vidéo de la leçon ; dans les cours SQL, la première est l'énoncé.
(()=>{const EXO='https://exercices.eloaformation.com';if(parent===self)return;
addEventListener('message',async m=>{if(m.origin!==EXO||!m.data||m.data.eloa!=='video')return;const l=String(m.data.l);let v='';
try{if(!/^\/p\/courses\/[a-z0-9-]+\/\d+\/\d+$/.test(l))throw 0;const r=await fetch(l,{credentials:'include'});const c=[...new DOMParser().parseFromString(await r.text(),'text/html').querySelectorAll('#lesson-content [src*=".cloudflarestream.com/"]')].pop();const u=new URL(c.getAttribute('src'));v=u.origin+'/'+u.pathname.split('/')[1]}catch(e){}
m.source.postMessage({eloa:'video',l,v},EXO)});
parent.postMessage({eloa:'pret'},EXO)})();
