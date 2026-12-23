// Accès des membres. Le contenu réservé est dans membres.json, chiffré. Aucun code en clair ici.
//   node acces.js ajouter ANCIEN_CODE   -> crée un nouveau code, l'ancien marche encore ; écrit le nouveau sur la sortie
//   node acces.js retirer CODE_GARDE    -> rechiffre tout : seul CODE_GARDE marche ensuite
//   node acces.js essayer CODE          -> dit si le code ouvre les exercices
//   node acces.js contenu CODE fichier.json [k,k] -> ajoute ou remplace des exercices, et retire ceux de la liste k,k (chaque exercice a son numéro interne k)
const fs=require('fs'),c=require('crypto').webcrypto,F=__dirname+'/membres.json',b=x=>Buffer.from(x).toString('base64'),u=x=>Buffer.from(x,'base64'),R=n=>c.getRandomValues(new Uint8Array(n));
const cle=async(code,s)=>c.subtle.deriveKey({name:'PBKDF2',salt:s,iterations:200000,hash:'SHA-256'},await c.subtle.importKey('raw',Buffer.from(code.trim().toUpperCase()),'PBKDF2',false,['deriveKey']),{name:'AES-GCM',length:256},false,['encrypt','decrypt']);
const enc=async(k,x)=>{const i=R(12);return{i:b(i),d:b(await c.subtle.encrypt({name:'AES-GCM',iv:i},k,x))}},dec=async(k,o)=>Buffer.from(await c.subtle.decrypt({name:'AES-GCM',iv:u(o.i)},k,u(o.d)));
const emb=async(code,ck)=>{const s=R(16);return{s:b(s),...await enc(await cle(code,s),ck)}},ckey=x=>c.subtle.importKey('raw',x,'AES-GCM',false,['encrypt','decrypt']);
const ouvre=async(M,code)=>{for(const w of M.w)try{const ck=await dec(await cle(code,u(w.s)),w);return{ck,clair:await dec(await ckey(ck),M)}}catch(e){}throw Error('ce code ne marche pas')};
const neuf=async(clair,code)=>{const ck=R(32);return{...await enc(await ckey(ck),clair),w:[await emb(code,ck)]}};
module.exports={neuf,ouvre};
if(require.main===module)(async()=>{const[,,quoi,code]=process.argv;if(!code)throw Error('il manque le code');const M=JSON.parse(fs.readFileSync(F)),o=await ouvre(M,code);
if(quoi=='essayer')return console.log('ce code marche, '+JSON.parse(o.clair).length+' exercices');
if(quoi=='contenu'){const T=JSON.parse(o.clair).map((e,j)=>({k:e.k||[16,17,18,19,20,21,25,26][j],...e})),N=JSON.parse(fs.readFileSync(process.argv[4])),O=(process.argv[5]||'').split(',').map(Number);for(let j=T.length;j--;)if(O.includes(T[j].k))T.splice(j,1);for(const e of N){const j=T.findIndex(z=>z.k==e.k);if(j<0)T.push(e);else T[j]=e}Object.assign(M,await enc(await ckey(o.ck),Buffer.from(JSON.stringify(T))));fs.writeFileSync(F,JSON.stringify(M));return console.log(T.length+' exercices réservés')}
if(quoi=='ajouter'){const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',n='ELOA-'+[...R(8)].map(x=>A[x%32]).join('');M.w.push(await emb(n,o.ck));fs.writeFileSync(F,JSON.stringify(M));return console.log(n)}
if(quoi=='retirer'){fs.writeFileSync(F,JSON.stringify(await neuf(o.clair,code)));return console.log('seul ce code marche maintenant')}throw Error('commande inconnue')})().catch(e=>{console.error('ERREUR :',e.message);process.exit(1)});
