// un développeur qui se gratte la tête, dessiné à la main : man(ctx,t) sur 1000 × 1000
const HM=(()=>{let S=7;const rnd=()=>{S=(S*16807)%2147483647;return S/2147483647},R=(a,b)=>a+(b-a)*rnd(),mk=()=>{const c=document.createElement('canvas');c.width=c.height=1000;return c},lerp=(a,b,k)=>a+(b-a)*k;
const P=(g,d)=>{const p=new Path2D(d);return p};
const FACE=new Path2D('M343 330C337 410 344 486 362 548C378 602 418 640 456 657C486 668 520 668 548 657C586 640 626 602 642 548C660 486 667 410 659 330C650 215 590 160 500 160C410 160 352 215 343 330Z');
const soft=(g,path,col,b,al=1)=>{g.save();g.globalAlpha=al;g.filter=`blur(${b}px)`;g.fillStyle=col;g.fill(path);g.restore()};
const line=(g,d,col,w,b=0,al=1)=>{g.save();g.globalAlpha=al;if(b)g.filter=`blur(${b}px)`;g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke(new Path2D(d));g.restore()};
let back,body,face,hair,hand,clump,flow;
const HC=['#2a1a12','#3a2418','#4a2f1f','#5d3d28','#755038','#8f664a'];
// une mèche : trait effilé
const strand=(g,x,y,a,len,curl,w,col)=>{let px=x,py=y;const n=9,L=[],Rr=[];for(let i=0;i<=n;i++){const u=i/n,ww=w*(1-u*.92)*(.55+.45*Math.min(1,u*5));L.push([px+Math.cos(a+1.57)*ww,py+Math.sin(a+1.57)*ww]);Rr.unshift([px-Math.cos(a+1.57)*ww,py-Math.sin(a+1.57)*ww]);px+=Math.cos(a)*len/n;py+=Math.sin(a)*len/n;a+=curl/n}g.fillStyle=col;g.beginPath();[...L,...Rr].forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.fill()};
const build=()=>{
 // corps : sweat à capuche
 body=mk();let g=body.getContext('2d');
 const T=new Path2D('M100 1000C108 868 170 812 300 778C380 756 420 742 432 700L572 700C584 742 622 756 702 778C832 812 890 868 900 1000Z');let q=g.createLinearGradient(100,700,900,1000);q.addColorStop(0,'#3e5486');q.addColorStop(.5,'#34487a');q.addColorStop(1,'#22315a');g.fillStyle=q;g.fill(T);
 g.save();g.clip(T);line(g,'M300 1000C290 930 268 890 240 850','#17224a',22,12,.7);line(g,'M716 1000C724 930 742 890 770 850','#17224a',22,12,.7);line(g,'M190 1000C200 930 220 880 262 830','#6f88c4',12,10,.5);g.restore();
 // tee-shirt et capuche
 const TS=new Path2D('M410 742C430 826 470 852 502 852C536 852 574 826 594 742L626 766C610 862 562 906 502 908C440 906 394 862 378 766Z');g.fillStyle='#1b2648';g.fill(new Path2D('M424 690L580 690L606 800L502 880L398 800Z'));g.fill(TS);g.fillStyle='#f3f4f8';g.fill(new Path2D('M404 716C424 806 462 834 502 834C542 834 580 806 600 716L626 766C610 862 562 906 502 908C440 906 394 862 378 766Z'));line(g,'M404 790C424 860 462 884 502 885C544 884 582 860 602 790','#c3c8d8',5,2,.9);
 // cou
 const N=new Path2D('M424 600L424 720C424 790 456 826 502 828C548 826 580 790 580 720L580 600Z');q=g.createLinearGradient(420,600,585,830);q.addColorStop(0,'#c98e68');q.addColorStop(.55,'#d79c74');q.addColorStop(1,'#a96f4e');g.fillStyle=q;g.fill(N);g.save();g.clip(N);soft(g,new Path2D('M400 600L600 600L600 690C560 742 446 742 400 690Z'),'#7d4a32',16,.75);g.restore();
 const C1=new Path2D('M432 694C372 712 318 748 306 790C330 880 420 960 492 1000L508 1000C446 940 392 850 402 770C408 740 420 720 432 694Z'),C2=new Path2D('M572 694C632 712 686 748 698 790C674 880 584 960 512 1000L496 1000C558 940 612 850 602 770C596 740 584 720 572 694Z');
 for(const [c,a,b] of [[C1,'#54699f','#33467a'],[C2,'#40548a','#25345f']]){q=g.createLinearGradient(300,690,560,1000);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.save();g.shadowColor='#0a1230a0';g.shadowBlur=22;g.fill(c);g.restore()}
 line(g,'M440 880C444 930 440 960 436 1000','#e9ecf6',9);line(g,'M562 880C558 926 564 950 566 1000','#dfe3f0',9);
 // visage
 face=mk();g=face.getContext('2d');
 const ear=(x,s)=>{g.save();g.translate(x,425);g.scale(s,1);const e=new Path2D('M0 -46C-26 -64 -48 -34 -40 6C-35 40 -20 62 0 52Z');let k=g.createLinearGradient(-46,0,6,0);k.addColorStop(0,'#d99a72');k.addColorStop(1,'#b87652');g.fillStyle=k;g.fill(e);line(g,'M-6 -34C-26 -42 -34 -16 -28 10C-24 26 -16 34 -8 34','#9a5a3c',5,2,.8);g.restore()};ear(352,1);ear(650,-1);
 q=g.createLinearGradient(345,200,660,640);q.addColorStop(0,'#f3c3a0');q.addColorStop(.45,'#e9b18a');q.addColorStop(1,'#c98a64');g.fillStyle=q;g.fill(FACE);g.save();g.clip(FACE);
 soft(g,new Path2D('M600 200C640 330 640 480 560 640L700 680L720 200Z'),'#a9684a',34,.55);soft(g,new Path2D('M340 480C370 560 400 610 440 650L340 680Z'),'#b9795a',26,.45);
 soft(g,new Path2D('M400 250C440 225 520 225 560 250C560 300 420 300 400 250Z'),'#ffe0c4',26,.75);soft(g,new Path2D('M392 470m-38 0a38 28 0 1 0 76 0a38 28 0 1 0 -76 0'),'#ffd2b2',18,.6);
 soft(g,new Path2D('M400 505m-40 0a40 24 0 1 0 80 0a40 24 0 1 0 -80 0'),'#e2785c',20,.35);soft(g,new Path2D('M612 505m-40 0a40 24 0 1 0 80 0a40 24 0 1 0 -80 0'),'#d0694f',20,.32);
 soft(g,new Path2D('M385 385C405 355 455 355 474 392C455 402 405 404 385 385Z'),'#a5694b',11,.55);soft(g,new Path2D('M530 392C548 355 598 355 620 385C598 404 548 402 530 392Z'),'#93583d',11,.6);
 // barbe de trois jours
 soft(g,new Path2D('M352 480C366 520 380 540 420 556C450 566 470 566 502 566C534 566 556 566 584 556C624 540 638 520 652 480C660 600 600 690 502 690C404 690 344 600 352 480Z'),'#6b4532',22,.42);
 for(let i=0;i<5200;i++){const x=R(348,656),y=R(470,668),cx=Math.abs(x-502)/152,lim=560-Math.pow(Math.max(0,cx-.35),1.6)*150;if(y<lim)continue;if(y<622&&y>574&&cx<.42)continue;g.globalAlpha=R(.10,.34)*Math.min(1,(y-lim)/26);g.fillStyle='#3a2217';g.fillRect(x,y,R(.8,1.5),R(1.500,3.500))}g.globalAlpha=1;
 g.restore();
 // nez
 soft(g,new Path2D('M512 385C522 430 536 470 546 500C540 522 520 522 506 520C520 480 512 430 512 385Z'),'#a05e40',9,.55);line(g,'M494 392C490 430 486 460 484 480','#ffe6cf',11,6,.8);
 line(g,'M460 506C452 516 460 531 474 527C486 536 518 536 530 527C544 531 552 516 544 506','#8d4e34',5,1.5,.85);soft(g,new Path2D('M478 527a9 5 0 1 0 18 0a9 5 0 1 0 -18 0M510 527a9 5 0 1 0 18 0a9 5 0 1 0 -18 0'),'#54281a',2,.85);soft(g,new Path2D('M488 500a16 12 0 1 0 32 0a16 12 0 1 0 -32 0'),'#fff0dd',7,.7);
 // bouche : moue de doute, de travers
 const LB=new Path2D('M452 594C472 586 486 583 503 588C522 582 538 577 556 578C546 584 530 588 506 594C486 600 468 600 452 594Z'),LL=new Path2D('M456 596C476 600 494 599 508 595C530 589 546 585 554 580C548 604 526 616 502 617C482 617 464 610 456 596Z');g.fillStyle='#b5644f';g.fill(LB);g.fillStyle='#cd7d66';g.fill(LL);line(g,'M448 595C470 600 490 600 507 594C530 587 546 582 560 577','#6d2f22',4.500,1,.95);soft(g,new Path2D('M486 607a18 5 0 1 0 36 -3a18 5 0 1 0 -36 3'),'#ffc9b5',4,.7);soft(g,new Path2D('M466 628C486 640 524 640 542 624C530 646 482 648 466 628Z'),'#8d5138',7,.6);line(g,'M568 566C574 574 574 582 570 590','#9a5a42',4,2,.7);
 // rides du front
 line(g,'M432 268C470 256 536 254 574 264','#b87350',4,2.5,.65);line(g,'M424 296C466 284 540 282 582 293','#b87350',4,2.5,.6);line(g,'M490 350C492 338 490 330 487 322','#a5623f',4,2,.6);line(g,'M514 350C513 338 515 330 518 322','#a5623f',4,2,.6);
 // cheveux
 hair=mk();g=hair.getContext('2d');
 const cap=new Path2D('M340 366C318 270 338 160 420 122C490 92 590 98 640 150C680 196 678 290 662 366C658 330 652 300 640 274C600 246 560 250 520 244C470 240 420 250 372 276C352 300 346 334 340 366Z');g.fillStyle='#1d110b';g.fill(cap);
 for(let i=0;i<1500;i++){const l=rnd()<.5,y=R(245,392),k=(392-y)/147,x=l?339+R(-7,26)*(.35+k*.8)+(1-k)*5:663-R(-7,26)*(.35+k*.8)-(1-k)*5;strand(g,x,y-18,l?R(1.35,1.75):R(1.4,1.8),R(14,30),0,R(.7,1.400),HC[(rnd()*3)|0])}
 clump=(g,x,y,a,len,curl,n,w0,tone)=>{for(let i=0;i<n;i++){const o=(i/(n-1)-.5)*2,c=tone+(Math.abs(o)<.45?1:0)+(rnd()<.25?1:0)-(rnd()<.25?1:0);strand(g,x+o*w0+R(-1.500,1.500),y+R(-6,6),a+o*.10+R(-.04,.04),len*R(.86,1.08)*(1-.10*Math.abs(o)),curl-o*.16+R(-.08,.08),R(1.100,2.500),HC[Math.max(0,Math.min(5,c))])}};
 flow=(x,y)=>{const u=(x-345)/315;return -2.250+u*1.350+R(-.10,.10)};
 for(let row=0;row<7;row++){const n=17-row;for(let i=0;i<n;i++){const u=(i+R(.1,.9))/n,x=lerp(350+row*7,650-row*8,u),y=lerp(284,120,row/6)+Math.pow(Math.abs(u-.5)*2,2)*lerp(26,60,row/6)-(row<1?Math.sin(u*3.140)*22:0)+R(-6,6);clump(g,x,y,flow(x,y),lerp(112,64,row/6)*R(.85,1.12),R(.75,1.350),20,13,row<2?1:row<4?2:1)}}
 for(let i=0;i<26;i++){const u=R(.06,.9),x=lerp(372,620,u),y=R(150,262);clump(g,x,y,flow(x,y),R(66,112),R(.8,1.300),9,7,4)}
 for(let i=0;i<30;i++){const u=rnd();strand(g,lerp(362,640,u),R(128,170),flow(lerp(362,640,u))+R(-.3,.3),R(40,74),R(.3,1.200),R(.8,1.500),HC[2+(rnd()*3|0)])}
 for(let i=0;i<13;i++){const u=(i+rnd())/13,x=lerp(362,634,u);clump(g,x,R(246,262)+Math.abs(u-.5)*22,lerp(1.900,.5,u)+R(-.15,.15),R(24,46),lerp(-.6,-.3,u),9,8,1)}
};
const eye=(g,x,look,bl)=>{const E=new Path2D(`M${x-37} 408C${x-22} ${388+14*bl} ${x+22} ${386+16*bl} ${x+37} 406C${x+20} 424 ${x-20} 424 ${x-37} 408Z`);g.save();g.fillStyle='#f7f3ee';g.fill(E);g.clip(E);let q=g.createRadialGradient(x+look[0],404+look[1],3,x+look[0],404+look[1],17);q.addColorStop(0,'#1a0f0a');q.addColorStop(.42,'#22140c');q.addColorStop(.5,'#6d4a2c');q.addColorStop(.85,'#8a6038');q.addColorStop(1,'#3a2416');g.fillStyle=q;g.beginPath();g.arc(x+look[0],404+look[1],17,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+look[0]-6,398+look[1],4.500,0,7);g.fill();soft(g,new Path2D(`M${x-40} 380h80v18h-80Z`),'#50301f',6,.5);g.restore();line(g,`M${x-39} 409C${x-22} ${387+14*bl} ${x+22} ${385+16*bl} ${x+39} 406`,'#3a2117',5.500);line(g,`M${x-32} 414C${x-16} 426 ${x+18} 426 ${x+33} 412`,'#8f553a',2.500,.6,.8);line(g,`M${x-34} 390C${x-18} 374 ${x+20} 373 ${x+34} 388`,'#9a5e40',3,1.500,.7)};
const BR=[];const brow=(g,x,s,up)=>{if(!BR.length)for(let i=0;i<190;i++)BR.push([rnd(),R(-7,7),R(.7,1.5),R(14,24),(rnd()*3)|0]);for(const [u,o,w,l,c] of BR){const px=x+s*lerp(-46,44,u),py=352-up+(-15*Math.sin(u*2.500)+8*u)+o*(1-u*.6);strand(g,px,py,s>0?-.35+u*.75:3.49-u*.75,l,.2*s,w,HC[c])}};
// main et avant-bras, dessinés dans un repère où les doigts pointent vers le bas à gauche
const finger=(g,x0,y0,a1,l1,a2,l2,w)=>{const x1=x0+Math.cos(a1)*l1,y1=y0+Math.sin(a1)*l1,x2=x1+Math.cos(a2)*l2,y2=y1+Math.sin(a2)*l2,d=`M${x0} ${y0}L${x1} ${y1}L${x2} ${y2}`;line(g,d,'#7c452e',w+7,0,1);line(g,d,'#dfa07a',w+1);line(g,`M${x0-3} ${y0-w*.2}L${x1-3} ${y1-w*.2}L${x2-2} ${y2-w*.15}`,'#f4c4a2',w*.42,4,.9);line(g,`M${x1-w*.3} ${y1+w*.05}C${x1} ${y1+5} ${x1+4} ${y1+4} ${x1+w*.32} ${y1-2}`,'#a8664a',2.500,.6,.75)};
return (ctx,t,o={})=>{if(!back){build();back=1}ctx.save();ctx.scale(o.k||1,o.k||1);const br=Math.sin(t*2.100)*3,sc=Math.sin(t*15),tilt=Math.sin(t*1.300)*.018-.045,bl=(t%3.100>2.950)?1:0,look=[9+Math.sin(t*.9)*4,-8];
 ctx.save();ctx.translate(0,br);ctx.drawImage(body,0,0);ctx.save();ctx.translate(502,700);ctx.rotate(tilt);ctx.translate(-502,-700);ctx.drawImage(face,0,0);eye(ctx,430,look,bl);eye(ctx,576,look,bl);brow(ctx,430,-1,4);brow(ctx,576,1,17+Math.sin(t*1.700)*3);ctx.drawImage(hair,0,0);ctx.restore();
 // bras levé
 const hx=664+sc*5,hy=196+Math.abs(sc)*4;const arm=`M842 905C925 800 935 690 905 600C870 500 810 400 ${hx+92} ${hy+110}`;
 line(ctx,arm,'#141e42',142,14,.35);
 const SL=new Path2D(`M700 800C760 860 800 900 830 1000L968 1000C1010 860 1008 700 962 590C940 535 905 480 868 430L762 498C806 560 832 620 822 690C812 740 760 772 700 800Z`);let q=ctx.createLinearGradient(720,560,1000,760);q.addColorStop(0,'#5a70aa');q.addColorStop(.5,'#3d5188');q.addColorStop(1,'#22315a');
 const FA=new Path2D(`M770 500C752 440 736 392 ${hx+34} ${hy+118}L${hx+112} ${hy+52}C830 330 858 392 868 436Z`);let k=ctx.createLinearGradient(720,420,860,360);k.addColorStop(0,'#e6a882');k.addColorStop(.5,'#d9976f');k.addColorStop(1,'#a86a4a');ctx.fillStyle=k;ctx.fill(FA);
 ctx.fillStyle=q;ctx.fill(SL);ctx.save();ctx.clip(SL);line(ctx,'M850 540C900 640 900 760 850 880','#17224a',26,14,.55);line(ctx,'M940 580C985 700 980 820 940 960','#7d93cf',12,10,.45);line(ctx,'M812 560C850 580 890 575 930 545','#1b2850',10,7,.6);line(ctx,'M826 690C870 690 930 670 985 690','#1b2850',10,8,.5);ctx.restore();line(ctx,'M764 500L870 432','#25345f',26);line(ctx,'M764 494L866 428','#6b82bd',7,2,.7);
 // paume puis doigts dans les cheveux
 ctx.save();ctx.translate(hx,hy);
 const pd='M-8 -30C16 -52 62 -50 92 -26C118 0 126 44 112 92L52 126C22 116 -4 96 -12 66C-20 34 -22 -8 -8 -30Z';
 const f=(i,x,y,a,l1,l2,w)=>{const z=Math.sin(t*15+i*.7)*.14;finger(ctx,x,y,a+z*.4,l1,a-.45+z,l2,w)};
 f(3,30,-22,-2.650,62,44,25);f(2,12,-8,-2.860,78,50,28);f(1,2,18,-3.050,84,50,29);f(0,4,46,3.060,66,42,27);
 line(ctx,'M52 126C22 116 -4 96 -12 66C-20 34 -22 -8 -8 -30C16 -52 62 -50 92 -26C112 -6 122 24 118 60','#8f573c',4,.8,.8);const PM=new Path2D(pd);let p=ctx.createLinearGradient(-20,-40,110,110);p.addColorStop(0,'#f2be98');p.addColorStop(.55,'#dd9f78');p.addColorStop(1,'#b8785a');ctx.fillStyle=p;ctx.fill(PM);ctx.save();ctx.clip(PM);
 for(const [a,b] of [[6,-28],[-6,-8],[-12,16],[-8,44]]){soft(ctx,new Path2D(`M${a+6} ${b}a13 10 0 1 0 26 0a13 10 0 1 0 -26 0`),'#ffd9bb',6,.75);line(ctx,`M${a+34} ${b+3}L${a+78} ${b+30}`,'#b9775a',4,4,.4)}soft(ctx,new Path2D('M60 60L130 40L120 140L40 140Z'),'#a5664a',18,.5);ctx.restore();
 line(ctx,'M62 118L104 96','#cf8f6a',24,7,.9);ctx.restore();
 // cheveux qui passent par-dessus les doigts
 S=99;for(let i=0;i<15;i++){const u=(i+rnd())/15,x=lerp(520,612,u),y=lerp(150,262,(i*7%15)/15);clump(ctx,x,y+10,flow(x,y)+sc*.05,R(58,92),R(.7,1.150)+sc*.16,11,8,i%3?1:3)}
 ctx.restore();
 // points d'interrogation
 for(const [i,[x,y,s]] of [[190,330,120],[110,560,84],[250,150,92]].entries()){const u=(t*.55+i*.33)%1,o2=Math.sin(u*3.14);ctx.save();ctx.globalAlpha=o2;ctx.translate(x,y-u*60);ctx.rotate(Math.sin(t*2+i)*.16);ctx.font=`${s}px J`;ctx.fillStyle=o.ac||'#ffd23f';ctx.fillText('?',0,0);ctx.restore()}ctx.restore()
}})();
