// ————— affichage —————
const $=x=>document.getElementById(x),H=x=>String(x).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const IC={ok:'M9.2 16.6 4.9 12.3l-1.8 1.8 6.1 6.1L21.4 8 19.6 6.2z',cad:'M17 9V7A5 5 0 0 0 7 7v2H5v12h14V9zm-8 0V7a3 3 0 0 1 6 0v2z',play:'M7 4v16l13-8z',non:'m18.4 7-1.4-1.4-5 5-5-5L5.600 7l5 5-5 5L7 18.4l5-5 5 5 1.400-1.4-5-5z',att:'M12 3 1.500 21h21zm-1 7h2v5h-2zm0 6.500h2v2h-2z'};
const ic=n=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${IC[n]}"/></svg>`;
// couleur de chaque exercice : la même que dans sa vidéo
const COL={0:'#d4491c',1:'#2a7f86',2:'#b3283a',16:'#2f3f86',17:'#1f7d4d',18:'#7a3db8',19:'#c2255c',20:'#0b7285',21:'#a85500',3:'#1b2550',4:'#1b2550',5:'#1b2550',22:'#2b6cb0',23:'#c43f0b',24:'#5f3dc4',25:'#2f7d32',26:'#a61e4d'};
// ce qu'on voit sur la tuile : le résultat à obtenir (gratuits) ou la table de départ (membres)
const TU={0:'client|produit|montant;Léa|Écran|200;Léa|Souris|40;Karim|Souris|20',1:'ville|nb_clients|total;Lyon|2|20;Nice|1|0;Paris|2|690',2:'id|nom|ville;1|Léa|Paris;2|Karim|Lyon;3|Inès|Paris',16:'jour;1;2;3',17:'id|nom|salaire;1|Léa|3200;2|Karim|4500;3|Inès|3800',18:'nom|service_id|salaire;Léa|1|3200;Karim|1|4100;Inès|2|3800',19:'nom|salaire|manager_id;Léa|5000|NULL;Karim|3900|1;Inès|4200|2',20:'id|email|ville;1|lea@mail.fr|Paris;2|karim@mail.fr|Lyon;3|lea@mail.fr|Nice',21:'id|nom|manager_id;1|Léa|NULL;2|Karim|1;3|Inès|1',
22:'ventes = [\n  {"client": "Léa", "montant": 200},\n  {"client": "Karim", "montant": 20},\n  {"client": "Léa", "montant": 40},',23:'ventes = [10, 40, 10, 70, 10, 40]\ntaille = 3\n\n[10, 25, 20, 40, 30, 40]',24:'mails = [\n  "Lea@mail.fr",\n  "karim@mail.fr",\n  "  lea@mail.fr ",',25:'clients = [\n  {"id": 1, "nom": "Léa"},\n  {"id": 2, "nom": "Karim"},\n  {"id": 3, "nom": "Hugo"},',26:'journal = [\n  "… ERREUR disque plein",\n  "… INFO sauvegarde finie",\n  "… ERREUR connexion refusée",'};
const QU={0:'Le nom du client, le produit, et le montant de chaque commande.',1:'Toutes les villes, même celles qui n\'ont rien acheté.',2:'Trouver les clients qui n\'ont jamais commandé d\'écran.',16:'Combien de jours de connexion d\'affilée ?',17:'La question préférée des recruteurs.',18:'Un gagnant par service, et les ex æquo comptent.',19:'Certains employés gagnent-ils plus que leur propre manager ?',20:'Un fichier importé trois fois, des clients en double.',21:'Du directeur jusqu\'au dernier niveau, avec une seule requête.',22:'Combien chaque client a-t-il dépensé ?',23:'La tendance des ventes, sur trois jours.',24:'Nettoyer une liste d\'adresses, sans perdre l\'ordre.',25:'Deux fichiers différents, un seul résumé par client.',26:'Quelles erreurs cette nuit, et combien de fois ?'};
const NUM=k=>k<3?k+1:k<6?k-2:k<16?k-5:k<22?k-12:k-21,AD=k=>'#'+(k<3||k>15&&k<22?'exercice-':k<6?'defi-':k<16?'echauffement-':'python-')+NUM(k);
const E=k=>EX[k]||TE[k];
function tuile(k){const e=E(k),libre=!!EX[k],et=done[k]?ic('ok')+'Réussi':TE[k]?(libre?'Membre':ic('cad')+'Membres'):'Gratuit',x=TU[k];
return `<a class="t" style="--k:${COL[k]}" href="${AD(k)}"><div class="e"><span>${isPy(k)?'Python':'Exercice'} ${NUM(k)}</span><span>${et}</span></div><h3>${e.t}</h3><p>${QU[k]}</p><div class="m">${isPy(k)?`<div class="mt py">${H(x)}</div>`:`<div class="mt">${x.split(';').map(r=>`<div>${r.split('|').map(c=>`<span>${c}</span>`).join('')}</div>`).join('')}</div>`}</div></a>`}
function list(){const li=k=>`<a href="${AD(k)}"><b>${NUM(k)}</b>${E(k).t}${done[k]?ic('ok'):''}</a>`,n=(o,z)=>{const f=o.filter(k=>done[k]).length;$(z).textContent=f?f+' réussi'+(f>1?'s':'')+' sur '+o.length:''};
$('mSQL').innerHTML=[0,1,2,16,17,18,19,20,21].map(tuile).join('');$('mPY').innerHTML=OP.map(tuile).join('')+'<div class="t v"><h3>La suite arrive</h3><p>De nouveaux exercices sont en préparation, en SQL et en Python. PowerShell viendra ensuite.</p></div>';
$('lDEF').innerHTML=[3,4,5].map(li).join('');$('lDEB').innerHTML=[6,7,8,9,10,11,12,13,14,15].map(li).join('');n(OS,'done');n(OP,'doneP')}
const hud=()=>{},show2=list;

