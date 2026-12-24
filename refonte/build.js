// construit docs/index.html à partir des morceaux de ce dossier : node build.js
const fs=require('fs');process.chdir(__dirname);const L=fs.readFileSync('base.html','utf8').split('\n');
const g=n=>L[n-1],deb=(n,s)=>{if(!g(n).startsWith(s))throw Error(n+' : '+g(n).slice(0,60));return g(n)};
const a=x=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${x}"/></svg>`;
let corps=fs.readFileSync('corps.html','utf8').replaceAll('%OK%',a('M9.2 16.6 4.9 12.3l-1.8 1.8 6.1 6.1L21.4 8 19.6 6.2z')).replace('%G%',a('M15.500 4 17 5.500 10.500 12 17 18.500 15.500 20l-8-8z')).replace('%D%',a('M8.500 4 7 5.500 13.500 12 7 18.500 8.500 20l8-8z')).replace('%P%',a('M7 4v16l13-8z'));
const app=fs.readFileSync('app.js','utf8'),py=fs.readFileSync('py.js','utf8');
const sql=L.slice(119,128).join('\n').match(/db\.run\(`([\s\S]*?)`\)/)[1].replace(/\b(nom|ville|matiere|titre|boutique)(?=[,)])/g,'$1 COLLATE NOCASE');
const PUB=JSON.parse(fs.readFileSync('membres-public.json','utf8')),pubs=JSON.stringify(PUB);
const data=[...L.slice(77,111)].join('\n').replace('const X4=0;',()=>'const X4='+fs.readFileSync('membres.json','utf8')+';')+'\n'+fs.readFileSync('ech.js','utf8')+'\nfor(const e of '+JSON.stringify(JSON.parse(fs.readFileSync('gratuits.json','utf8')))+')EX[e.k]=e;\n';deb(99,'const X4=');deb(144,'const DESC=');
const reste=[deb(113,'const DEFI').replace("/^#exercice-([1-9])$/);if(x)return x[1]<4?x[1]-1:+x[1]+12;","/^#exercice-(\\d+)$/);if(x)return x[1]<4?x[1]-1:x[1]<10?+x[1]+12:PUB.some(e=>e.k==+x[1]+190)?+x[1]+190:-1;").replace("return x?+x[1]+21:location.hash=='#python'?22:-1","if(x)return +x[1]+21;x=location.hash.match(/^#echauffement-(\\d+)$/);return x&&S0[x[1]-1]||-1"),"const PUB="+pubs+",OS=[...S0,0,1,2,17,19,...PUB.filter(e=>e.niv==1).map(e=>e.k),3,4,5,16,18,20,21,...PUB.filter(e=>e.niv==2).map(e=>e.k)],OP=[22,23,24,25,26],isPy=k=>k>=22&&k<100;",
deb(115,'let db').replace(',st=0',''),deb(116,'try{'),'let pay=0,P4=0,TBL={};',deb(118,'const save'),deb(134,'const norm'),deb(136,'// syntaxe'),deb(137,'const TSQL'),deb(144,'const DESC'),deb(146,'const DDL')].join('\n');
const mot=[deb(156,'// Python'),deb(157,'let W'),deb(158,'const WSRC'),...L.slice(158,188)].join('\n');
let tete=fs.readFileSync('tete.html','utf8').replace('<!--GA-->',"<script>/* lien membre : ouvre les exercices sans code à taper, et retire le code de l'adresse avant les statistiques */{const m=location.hash.match(/^#membre-([A-Za-z0-9-]+)$/);if(m){try{localStorage.setItem('eloa_code',m[1])}catch(e){}self.MB=m[1];history.replaceState(null,'',location.pathname+location.search)}}</script>\n"+L.slice(2,5).join('\n'));
const SOLV=JSON.stringify(fs.readdirSync('../docs/video').filter(f=>/^solution-.*\.mp4$/.test(f)).map(f=>f.slice(9,-4)));
const mk=(cfg,t)=>t+corps+'<script src="https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.10.3/sql-wasm.js"></script>\n<script>\n'+data+'\n'+reste+'\nconst SOLV='+SOLV+',BASE=`'+sql+'`;\nconst SQLCFG='+cfg+';\n'+app+mot+'\n'+py+'</script></body></html>\n';
fs.writeFileSync('../docs/index.html',mk('{locateFile:f=>"https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.10.3/"+f}',tete));
