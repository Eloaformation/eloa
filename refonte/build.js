const fs=require('fs'),S='/home/claude/eloa10/docs/index.html',L=require('child_process').execSync('git -C /home/claude/eloa10 show 31b6b4b:docs/index.html',{maxBuffer:1e8}).toString().split('\n');
const g=n=>L[n-1],deb=(n,s)=>{if(!g(n).startsWith(s))throw Error(n+' : '+g(n).slice(0,60));return g(n)};
const a=x=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${x}"/></svg>`;
let corps=fs.readFileSync('corps.html','utf8').replaceAll('%OK%',a('M9.2 16.6 4.9 12.3l-1.8 1.8 6.1 6.1L21.4 8 19.6 6.2z')).replace('%G%',a('M15.500 4 17 5.500 10.500 12 17 18.500 15.500 20l-8-8z')).replace('%D%',a('M8.500 4 7 5.500 13.500 12 7 18.500 8.500 20l8-8z')).replace('%P%',a('M7 4v16l13-8z'));
const app=fs.readFileSync('app.js','utf8'),py=fs.readFileSync('py.js','utf8');
const sql=L.slice(119,128).join('\n').match(/db\.run\(`([\s\S]*?)`\)/)[1];
const data=[...L.slice(77,111)].join('\n');deb(99,'const X4=');deb(144,'const DESC=');
const reste=[deb(113,'const DEFI').replace("return x?+x[1]+21:location.hash=='#python'?22:-1","if(x)return +x[1]+21;x=location.hash.match(/^#echauffement-(\\d+)$/);return x&&x[1]>0&&x[1]<11?+x[1]+5:-1"),"const OS=[6,7,8,9,10,11,12,13,14,15,0,1,2,17,19,3,4,5,16,18,20,21],OP=[22,23,24,25,26],isPy=k=>k>=22;",
deb(115,'let db').replace(',st=0',''),deb(116,'try{'),'let pay=0,P4=0,TBL={};',deb(118,'const save'),deb(134,'const norm'),deb(136,'// syntaxe'),deb(137,'const TSQL'),deb(144,'const DESC'),deb(146,'const DDL')].join('\n');
const mot=[deb(156,'// Python'),deb(157,'let W'),deb(158,'const WSRC'),...L.slice(158,188)].join('\n');
let tete=fs.readFileSync('tete.html','utf8').replace('<!--GA-->',L.slice(2,5).join('\n'));
const mk=(cfg,t)=>t+corps+'<script src="https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.10.3/sql-wasm.js"></script>\n<script>\n'+data+'\n'+reste+'\nconst BASE=`'+sql+'`;\nconst SQLCFG='+cfg+';\n'+app+mot+'\n'+py+'</script></body></html>\n';
fs.writeFileSync('site/index.html',mk('{locateFile:f=>"https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.10.3/"+f}',tete));
// maquette : même page, sans statistiques, moteur SQL joint
const b64=f=>'data:font/woff2;base64,'+fs.readFileSync(f).toString('base64');
fs.mkdirSync('maquette',{recursive:true});fs.writeFileSync('maquette/index.html',mk('{}',tete.replace('polices/jost.woff2" as','#" as').replace(/<link rel="preload".*?>\n/,'').replace('polices/jost.woff2',b64('site/polices/jost.woff2')).replace('polices/mono.woff2',b64('site/polices/mono.woff2')).replace(L.slice(2,5).join('\n'),'<meta name="claude:search" content="Maquette du nouveau site d\'exercices SQL et Python ELOA. On choisit un exercice, on regarde l\'énoncé, on écrit sa requête et on voit la correction.">').replace(/<title>.*?<\/title>/,'<title>Nouveau site exercices</title>')).replace('https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.10.3/sql-wasm.js','sql-asm.js'));