// ————— un exercice —————
const BR={};let vu=-1;
function cadre(k){const e=E(k);if(vu>=0&&!pay&&EX[vu])BR[vu]=q.value;$('vaccueil').hidden=true;$('vex').hidden=false;$('vex').style.setProperty('--k',COL[k]||'#1b2550');$('t').textContent=NUM(k)+'. '+e.t;document.title=e.t+' – ELOA Exercices';$('retour').href=isPy(k)?'#python':'#exos';$('ctx').textContent=e.c||'';$('film').innerHTML=e.v?FILM(e):''}
function show(){const e=EX[i],P=e.py;cadre(i);pay=0;vu=i;$('payb').hidden=true;['exo','dem','donnees','attd'].forEach(x=>$(x).hidden=false);
if(e.sql&&db){for(const n of e.tbls)db.run('DROP TABLE IF EXISTS '+n);db.run(e.sql);for(const n of e.tbls)TBL[n]=tab(db.exec('SELECT * FROM '+n))}
exq.textContent=P?'print('+e.data.split(' ')[0]+')':'SELECT * FROM '+e.tbls[0];aide1.textContent=P?'Pour regarder les données, ajoute par exemple':'Pour regarder une table, tape par exemple';
titT.textContent=P?'Les données':e.tbls.length>1?'Les tables':'La table';edT.textContent=P?'Ton code Python':'Ta requête SQL';$('hl').parentNode.style.setProperty('--h',P?'270px':'190px');
attd.open=false;att_.innerHTML='';creer.hidden=!!P||!e.v;creer.open=false;if(e.v&&!P)ddl.textContent=DDL(e.tbls);
tag.textContent=(e.lv||'').replace(/^.*? · /,'').replace(/TROIS TABLES|(?<=FUSION )PAR DICTIONNAIRE|RÉCURSIVE|DÉBUTANT/g,x=>x.toLowerCase()).replace('AUTO-JOINTURE','Auto-jointure');if(P)tag.textContent=tag.textContent[0]+tag.textContent.slice(1).toLowerCase();$('d').textContent=e.d;const D=e.desc||DESC;
schemaTables.innerHTML=P?`<div style="width:100%"><p>${e.dx}</p><pre class="donnees">${H(e.data)}</pre></div>`:db?e.tbls.map(n=>`<div class="tbl"><h3>${n}</h3>${D[n]?`<p>${D[n][0]}</p>`:''}${TBL[n]}${D[n]?'<dl>'+Object.entries(D[n][1]).map(([c,x])=>`<div><dt>${c}</dt><dd>${x}</dd></div>`).join('')+'</dl>':''}</div>`).join(''):'Chargement…';
q.value=BR[i]||(P?`def ${e.fn}(${e.sig}):\n    `:'SELECT ');vide();color()}
function go(k){i=k;show();window.scrollTo(0,0)}
function lock(k){if(P4){go(k);return}cadre(k);pay=k;const e=TE[k];tag.textContent='Réservé aux membres';$('payb').hidden=false;['exo','dem','donnees','attd','creer'].forEach(x=>$(x).hidden=true);payH.textContent='Cet exercice est réservé aux membres';window.scrollTo(0,0)}
function pos(k){if(TE[k]&&!P4)lock(k);else go(k)}
function nxt(){const o=isPy(pay||i)?OP:OS;location.hash=AD(o[(o.indexOf(pay||i)+1)%o.length])}
let yA=0;function route(){const k=DEFI();if(k>=0){if(!$('vaccueil').hidden)yA=scrollY;return pos(k)}const de=!$('vex').hidden;if(de&&vu>=0&&!pay)BR[vu]=q.value;$('vex').hidden=true;$('vaccueil').hidden=false;document.title='Exercices SQL et Python corrigés en ligne – ELOA Formation';pay=0;list();const c=location.hash.slice(1),z=/^(exos|python|offre)$/.test(c)&&$(c);if(de&&yA&&c!='offre')scrollTo({top:yA,behavior:'instant'});else if(z)z.scrollIntoView();else if(c=='accueil')scrollTo(0,0);yA=0}
addEventListener('hashchange',route);

