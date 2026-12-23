function pyOn(){if(W)return;prete=0;W=new Worker(URL.createObjectURL(new Blob([WSRC],{type:'text/javascript'})));W.onmessage=m=>{if(m.data.pret)prete=1}}
async function runPy(){const e=EX[i],k=i;pyOn();vid.innerHTML='';res.innerHTML='';dis('att',prete?'Ton code tourne…':'Je prépare Python…',prete?'':'<p>La première fois, ça prend quelques secondes.</p>');
 const w=W;const r=await new Promise(ok=>{let t;const go=()=>{prete=1;dis('att','Ton code tourne…');w.postMessage({code:q.value,data:e.data,fn:e.fn,tests:e.tests,moteur:MOTEUR});t=setTimeout(()=>{w.terminate();W=null;ok({long:1})},10000)};w.onmessage=m=>{if(m.data.pret)go();else{clearTimeout(t);ok(m.data)}};w.onerror=()=>ok({panne:1});if(prete)go()});
 if(k!=i||pay||$('vex').hidden)return;const out=r.out?'<p>Ce que ton code affiche :</p><pre>'+H(r.out)+'</pre>':'';
 if(r.panne){W=null;return dis('er',"Python n'a pas pu se charger","<p>Vérifie ta connexion, puis réessaie.</p>")}
 if(r.long)return dis('er','Ton code est trop long','<p>Il tournait depuis plus de 10 secondes, je l\'ai arrêté. Tu as peut-être une boucle sans fin.</p>');
 if(r.rien)return dis('','Ton code tourne','<p>Maintenant, écris la fonction <code>'+e.fn+'</code>.</p>'+out);
 if(r.err)return dis('er','Il y a une erreur','<p><code>'+H(r.err)+'</code></p>'+(r.appel?'<p>En testant :</p><pre>'+H(r.appel)+'</pre>':'')+out);
 if(r.faux)return dis('ko','Pas encore','<p>'+(r.test?'Ta fonction marche sur l\'exemple, mais pas sur ce test :':'Sur l\'exemple :')+'</p><pre>'+H(r.appel)+'\n\nTa réponse : '+H(r.recu)+'\nOn attend  : '+H(r.attendu)+'</pre>'+out);
 reussi();dis('ok','C\'est juste !','<p>'+r.ok+' tests réussis sur '+e.tests.length+'. Le résultat :</p><pre>'+H(r.recu)+'</pre>'+out+'<p>Compare avec la correction.</p>'+EXPL(e));video(e)}
// confort de saisie : Ctrl+Entrée, et en Python la tabulation et le retrait automatique
q.addEventListener('keydown',ev=>{if((ev.ctrlKey||ev.metaKey)&&ev.key=='Enter'){ev.preventDefault();return run()}if(!isPy(i)||pay)return;const a=q.selectionStart,v=q.value,put=x=>{ev.preventDefault();q.setRangeText(x,a,q.selectionEnd,'end');color()};if(ev.key=='Tab'&&!ev.shiftKey)put('    ');else if(ev.key=='Enter'){const l=v.slice(v.lastIndexOf('\n',a-1)+1,a);put('\n'+l.match(/^ */)[0]+(/:\s*$/.test(l)?'    ':''))}});
addEventListener('hashchange',()=>{if(isPy(i)&&!pay&&!$('vex').hidden)pyOn()});

// l'image d'accueil : la jointure de l'exercice 1
{const T=(x,y,w,n,c,R,hi)=>{const L=w/c.length;return `<rect x="${x}" y="${y}" width="${w}" height="${72+R.length*34}" rx="6" fill="#fff"/><text x="${x+14}" y="${y+25}" font-weight="700" fill="#d4491c">${n}</text><g font-size="16">${c.map((h,j)=>`<text x="${x+14+j*L}" y="${y+54}" fill="#555d7c">${h}</text>`).join('')}</g><path d="M${x} ${y+66}h${w}" stroke="#1b2550" stroke-width="2"/>${hi<0?'':`<rect x="${x}" y="${y+68+hi*34}" width="${w}" height="33" fill="#ffd9c9"/>`}${R.map((r,k)=>r.map((v,j)=>`<text x="${x+14+j*L}" y="${y+91+k*34}" fill="#1b2550" font-weight="${k==hi?700:400}">${v}</text>`).join('')).join('')}`};
const F='#ff8a5c';$('join').innerHTML=`<g font-family="Jost,sans-serif" font-size="18">${T(34,0,170,'clients',['id','nom'],[[1,'Léa'],[2,'Karim'],[3,'Inès']],0)}${T(410,40,210,'produits',['id','nom','prix'],[[1,'Clavier',50],[2,'Souris',20],[3,'Écran',200]],2)}${T(110,216,330,'commandes',['client_id','produit_id','quantite'],[[1,3,1],[1,2,2],[2,2,1]],0)}
<g fill="none" stroke="${F}" stroke-width="5" stroke-linecap="round"><path d="M34 85C0 85 8 130 14 180C22 260 50 300 100 300"/><path d="M516 212C516 280 500 300 450 300"/><path d="M275 395V416"/></g><g fill="${F}"><circle cx="34" cy="85" r="8"/><circle cx="104" cy="300" r="8"/><circle cx="516" cy="211" r="8"/><circle cx="446" cy="300" r="8"/></g>
<rect x="70" y="416" width="410" height="54" rx="6" fill="#d4491c"/><g fill="#fff" font-size="22" font-weight="700"><text x="96" y="451">Léa</text><text x="220" y="451">Écran</text><text x="360" y="451">200 €</text></g></g>`}

// ————— départ —————
try{const m=self.MB||localStorage.getItem('eloa_code');if(m){code.value=m;unlock(1)}}catch(e){}
route();
initSqlJs(SQLCFG).then(S=>{db=new S.Database();for(const [f,a,z] of [['YEAR',0,4],['MONTH',5,7],['DAY',8,10]])db.create_function(f,d=>d===null?null:+String(d).slice(a,z));db.create_function('LEFT',(t,n)=>t===null?null:String(t).slice(0,n));db.create_function('RIGHT',(t,n)=>t===null?null:n>0?String(t).slice(-n):'');db.create_function('UPPER',t=>t===null?null:String(t).toUpperCase());db.create_function('LOWER',t=>t===null?null:String(t).toLowerCase());db.run(BASE);['clients','commandes','produits','eleves','notes','cours','factures','jours','boutiques'].forEach(n=>TBL[n]=tab(db.exec('SELECT * FROM '+n)));if(!$('vex').hidden&&!pay)show()});