const FILM=e=>`<div class="film ${e.v[0]=='d'?'vt':''}"><video id="vd" preload="none" playsinline poster="video/${e.v}.jpg" src="video/${e.v}.mp4"></video><button type="button" onclick="this.style.display='none';vd.controls=true;vd.play()"><i>${ic('play')}</i><span>${e.v[0]=='d'?'Voir la vidéo du défi':"Lancer l'énoncé en vidéo"}</span></button></div>`;
function tab(r){if(!r.length)return'<p>Aucune ligne.</p>';return'<div class="tw"><table><tr>'+r[0].columns.map(c=>`<th>${H(c)}</th>`).join('')+'</tr>'+r[0].values.map(v=>'<tr>'+v.map(x=>`<td>${x===null?'<span class="nul">NULL</span>':H(x)}</td>`).join('')+'</tr>').join('')+'</table></div>'}

// couleurs du code
const MS='SELECT|FROM|WHERE|GROUP|ORDER|BY|HAVING|INNER|LEFT|RIGHT|FULL|OUTER|CROSS|JOIN|ON|AS|AND|OR|NOT|IN|EXISTS|IS|NULL|CASE|WHEN|THEN|ELSE|END|WITH|UNION|ALL|DISTINCT|TOP|OVER|PARTITION|ROWS|BETWEEN|PRECEDING|FOLLOWING|CURRENT|ROW|UNBOUNDED|DESC|ASC|LIKE|COUNT|SUM|AVG|MIN|MAX|COALESCE|ISNULL|LAG|LEAD|RANK|DENSE_RANK|ROW_NUMBER|CREATE|TABLE|INSERT|INTO|VALUES|LIMIT',MP='def|return|for|in|if|elif|else|while|not|and|or|is|None|True|False|import|from|as|with|try|except|break|continue|pass|lambda|yield|class|print|len|range|sum|sorted|set|dict|list|max|min|enumerate|zip|str|int';
const RS=new RegExp(`(--.*)|(N?'(?:[^']|'')*'?)|\\b(${MS})\\b|\\b(\\d+(?:\\.\\d+)?)\\b`,'gi'),RP=new RegExp(`(#.*)|("(?:[^"\\\\\\n]|\\\\.)*"?|'(?:[^'\\\\\\n]|\\\\.)*'?)|\\b(${MP})\\b|\\b(\\d+(?:\\.\\d+)?)\\b`,'g');
const CO=(x,py)=>{let o='',p=0;for(const m of x.matchAll(py?RP:RS)){o+=H(x.slice(p,m.index))+`<span class="${m[1]?'cm':m[2]?'st':m[3]?'kw':'nb'}">${H(m[0])}</span>`;p=m.index+m[0].length}return o+H(x.slice(p))};
function color(){$('hl').innerHTML=CO(q.value,isPy(i))+'\n '}
q.addEventListener('input',color);

// messages
const vide=()=>{msg.innerHTML=res.innerHTML=vid.innerHTML='';msg.className='';taille()};
const taille=()=>{const d=$('dr');d.classList.toggle('long',d.offsetHeight>innerHeight-24)};
const dis=(c,titre,suite='')=>{msg.className=c;msg.innerHTML=`<div class="tt">${c=='ok'?ic('ok'):c=='ko'?ic('non'):c=='er'?ic('att'):''}${titre}</div>${suite}`;if(c=='er')msg.className='ko';voirSortie()};
const voirSortie=()=>{taille();const b=msg.getBoundingClientRect();if(b.top>innerHeight-120||b.top<0)msg.scrollIntoView({block:'center'})};
const EXPL=e=>`<pre>${CO(e.sf||e.s,e.py)}</pre>${e.x?`<div class="expl"><h2>Pourquoi ça marche</h2><ol>${e.x.map(x=>`<li>${x}</li>`).join('')}</ol></div>`:''}`;
function video(e){vid.innerHTML=e.vl?`<div class="vid"><h2>La leçon qui explique ça</h2><p>Olivier te montre « ${e.le} » pas à pas, ${e.py?'en Python':'dans SQL Server'}.</p><a class="b" href="${e.vl}" target="_blank" rel="noopener">${ic('play')}Voir la leçon</a>${e.vlf?`<p>Cette leçon est gratuite. Elle fait partie du cours <a href="${e.lk}" target="_blank" rel="noopener">${e.lkn}</a>.</p>`:`<p>Elle est réservée aux élèves du cours <a href="${e.lk}" target="_blank" rel="noopener">${e.lkn}</a>${e.lkd===''?'':' ('+(e.lkd||'188 leçons, 10 heures')+')'}. Pas encore élève ? <a href="${e.vg}" target="_blank" rel="noopener">Regarde un extrait gratuit : ${e.vgt}</a>.</p>`}</div>`:`<div class="vid"><h2>Pour aller plus loin</h2><p>Le cours complet : ${e.lkn}.</p><a class="b" href="${e.lk}" target="_blank" rel="noopener">Voir le cours</a></div>`;taille()}
function reussi(){if(!done[i]){done[i]=1;xp+=100}save();list()}
function hint(){res.innerHTML=vid.innerHTML='';dis('','Indice',`<p>${H(EX[i].h)}</p>`)}
function corr(){const e=EX[i];if(!e.py&&!db)return;res.innerHTML=e.py?'':tab(db.exec(e.s));dis('','La correction',EXPL(e));video(e)}
function att(){const e=EX[i];if(e.py){att_.innerHTML='<pre>'+H(e.fn+'('+e.tests[0][0].replace(/^\(|,?\)$/g,'')+')\n→ '+e.tests[0][1].replace(/([,:])(?! )/g,'$1 '))+'</pre>';return}if(db)att_.innerHTML=tab(db.exec(e.s))}
function run(){const e=EX[i];if(e.py)return runPy();if(!db)return;vid.innerHTML='';try{const r=db.exec(TSQL(q.value)),A=norm(db.exec(e.s),e.ord),bon=norm(r,e.ord)==A;res.innerHTML=tab(r);const voir=q.value.match(/^\s*select\s+(?:top\s*\(?\d+\)?\s+)?\*\s+from\s+(?:dbo\.)?\[?(\w+)\]?\s*;?\s*$/i);
if(bon){reussi();dis('ok','C\'est juste !',e.x?`<p>Compare avec la correction.</p>${EXPL(e)}`:'');video(e)}else if(voir)dis('','La table '+H(voir[1]),"<p>Voici ses données. À toi d'écrire la requête demandée.</p>");else dis('ko','Pas encore','<p>Ta requête fonctionne, mais le résultat n\'est pas celui demandé. Le voici :</p>')}catch(x){res.innerHTML='';dis('er','La requête ne passe pas',`<p><code>${H(x.message)}</code></p>`)}taille()}

// ————— membres —————
const b64=x=>Uint8Array.from(atob(x),c=>c.charCodeAt(0));
async function unlock(auto){try{const k0=await crypto.subtle.importKey('raw',new TextEncoder().encode(code.value.trim().toUpperCase()),'PBKDF2',false,['deriveKey']),k=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b64(X4.s),iterations:200000,hash:'SHA-256'},k0,{name:'AES-GCM',length:256},false,['decrypt']);const e=JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:b64(X4.i)},k,b64(X4.d))));[16,17,18,19,20,21,25,26].forEach((k,n)=>EX[k]=e[n]);P4=1;try{localStorage.setItem('eloa_code',code.value.trim())}catch(z){}if(pay)go(pay);list()}catch(z){if(auto===1){code.value='';return}cmsg.textContent='Ce code ne marche pas. Vérifie-le, ou écris-nous.'}}
