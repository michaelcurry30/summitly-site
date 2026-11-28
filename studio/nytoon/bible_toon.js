// ---------- TOON STYLES (2026-11-28) ----------
// Michael wanted cartoons like his reference clips (expressive faces, thick outlines, cel shading, rich scenery),
// and every channel looking different. A script picks its look with "style" in <id>.json (or ?style= in the URL):
//   bold  = Rep Atlas      (thick black lines, bright flat colours, white spaced caps + glowing coloured keywords)
//   gold  = Focus Forge    (clean lines, warm grade, big gold word-pop captions)
//   story = animatedstickhabit / Parables (brown ink, paper texture, serif captions with the spoken word highlighted)
//   cine  = What If / Beginnings (dramatic teal-orange grade, white caps + gold script keyword)
//   soft  = Satisfy / Women of faith (pastel grade, coloured pill captions)
// Without a style the old storybook-sketch look is used (bb01/bs01 stay as they were posted).
const STYLES={
  bold:{line:'#15110e',lw:1.15,cel:.2,cap:'glow',grade:'bold'},
  gold:{line:'#2a2018',lw:.95,cel:.16,cap:'gold',grade:'warm'},
  story:{line:'#4a3220',lw:.85,cel:.14,cap:'serif',grade:'paper'},
  cine:{line:'#0e0d12',lw:1,cel:.32,cap:'cine',grade:'teal'},
  soft:{line:'#4d3346',lw:.8,cel:.12,cap:'soft',grade:'pastel',blush:1}};
function S(){if(window.__ST!==undefined)return window.__ST;const k=new URLSearchParams(location.search).get('style')||(SJ&&SJ.style);if(!k&&!SJ)return null;return window.__ST=STYLES[k]||null;}
function shade(hex,k){let c=String(hex).replace('#','');if(c.length===3)c=c.split('').map(x=>x+x).join('');const n=parseInt(c,16);if(isNaN(n))return hex;
  const r=Math.round((n>>16)*(1-k*1.1)),gg=Math.round(((n>>8)&255)*(1-k)),b=Math.round((n&255)*(1-k*.75));return `rgb(${Math.max(0,r)},${Math.max(0,gg)},${Math.max(0,b)})`;}
function cel(x0,x1,base){const gr=g.createLinearGradient(x0,0,x1,0);const sh=shade(base,S().cel);gr.addColorStop(0,base);gr.addColorStop(.62,base);gr.addColorStop(.62,sh);gr.addColorStop(1,sh);return gr;}
function P(path,fill,w=10){const ST=S();g.fillStyle=fill;path();g.fill();g.strokeStyle=ST.line;g.lineWidth=w*ST.lw;g.lineJoin='round';g.lineCap='round';path();g.stroke();}

// toon colours for the cast (applied once a style is active)
const TOONCAST={
  JESUS:{skin:'#d9a27a',head:'long',hairCol:'#6b3f22',beard:true,beardCol:'#5e361c',robe:'#f4f0e7',mantle:null,sash:'#2f8a8a'},
  PETER:{skin:'#c98d62',head:'short',hairCol:'#3b2a1e',beard:true,beardCol:'#3b2a1e',robe:'#8a5a36',sash:'#d8b25a',mantle:null},
  JOHN:{skin:'#e0ae86',head:'short',hairCol:'#6a4426',beard:false,robe:'#d9c39a',sash:'#7a4a2a'},
  ANDREW:{skin:'#c4855a',head:'cloth',clothCol:'#d8c7a4',band:'#7a3f2a',beard:true,beardCol:'#2e2118',robe:'#6f7f5a',sash:'#3a3a2a'},
  MAN:{skin:'#c98d62',head:'cloth',clothCol:'#e6d7b8',band:'#9a4a2a',beard:true,beardCol:'#2e2118',robe:'#9a6a3e',sash:'#3d5a6a'},
  YOUNG:{skin:'#d9a27a',head:'short',hairCol:'#2a1e16',robe:'#b8855a',sash:'#e2c06a'},
  OLD:{skin:'#d4a07c',head:'cloth',clothCol:'#f1ece2',band:'#5a4a8a',beard:true,beardCol:'#f2f0ea',robe:'#3f4f7a',mantle:'#6f5a3e'},
  MOSES:{skin:'#c98d62',head:'cloth',clothCol:'#ede4d0',band:'#8a2f2a',beard:true,beardCol:'#f4f2ec',robe:'#8a3a2a',mantle:'#d8c7a4'},
  WOMAN:{skin:'#e0ae86',head:'hood',hoodCol:'#2f6e8e',robe:'#e8dcc6',sash:'#c94a4a',mantle:'#2f6e8e'},
  GIRL:{skin:'#d9a27a',head:'long',hairCol:'#3a241a',robe:'#d97a7a',sash:'#f0d27a'},
  KING:{skin:'#d9a27a',hairCol:'#2e2118',beard:true,beardCol:'#2e2118',robe:'#5a2e7a',mantle:'#b8323e',sash:'#e2b23a'},
  DAVID:{skin:'#e3b08a',head:'short',hairCol:'#a0602e',robe:'#c9a46a',sash:'#6a3e1e'},
  SOLDIER:{skin:'#c98d62',robe:'#a8322a',mantle:'#6a1e1a',sash:'#4a3a2a',armor:1},
  GOLIATH:{skin:'#b97e56',beard:true,beardCol:'#1e1612',robe:'#7a5a34',mantle:'#4a3a2a',sash:'#2a2018',armor:1},
  CHILD:{skin:'#e3b08a',hairCol:'#4a2e1e',robe:'#e2c06a',sash:'#3d7a5a'},
  ANGEL:{skin:'#f0c8a0',hairCol:'#f3d27a',robe:'#ffffff',sash:'#e8c766'},
  MODERN:{skin:'#c98d62',hairCol:'#1e1612'}};
let __castDone=false;function toonCast(){if(__castDone||!S())return;__castDone=true;for(const k in TOONCAST)if(CAST[k])Object.assign(CAST[k],TOONCAST[k]);}

// ---------- the toon figure: feet at (x,y), ~1000 units tall ----------
function fig2(x,y,s,o,t=0){const ST=S();toonCast();o={head:'cloth',beard:true,eyes:'open',mouth:'line',arms:[[.15,.1],[.15,.1]],robe:'#efeae1',look:0,skin:'#d9a27a',...o};
  const SK=o.skin,K=ST.line,HAIR=o.hairCol||'#3a2a1e';
  g.save();g.translate(x,y);g.scale(s,s);if(o.lie)g.rotate(-Math.PI/2+.05);
  if(!o.lie){g.fillStyle='rgba(0,0,0,.22)';g.beginPath();g.ellipse(0,0,165,24,0,0,7);g.fill();}
  const B=o.breath?Math.sin(t*2.2)*4:0;
  // legs / feet
  if(o.modern){P(()=>{g.beginPath();g.moveTo(-72,-420);g.lineTo(-82,-24);g.lineTo(-18,-24);g.lineTo(0,-320);g.lineTo(18,-24);g.lineTo(82,-24);g.lineTo(72,-420);g.closePath();},cel(-82,82,'#33445e'),10);
    for(const sx of[-1,1])P(()=>{g.beginPath();g.roundRect(sx<0?-108:8,-40,100,42,18);},'#f4f4f4',9);}
  else{for(const sx of[-1,1]){P(()=>{g.beginPath();g.ellipse(sx*52,-14,46,19,0,0,7);},SK,8);g.strokeStyle='#5a3a22';g.lineWidth=7;g.beginPath();g.moveTo(sx*52-26,-24);g.lineTo(sx*52+20,-6);g.stroke();}}
  // wings (angel) behind everything
  if(o.angel)for(const sx of[-1,1])P(()=>{g.beginPath();g.moveTo(sx*60,-600);g.quadraticCurveTo(sx*380,-940+Math.sin(t*3)*20,sx*320,-380);g.quadraticCurveTo(sx*250,-420,sx*200,-380);g.quadraticCurveTo(sx*150,-430,sx*60,-470);g.closePath();},'#fdfbf4',9);
  // body
  if(o.modern){P(()=>{g.beginPath();g.moveTo(-104,-645+B);g.bezierCurveTo(-122,-560,-116,-470,-108,-390);g.quadraticCurveTo(0,-368,108,-390);g.bezierCurveTo(116,-470,122,-560,104,-645+B);g.quadraticCurveTo(0,-678+B,-104,-645+B);},cel(-120,120,o.hoodie||'#1c1c1e'),11);
    P(()=>{g.beginPath();g.roundRect(-62,-478,124,62,14);},'#151517',6);
    g.save();g.strokeStyle='#e9e6df';g.lineWidth=4;for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*22,-640);g.lineTo(sx*26,-578);g.stroke();}
    g.fillStyle='#f5f3ee';g.strokeStyle='#f5f3ee';g.lineWidth=5;g.beginPath();g.moveTo(0,-596);g.lineTo(0,-556);g.moveTo(-13,-584);g.lineTo(13,-584);g.stroke();g.font='700 32px CZ';g.textAlign='center';g.fillText('CHOSEN',0,-512);g.fillRect(-60,-504,120,3);g.restore();
    P(()=>{g.beginPath();g.ellipse(0,-652,92,28,0,0,7);},'#202022',8);}
  else{P(()=>{g.beginPath();g.moveTo(-104,-645+B);g.bezierCurveTo(-128,-500,-160,-200,-150,-26);g.quadraticCurveTo(0,-2,150,-26);g.bezierCurveTo(160,-200,128,-500,104,-645+B);g.quadraticCurveTo(0,-676+B,-104,-645+B);},cel(-150,150,o.robe),12);
    g.save();g.strokeStyle=shade(o.robe,.3);g.lineWidth=6;for(const [a,b] of[[-52,-80],[8,14],[60,86]]){g.beginPath();g.moveTo(a,-360);g.quadraticCurveTo(a+12,-190,b,-46);g.stroke();}g.restore();
    P(()=>{g.beginPath();g.moveTo(-151,-72);g.quadraticCurveTo(0,-46,151,-72);g.lineTo(150,-26);g.quadraticCurveTo(0,-2,-150,-26);g.closePath();},shade(o.robe,.15),8);
    if(o.armor)P(()=>{g.beginPath();g.moveTo(-96,-620);g.quadraticCurveTo(0,-650,96,-620);g.lineTo(104,-420);g.quadraticCurveTo(0,-396,-104,-420);g.closePath();},cel(-104,104,'#b99a52'),9);
    if(o.armor){g.save();g.strokeStyle=shade('#b99a52',.35);g.lineWidth=5;for(let yy=-590;yy<-430;yy+=36){g.beginPath();g.moveTo(-80,yy);g.quadraticCurveTo(0,yy+14,80,yy);g.stroke();}g.restore();}
    if(o.mantle)P(()=>{g.beginPath();g.moveTo(-104,-645+B);g.quadraticCurveTo(-20,-560,60,-420);g.quadraticCurveTo(110,-300,130,-200);g.quadraticCurveTo(152,-420,104,-645+B);g.quadraticCurveTo(0,-676+B,-104,-645+B);},cel(-104,140,o.mantle),10);
    if(o.sash){P(()=>{g.beginPath();g.moveTo(-112,-432);g.quadraticCurveTo(0,-406,112,-432);g.lineTo(116,-390);g.quadraticCurveTo(0,-364,-116,-390);g.closePath();},o.sash,9);
      P(()=>{g.beginPath();g.moveTo(40,-392);g.lineTo(70,-250);g.lineTo(96,-262);g.lineTo(76,-394);g.closePath();},shade(o.sash,.12),7);}}
  // staff (left hand)
  if(o.staff){g.save();g.lineCap='round';g.strokeStyle=K;g.lineWidth=30;g.beginPath();g.moveTo(-240,-20);g.lineTo(-222,-1000);g.quadraticCurveTo(-206,-1070,-160,-1040);g.stroke();g.strokeStyle='#7a5230';g.lineWidth=17;g.stroke();g.restore();}
  // arms
  const sleeve=o.modern?(o.hoodie||'#1c1c1e'):(o.mantle||o.robe);
  for(const [i,sx] of[[0,-1],[1,1]]){const [a1,a2]=o.arms[i];const L=205,sxp=sx*100,syp=-612+B;
    const ex=sxp+Math.sin(a1)*L*sx,ey=syp+Math.cos(a1)*L,hx=ex+Math.sin(a1+a2)*L*.95*sx,hy=ey+Math.cos(a1+a2)*L*.95;
    g.save();g.lineCap='round';g.lineJoin='round';g.strokeStyle=K;g.lineWidth=48+20*ST.lw;g.beginPath();g.moveTo(sxp,syp);g.lineTo(ex,ey);g.lineTo(hx,hy);g.stroke();g.strokeStyle=sleeve;g.lineWidth=48;g.stroke();
    g.strokeStyle=shade(sleeve,ST.cel);g.lineWidth=14;g.beginPath();g.moveTo(sxp+sx*12,syp+6);g.lineTo(ex+sx*12,ey);g.lineTo(hx+sx*8,hy);g.stroke();g.restore();
    const px=hx+Math.sin(a1+a2)*22*sx,py=hy+Math.cos(a1+a2)*22;P(()=>{g.beginPath();g.arc(px,py,30,0,7);},SK,8);P(()=>{g.beginPath();g.ellipse(px-sx*20,py-12,10,14,-.4*sx,0,7);},SK,6);}
  // head
  g.save();g.translate(0,B);if(o.tilt){g.translate(0,-700);g.rotate(o.tilt);g.translate(0,700);}
  const hx=o.look*12,HY=-795,EY=-810,MY=-724,head=o.head;
  P(()=>{g.beginPath();g.rect(-30,-712,60,80);},cel(-30,30,SK),9);
  if(head==='long')P(()=>{g.beginPath();g.moveTo(hx-96,-830);g.quadraticCurveTo(hx-132,-700,hx-116,-606);g.quadraticCurveTo(hx-60,-628,hx,-636);g.quadraticCurveTo(hx+60,-628,hx+116,-606);g.quadraticCurveTo(hx+132,-700,hx+96,-830);g.closePath();},shade(HAIR,.12),10);
  if(head==='cloth')P(()=>{g.beginPath();g.moveTo(hx-100,-845);g.quadraticCurveTo(hx-138,-700,hx-130,-600);g.lineTo(hx+130,-600);g.quadraticCurveTo(hx+138,-700,hx+100,-845);g.closePath();},cel(hx-130,hx+130,o.clothCol||'#e6d7b8'),10);
  if(head==='hood')P(()=>{g.beginPath();g.moveTo(hx-112,-862);g.quadraticCurveTo(hx-154,-700,hx-144,-590);g.lineTo(hx+144,-590);g.quadraticCurveTo(hx+154,-700,hx+112,-862);g.closePath();},cel(hx-144,hx+144,o.hoodCol||'#2a2a30'),10);
  if(head!=='hood'&&head!=='cloth'&&head!=='helmet')for(const sx of[-1,1])P(()=>{g.beginPath();g.ellipse(hx+sx*88,-792,17,25,0,0,7);},SK,8);
  const faceP=()=>{g.beginPath();g.ellipse(hx,HY,88,100,0,0,7);};P(faceP,SK,11);g.save();faceP();g.clip();g.fillStyle=shade(SK,ST.cel*.7);g.beginPath();g.ellipse(hx+92,HY+14,56,120,0,0,7);g.fill();g.restore();g.strokeStyle=K;g.lineWidth=11*ST.lw;faceP();g.stroke();
  if(ST.blush){g.fillStyle='rgba(240,110,120,.28)';for(const sx of[-1,1]){g.beginPath();g.ellipse(hx+sx*50,-760,20,12,0,0,7);g.fill();}}
  const BC=o.beardCol||HAIR;
  if(o.beard)P(()=>{g.beginPath();g.moveTo(hx-86,-805);g.quadraticCurveTo(hx-94,-700,hx-42,-664);g.quadraticCurveTo(hx,-644,hx+42,-664);g.quadraticCurveTo(hx+94,-700,hx+86,-805);g.quadraticCurveTo(hx+68,-760,hx+40,-744);g.quadraticCurveTo(hx,-738,hx-40,-744);g.quadraticCurveTo(hx-68,-760,hx-86,-805);g.closePath();},BC,9);
  // eyes
  const wide=o.eyes==='wide';
  for(const sx of[-1,1]){const ex=hx+sx*34;
    if(o.eyes==='closed'){g.strokeStyle=K;g.lineWidth=8;g.beginPath();g.arc(ex,EY-6,16,.15*Math.PI,.85*Math.PI);g.stroke();}
    else{const rx=wide?27:22,ry=wide?34:28,pr=wide?.7:1;P(()=>{g.beginPath();g.ellipse(ex,EY-(wide?4:0),rx,ry,0,0,7);},'#fff',6);
      const px=ex+o.look*8+(wide?0:sx*-2),py=EY+(o.eyes==='down'?9:3);g.fillStyle='#1a1410';g.beginPath();g.ellipse(px,py,11*pr,14*pr,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(px-3,py-5,4*pr,0,7);g.fill();
      if(o.eyes==='down')P(()=>{g.beginPath();g.ellipse(ex,EY,24,30,0,Math.PI,0);g.closePath();},SK,6);}}
  // brows
  g.save();g.strokeStyle=shade(HAIR==='#f3d27a'?'#a07a3a':HAIR,.35);g.lineWidth=13;g.lineCap='round';
  const worry=wide||o.eyes==='down'||o.brow==='worry',angry=o.brow==='angry';
  for(const sx of[-1,1]){const iy=angry?EY-28:worry?EY-(wide?60:52):EY-42,oy=angry?EY-54:worry?EY-(wide?46:38):EY-46;g.beginPath();g.moveTo(hx+sx*14,iy);g.quadraticCurveTo(hx+sx*36,Math.min(iy,oy)-8,hx+sx*58,oy);g.stroke();}g.restore();
  // nose
  const nx=hx+o.look*10;g.fillStyle=shade(SK,.16);g.beginPath();g.ellipse(nx+4,-757,16,9,0,0,7);g.fill();g.strokeStyle=K;g.lineWidth=7*ST.lw;g.lineCap='round';g.beginPath();g.moveTo(nx+8,-786);g.quadraticCurveTo(nx+26,-766,nx+18,-754);g.quadraticCurveTo(nx+6,-746,nx-8,-752);g.stroke();
  // mouth
  if(o.mouth==='smile'){P(()=>{g.beginPath();g.moveTo(hx-28,MY-6);g.quadraticCurveTo(hx,MY+30,hx+28,MY-6);g.quadraticCurveTo(hx,MY+2,hx-28,MY-6);g.closePath();},'#6a2622',7);
    g.fillStyle='#fff';g.beginPath();g.moveTo(hx-20,MY-3);g.quadraticCurveTo(hx,MY+4,hx+20,MY-3);g.quadraticCurveTo(hx,MY+10,hx-20,MY-3);g.fill();}
  else if(o.mouth==='open'||o.mouth==='shout'){const r=o.mouth==='shout'?1.6:(o.mouthK!=null?.55+o.mouthK*.9:1);P(()=>{g.beginPath();g.ellipse(hx,MY+4*r,15*r,13*r,0,0,7);},'#5a1e1c',7);g.fillStyle='#d86a6a';g.beginPath();g.ellipse(hx,MY+10*r,9*r,5*r,0,0,7);g.fill();}
  else{g.strokeStyle=K;g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(hx-18,MY);g.quadraticCurveTo(hx,MY+5,hx+18,MY);g.stroke();}
  if(o.beard)P(()=>{g.beginPath();g.moveTo(hx-42,-740);g.quadraticCurveTo(hx-20,-764,hx,-752);g.quadraticCurveTo(hx+20,-764,hx+42,-740);g.quadraticCurveTo(hx+20,-734,hx,-742);g.quadraticCurveTo(hx-20,-734,hx-42,-740);g.closePath();},BC,6);
  // top of head
  const shortHair=()=>P(()=>{g.beginPath();g.moveTo(hx-90,-800);g.quadraticCurveTo(hx-100,-890,hx-40,-902);g.quadraticCurveTo(hx-20,-920,hx+10,-904);g.quadraticCurveTo(hx+40,-922,hx+62,-896);g.quadraticCurveTo(hx+102,-880,hx+90,-800);g.quadraticCurveTo(hx+70,-850,hx+30,-858);g.quadraticCurveTo(hx-30,-842,hx-90,-800);g.closePath();},cel(hx-100,hx+100,HAIR),10);
  if(head==='long'){P(()=>{g.beginPath();g.moveTo(hx-94,-778);g.quadraticCurveTo(hx-106,-904,hx,-906);g.quadraticCurveTo(hx+106,-904,hx+94,-778);g.quadraticCurveTo(hx+72,-850,hx+20,-860);g.quadraticCurveTo(hx-8,-846,hx-28,-862);g.quadraticCurveTo(hx-76,-846,hx-94,-778);g.closePath();},cel(hx-100,hx+100,HAIR),10);
    g.save();g.strokeStyle=shade(HAIR,.35);g.lineWidth=5;for(const dx of[-50,-10,34]){g.beginPath();g.moveTo(hx+dx,-890);g.quadraticCurveTo(hx+dx+20,-870,hx+dx+14,-850);g.stroke();}g.restore();}
  else if(head==='cloth'){P(()=>{g.beginPath();g.moveTo(hx-97,-800);g.quadraticCurveTo(hx-106,-908,hx,-910);g.quadraticCurveTo(hx+106,-908,hx+97,-800);g.quadraticCurveTo(hx,-862,hx-97,-800);g.closePath();},cel(hx-100,hx+100,o.clothCol||'#e6d7b8'),10);
    P(()=>{g.beginPath();g.moveTo(hx-96,-834);g.quadraticCurveTo(hx,-876,hx+96,-834);g.lineTo(hx+95,-814);g.quadraticCurveTo(hx,-856,hx-95,-814);g.closePath();},o.band||'#8a4a2a',8);}
  else if(head==='hood'){P(()=>{g.beginPath();g.moveTo(hx-110,-700);g.quadraticCurveTo(hx-122,-920,hx,-922);g.quadraticCurveTo(hx+122,-920,hx+110,-700);g.lineTo(hx+84,-724);g.quadraticCurveTo(hx+92,-872,hx,-874);g.quadraticCurveTo(hx-92,-872,hx-84,-724);g.closePath();},cel(hx-120,hx+120,o.hoodCol||'#2a2a30'),10);}
  else if(head==='crown'){shortHair();P(()=>{g.beginPath();g.moveTo(hx-72,-868);g.lineTo(hx-80,-962);g.lineTo(hx-40,-916);g.lineTo(hx,-978);g.lineTo(hx+40,-916);g.lineTo(hx+80,-962);g.lineTo(hx+72,-868);g.quadraticCurveTo(hx,-884,hx-72,-868);g.closePath();},cel(hx-80,hx+80,'#f0c040'),9);
    g.fillStyle='#c8283a';g.beginPath();g.arc(hx,-900,11,0,7);g.fill();}
  else if(head==='helmet'){P(()=>{g.beginPath();g.moveTo(hx-14,-912);g.quadraticCurveTo(hx-10,-1010,hx+80,-990);g.quadraticCurveTo(hx+30,-958,hx+16,-912);g.closePath();},'#b8322a',8);
    P(()=>{g.beginPath();g.moveTo(hx-98,-720);g.lineTo(hx-98,-800);g.quadraticCurveTo(hx-104,-922,hx,-924);g.quadraticCurveTo(hx+104,-922,hx+98,-800);g.lineTo(hx+98,-720);g.lineTo(hx+72,-730);g.lineTo(hx+76,-816);g.quadraticCurveTo(hx,-850,hx-76,-816);g.lineTo(hx-72,-730);g.closePath();},cel(hx-104,hx+104,'#b9a46a'),10);}
  else shortHair();
  g.restore();g.restore();}

// ---------- scenery extras ----------
function cloud(x,y,s){const ST=S();const cs=[[0,0,90],[-90,20,64],[95,18,70],[40,-40,70],[-40,-30,60]];g.save();g.translate(x,y);g.scale(s,s);
  g.strokeStyle=ST.line;g.lineWidth=12*ST.lw;for(const [a,b,r] of cs){g.beginPath();g.arc(a,b,r,0,7);g.stroke();}g.fillStyle='#ffffff';for(const [a,b,r] of cs){g.beginPath();g.arc(a,b,r,0,7);g.fill();}
  g.fillStyle='rgba(170,190,215,.35)';g.beginPath();g.ellipse(10,48,150,22,0,0,7);g.fill();g.restore();}
function rock(x,y,s,col='#c9c6c0'){g.save();g.translate(x,y);g.scale(s,s);P(()=>{g.beginPath();g.moveTo(-100,0);g.quadraticCurveTo(-96,-100,0,-104);g.quadraticCurveTo(98,-100,104,0);g.closePath();},cel(-100,104,col),11);
  g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(-60,-60);g.quadraticCurveTo(-40,-84,-10,-88);g.stroke();
  g.fillStyle=shade(col,.4);for(const [a,b] of[[-30,-40],[20,-30],[50,-60],[-50,-20]]){g.beginPath();g.arc(a,b,3,0,7);g.fill();}g.restore();}
function tuft(x,y,col){g.save();g.strokeStyle=col;g.lineWidth=6;g.lineCap='round';for(const a of[-.5,-.15,.25]){g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+a*30,y-30,x+a*60,y-50);g.stroke();}g.restore();}
function sceneExtras(name,t){const day=['desert','hills','village','tomb','mountain','crowd','temple'].includes(name);
  if(day&&name!=='temple'){cloud(150+((t*12)%300),300,1);cloud(830-((t*9)%200),480,.8);cloud(-260,560,.7);cloud(1330,230,.9);}
  if(['desert','hills','mountain','tomb'].includes(name)){const col=name==='desert'?'#d9b47c':'#c4c0b8';rock(-40,1470,1.1,col);rock(1130,1450,1.3,col);rock(90,1620,.7,col);rock(1000,1650,.8,col);}
  if(name==='hills'||name==='crowd'){const r=R(7);for(let i=0;i<26;i++)tuft(-300+r()*1700,1440+r()*500,'#5f8a45');}
  if(name==='desert'){const r=R(11);g.fillStyle='rgba(150,100,50,.35)';for(let i=0;i<70;i++){g.beginPath();g.arc(-300+r()*1700,1430+r()*600,3+r()*4,0,7);g.fill();}}}


// background mood per style (drawn over the scenery, under the characters)
function bgTint(kind,t){g.save();g.setTransform(1,0,0,1,0,0);
  if(kind==='warm'){g.globalCompositeOperation='multiply';const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(255,150,80,1)');gr.addColorStop(.45,'rgba(255,200,130,1)');gr.addColorStop(1,'rgba(230,170,120,1)');g.fillStyle=gr;g.fillRect(0,0,W,H);
    g.globalCompositeOperation='screen';const sg=g.createRadialGradient(820,330,20,820,330,750);sg.addColorStop(0,'rgba(255,210,130,.75)');sg.addColorStop(1,'rgba(255,210,130,0)');g.fillStyle=sg;g.fillRect(0,0,W,H);}
  else if(kind==='paper'){g.globalCompositeOperation='saturation';g.fillStyle='rgba(128,128,128,.6)';g.fillRect(0,0,W,H);g.globalCompositeOperation='multiply';g.fillStyle='rgba(236,212,170,.7)';g.fillRect(0,0,W,H);}
  else if(kind==='teal'){g.globalCompositeOperation='multiply';const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(20,70,90,.75)');gr.addColorStop(.6,'rgba(70,90,110,.45)');gr.addColorStop(1,'rgba(90,45,25,.6)');g.fillStyle=gr;g.fillRect(0,0,W,H);
    g.globalCompositeOperation='screen';const r=R(3);g.fillStyle='rgba(255,210,150,.6)';for(let i=0;i<40;i++){const x=(r()*W+t*20*(r()+.3))%W,y=(r()*H-t*14*(r()+.2)+H*5)%H;g.beginPath();g.arc(x,y,2+r()*3,0,7);g.fill();}}
  else if(kind==='pastel'){g.globalCompositeOperation='screen';g.fillStyle='rgba(255,255,255,.22)';g.fillRect(0,0,W,H);g.globalCompositeOperation='soft-light';g.fillStyle='rgba(255,140,200,.6)';g.fillRect(0,0,W,H);
    g.globalCompositeOperation='source-over';const r=R(8);for(let i=0;i<14;i++){const x=r()*W,y=r()*900+100,a=.5+.5*Math.sin(t*3+i);g.fillStyle=`rgba(255,255,255,${.7*a})`;g.save();g.translate(x,y);g.rotate(Math.PI/4);g.fillRect(-4,-14,8,28);g.fillRect(-14,-4,28,8);g.restore();}}
  g.restore();}

// ---------- colour grade per style ----------
let NOISE=null;function noise(){if(NOISE)return NOISE;const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');const d=x.createImageData(256,256);const r=R(77);
  for(let i=0;i<d.data.length;i+=4){const v=200+r()*55;d.data[i]=v;d.data[i+1]=v*.96;d.data[i+2]=v*.88;d.data[i+3]=255;}x.putImageData(d,0,0);return NOISE=g.createPattern(c,'repeat');}
function grade(kind){g.save();g.setTransform(1,0,0,1,0,0);
  if(kind==='teal'){g.globalCompositeOperation='soft-light';const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(20,150,160,.85)');gr.addColorStop(.55,'rgba(120,120,120,.3)');gr.addColorStop(1,'rgba(255,130,50,.8)');g.fillStyle=gr;g.fillRect(0,0,W,H);
    g.globalCompositeOperation='source-over';const lb=g.createLinearGradient(0,0,0,H);lb.addColorStop(0,'rgba(0,0,0,.35)');lb.addColorStop(.2,'rgba(0,0,0,0)');lb.addColorStop(.8,'rgba(0,0,0,0)');lb.addColorStop(1,'rgba(0,0,0,.4)');g.fillStyle=lb;g.fillRect(0,0,W,H);}
  else if(kind==='paper'){g.globalCompositeOperation='multiply';g.fillStyle='rgba(248,232,200,.4)';g.fillRect(0,0,W,H);g.globalAlpha=.3;g.fillStyle=noise();g.fillRect(0,0,W,H);}
  else if(kind==='pastel'){g.globalCompositeOperation='soft-light';g.fillStyle='rgba(180,150,255,.25)';g.fillRect(0,0,W,H);}
  else if(kind==='warm'){g.globalCompositeOperation='soft-light';g.fillStyle='rgba(255,170,70,.25)';g.fillRect(0,0,W,H);}
  else if(kind==='bold'){g.globalCompositeOperation='saturation';g.fillStyle='rgba(255,0,0,.12)';g.fillRect(0,0,W,H);}
  g.restore();}

// ---------- captions per style ----------
function groupsN(key,maxc,maxw){window.__GN=window.__GN||{};if(window.__GN[key])return window.__GN[key];const out=[];
  TL.lines.forEach((L,li)=>{const ws=L.words||[];let i=0;while(i<ws.length){const grp=[{...ws[i],k:i}];let len=ws[i].w.length;i++;
    while(i<ws.length&&grp.length<maxw&&len+1+ws[i].w.length<=maxc&&!/[.,!?:;]$/.test(grp[grp.length-1].w)){grp.push({...ws[i],k:i});len+=1+ws[i].w.length;i++;}out.push({ws:grp,s:grp[0].s,e:grp[grp.length-1].e,li,n:out.length});}});
  return window.__GN[key]=out;}
function curG(gs,t){let c=null;for(const G of gs)if(t>=G.s-.05&&t<G.e+.2)c=G;return c;}
const clean=w=>w.replace(/[“”"]/g,'');
function isKey(G,w){const hl=((SJ.lines||[])[G.li]||{}).hl;const bare=w.w.replace(/[^A-Za-z']/g,'');if(hl)return hl.some(h=>h.toLowerCase()===bare.toLowerCase());return w.k>0&&/^[A-Z][a-z]/.test(bare)&&bare!=='I';}
function capGlow(t){const G=curG(groupsN('glow',22,4),t);if(!G)return;const pop=ss(G.s-.05,G.s+.08,t);
  const parts=G.ws.map(w=>{const key=isKey(G,w);const txt=clean(w.w).toUpperCase();return {w,key,txt,font:key?'700 92px CZ':'800 62px MS'};});
  g.save();g.letterSpacing='5px';let tw=0;for(const p of parts){g.font=p.font;p.wd=g.measureText(p.txt).width;tw+=p.wd;}tw+=(parts.length-1)*26;
  g.save();g.filter='blur(26px)';g.fillStyle='rgba(0,0,0,.6)';g.fillRect(0,CAPY-95,W,190);g.restore();
  g.translate(W/2,CAPY);const sc=Math.min(1,980/tw)*(.9+.1*pop);g.scale(sc,sc);let x=-tw/2;const cols=['#a6ff6a','#ff5a44','#ffd84a','#6ad8ff'];
  for(const p of parts){g.font=p.font;g.textBaseline='middle';const on=t>=p.w.s-.06;g.globalAlpha=on?1:.35;
    if(p.key){const c=cols[G.n%cols.length];g.shadowColor=c;g.shadowBlur=34;g.fillStyle=c;g.fillText(p.txt,x,4);g.shadowBlur=0;}
    else{g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=10;g.fillStyle='#ffffff';g.fillText(p.txt,x,0);g.shadowBlur=0;}x+=p.wd+26;}
  g.restore();}
function capSerif(t){const G=curG(groupsN('serif',18,3),t);if(!G)return;const pop=ss(G.s-.05,G.s+.1,t);g.save();g.save();g.filter='blur(28px)';g.globalAlpha=.45;g.fillStyle='#1a0f05';g.fillRect(0,CAPY-80,W,160);g.restore();g.font='700 86px PF';g.textBaseline='middle';
  const parts=G.ws.map(w=>({w,txt:clean(w.w),wd:g.measureText(clean(w.w)).width}));const sp=g.measureText(' ').width;const tw=parts.reduce((a,p)=>a+p.wd,0)+sp*(parts.length-1);
  g.translate(W/2,CAPY+(1-pop)*16);const sc=Math.min(1,960/tw);g.scale(sc,sc);g.globalAlpha=pop;let x=-tw/2;
  for(const p of parts){const now=t>=p.w.s-.04&&t<p.w.e+.12;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='rgba(40,25,10,.85)';g.strokeText(p.txt,x,0);g.fillStyle=now?'#dfe85a':'#fffaf0';g.fillText(p.txt,x,0);x+=p.wd+sp;}g.restore();}
function capCine(t){const G=curG(groupsN('cine',24,4),t);if(!G)return;const pop=ss(G.s-.05,G.s+.12,t);
  let ki=-1;G.ws.forEach((w,j)=>{if(isKey(G,w))ki=j;});if(ki<0&&G.ws.length>1){const l=G.ws[G.ws.length-1];if(l.w.replace(/[^A-Za-z]/g,'').length>=5)ki=G.ws.length-1;}
  const top=(ki>=0?G.ws.slice(0,ki):G.ws).map(w=>clean(w.w).toUpperCase()).join(' ');const key=ki>=0?G.ws.slice(ki).map(w=>clean(w.w)).join(' ').replace(/[.,!?;:]$/,''):'';
  g.save();g.save();g.filter='blur(30px)';g.globalAlpha=.65*pop;g.fillStyle='#000';g.fillRect(0,CAPY-(key&&top?130:90),W,key&&top?260:180);g.restore();g.translate(W/2,CAPY);g.globalAlpha=pop;g.textAlign='center';g.textBaseline='middle';g.letterSpacing='4px';
  if(top){g.font='800 54px MS';let sc=Math.min(1,960/g.measureText(top).width);g.save();g.scale(sc,sc);g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=14;g.fillStyle='#fff';g.fillText(top,0,key?-50:0);g.restore();}
  if(key){g.letterSpacing='0px';g.font='italic 600 128px CG';const sc=Math.min(1,980/g.measureText(key).width)*(.92+.08*pop);g.scale(sc,sc);const gr=g.createLinearGradient(0,10,0,110);gr.addColorStop(0,'#fff1b8');gr.addColorStop(.5,'#e8b84a');gr.addColorStop(1,'#a8741e');
    g.shadowColor='rgba(255,190,80,.7)';g.shadowBlur=28;g.fillStyle=gr;g.fillText(key,0,top?44:0);g.shadowBlur=0;}
  g.restore();}
function capSoft(t){const G=curG(groupsN('soft',16,3),t);if(!G)return;const pop=ss(G.s-.05,G.s+.1,t);const txt=G.ws.map(w=>clean(w.w)).join(' ').toUpperCase();
  g.save();g.translate(W/2,CAPY);g.rotate((G.n%2?1:-1)*.03);const sc=.8+.2*(1-Math.pow(1-pop,3))+.04*Math.sin(pop*Math.PI);g.scale(sc,sc);g.font='900 76px MS';g.textAlign='center';g.textBaseline='middle';
  let w=g.measureText(txt).width;const k=Math.min(1,900/w);g.scale(k,k);const cols=['#e8618c','#2a9d8f','#7b5ea7','#e98a3a'];
  g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=20;g.shadowOffsetY=8;g.fillStyle=cols[G.n%cols.length];g.beginPath();g.roundRect(-w/2-40,-66,w+80,132,66);g.fill();g.shadowColor='transparent';
  g.fillStyle='#fff';g.fillText(txt,0,4);g.restore();}

// ---------- hook the toon versions in (old look when no style) ----------
{const _fig=fig,_figX=figX,_sketch=sketch,_ln=ln,_caption=caption,_vignette=vignette,_scene=scene;
  fig=function(x,y,s,o,t){return S()?fig2(x,y,s,o,t):_fig(x,y,s,o,t);};
  figX=function(x,y,s,o,t){if(!S())return _figX(x,y,s,o,t);if(o.angel){g.save();g.translate(x,y);g.scale(s,s);const gl=g.createRadialGradient(0,-600,40,0,-600,560);gl.addColorStop(0,'rgba(255,245,200,.6)');gl.addColorStop(1,'rgba(255,245,200,0)');g.fillStyle=gl;g.fillRect(-700,-1300,1400,1300);g.restore();}
    fig2(x,y,o.child?s*.62:s,o,t);};
  sketch=function(path,fill,lw=6){const ST=S();if(!ST)return _sketch(path,fill,lw);g.fillStyle=fill;path();g.fill();g.strokeStyle=ST.line;g.lineWidth=lw*1.35*ST.lw;g.lineJoin='round';g.lineCap='round';path();g.stroke();};
  ln=function(lw=6){const ST=S();if(!ST)return _ln(lw);g.strokeStyle=ST.line;g.lineWidth=lw*1.35*ST.lw;g.lineJoin='round';g.lineCap='round';};
  scene=function(name,t,L){_scene(name,t,L);const ST=S();if(ST){sceneExtras(name,t);bgTint(ST.grade,t);}};
  vignette=function(a){_vignette(a);const ST=S();if(ST)grade(ST.grade);};
  caption=function(t){const ST=S();if(!ST||ST.cap==='gold')return _caption(t);if(!TL||window.__capSkip)return;({glow:capGlow,serif:capSerif,cine:capCine,soft:capSoft})[ST.cap](t);};}

// ---------- ACTION + LIP SYNC (Michael 2026-11-28: "talk with their mouths moving, more action, movement at the perfect moment") ----------
// Cast item extras (all optional):
//   line "cam2":[z,cx,cy],"cam2at":"word" = camera moves to that framing at that word.
//   "speak":1            this person's mouth moves with the words of the line (pose "talk" does it too), head bobs, hand gestures
//   "act":"throw","at":"stone"   do an action exactly when the narrator says that word (or "acts":[{"act":..,"at":..},...])
//      acts: jump, throw, strike, fall, raise, point, shake, kneel, turn, nod, appear, recoil, cheer, shout, run, bow
// Line extra: "hit":"giant" (or ["word","word"]) = camera punch + shake + flash on that word. throw/strike/fall/shout/jump hits are automatic.
// Everyone breathes, sways and blinks; walkers swing their arms.
function curLine(t){const n=TL.lines.length;let i=0;for(let k=0;k<n;k++)if(t>=TL.lines[k].s-.12)i=k;return i;}
function wordTime(i,word){if(!word)return null;const ws=TL.lines[i].words||[];const k=String(word).toLowerCase().replace(/[^a-z']/g,'');const w=ws.find(w=>w.w.toLowerCase().replace(/[^a-z']/g,'').startsWith(k));return w?w.s:null;}
function mouthK(t,i){const ws=TL.lines[i].words||[];for(const w of ws)if(t>=w.s-.02&&t<w.e+.02){const d=t-w.s;return .25+.75*Math.abs(Math.sin(d*15+w.s*3));}return 0;}
const HITACTS=['throw','strike','fall','shout','jump','recoil'];
function actTimes(i){const J=(SJ.lines||[])[i]||{};const L=TL.lines[i];const out=[];const hs=J.hit?(Array.isArray(J.hit)?J.hit:[J.hit]):[];for(const h of hs){const tt=wordTime(i,h);if(tt!=null)out.push(tt);}
  for(const c of J.cast||[]){const acts=c.acts||(c.act?[c]:[]);for(const a of acts)if(HITACTS.includes(a.act)){const t0=a.at?wordTime(i,a.at):L.s+.3;if(t0!=null)out.push(t0+(a.act==='fall'?.35:a.act==='jump'?.3:.1));}}return out;}
function hitK(T){if(!TL||!SJ)return 0;const i=curLine(T);let k=0;for(const th of actTimes(i)){const d=T-th;if(d>=0&&d<.9)k=Math.max(k,Math.exp(-d*6));}return k;}
function drawCast2(cast,t,i,L,u){if(!cast)return;
  cast.forEach((c,ci)=>{const base=CAST[c.c]||CAST.MAN;const pose=c.pose||'stand';let s=c.s||.8;
    let x=(c.x??540)+(c.dx||0)*u,y=c.y??1400,rot=0,flip=!!c.flip;
    x+=Math.sin(t*1.1+ci*2.1)*5;
    if(pose==='walk'||pose==='run')y-=Math.abs(Math.sin(t*(pose==='run'?12:7)))*(pose==='run'?26:12);
    if(pose==='sit'||pose==='sleep')y+=60;
    const o={...base,arms:(POSE[pose]||POSE.stand).map(a=>[...a]),eyes:'open',mouth:'line',look:c.look||0,breath:1};
    if(pose==='walk'||pose==='run'){const sw=Math.sin(t*(pose==='run'?12:7))*(pose==='run'?.8:.4);o.arms=[[.3+sw,.25],[.3-sw,.25]];}
    if(pose==='scared'){o.eyes='wide';o.mouth='open';x+=Math.sin(t*40)*3;}if(pose==='pray'){o.eyes='closed';o.tilt=.08;}if(pose==='sleep'){o.eyes='closed';o.tilt=.32+Math.sin(t*1.5)*.02;}
    if(pose==='sad'){o.eyes='down';o.tilt=.12;}if(pose==='cheer'||pose==='wave'){o.mouth='smile';}if(pose==='wave'){o.arms[1]=[2.3+Math.sin(t*9)*.3,.4];}
    if(pose==='cheer'){o.arms=[[2.5+Math.sin(t*8)*.2,.3],[2.5-Math.sin(t*8)*.2,.3]];y-=Math.abs(Math.sin(t*6))*20;}
    if(pose==='raise'){o.eyes=c.face==='open'?'open':'closed';o.mouth='smile';}
    if(pose==='fight'){o.brow='angry';o.mouth='shout';o.arms[1]=[2.4+Math.sin(t*5)*.25,.1];}if(pose==='lie'){o.lie=true;o.eyes='closed';y-=40;}
    if(c.face==='smile')o.mouth='smile';else if(c.face==='open')o.mouth='open';else if(c.face==='wide')o.eyes='wide';else if(c.face==='down')o.eyes='down';
    // talking: real mouth movement on every word, head bob, hand gestures
    if(pose==='talk'||c.speak){const m=mouthK(t,i);o.mouthK=m;o.mouth=m>.05?'open':(o.mouth==='smile'?'smile':'line');o.tilt=(o.tilt||0)+Math.sin(t*6.5+ci)*.035*(m>0?1:.3);
      if(pose==='talk'||pose==='stand'){const g1=Math.sin(t*3.7+ci*1.3);o.arms[1]=[.9+g1*.45,.7+g1*.3];if(pose==='talk')o.arms[0]=[.35+Math.max(0,-g1)*.4,.5];}}
    // blink
    if(o.eyes==='open'&&((t+ci*1.37)%3.4)<.11)o.eyes='closed';
    // timed actions
    const acts=c.acts||(c.act?[c]:[]);
    for(const a of acts){const t0=a.at?wordTime(i,a.at):L.s+.3;if(t0==null)continue;const p=ss(t0-.05,t0+.35,t),pre=ss(t0-.5,t0-.05,t);
      switch(a.act){
      case 'jump':y-=Math.sin(ss(t0-.1,t0+.5,t)*Math.PI)*190;if(p>0&&p<1)o.arms=[[2.3,.3],[2.3,.3]];break;
      case 'throw':o.arms[1]=[lerp(lerp(o.arms[1][0],2.9,pre),1.35,ss(t0-.06,t0+.1,t)),lerp(.4,0,p)];o.brow='angry';if(pre>0&&p<1)o.mouth='shout';break;
      case 'strike':for(const k of[0,1])o.arms[k]=[lerp(lerp(.3,2.8,pre),1.2,ss(t0-.06,t0+.1,t)),.1];o.brow='angry';o.mouth='shout';x+=(flip?-1:1)*40*ss(t0-.06,t0+.12,t);break;
      case 'fall':rot=lerp(0,-1.5,ss(t0,t0+.4,t));if(t>t0){o.eyes='closed';o.mouth='open';}break;
      case 'raise':o.arms=[[lerp(o.arms[0][0],2.7,p),.05],[lerp(o.arms[1][0],2.7,p),.05]];if(p>.5)o.mouth='smile';break;
      case 'point':o.arms[1]=[lerp(o.arms[1][0],1.65,p),lerp(o.arms[1][1],0,p)];o.look=1;break;
      case 'shake':if(t>t0){x+=Math.sin(t*55)*9;o.eyes='wide';o.mouth='open';}break;
      case 'kneel':y+=lerp(0,150,p);o.tilt=(o.tilt||0)+.15*p;if(p>.3){o.arms=[[.75,1.75],[.75,1.75]];o.eyes='closed';}break;
      case 'bow':o.tilt=(o.tilt||0)+.35*p;o.eyes=p>.5?'closed':o.eyes;break;
      case 'turn':if(t>t0)flip=!flip;break;
      case 'nod':if(t>t0&&t<t0+1)o.tilt=(o.tilt||0)+Math.abs(Math.sin((t-t0)*9))*.12;break;
      case 'appear':s*=t<t0-.05?0:Math.min(1.08,1-Math.pow(1-p,3)*1.0+Math.sin(p*Math.PI)*.08);break;
      case 'recoil':x-=(flip?-1:1)*90*Math.sin(Math.min(1,p)*Math.PI*.5);if(t>t0){o.eyes='wide';o.arms=[[1.9,.5],[2.0,.4]];}break;
      case 'cheer':if(t>t0){o.arms=[[2.6,.2],[2.6,.2]];o.mouth='smile';y-=Math.abs(Math.sin((t-t0)*8))*40;}break;
      case 'shout':if(t>t0-.05&&t<t0+1.2){o.mouth='shout';o.eyes='wide';o.brow='angry';}break;
      case 'run':x+=(flip?-1:1)*lerp(-260,0,p);y-=Math.abs(Math.sin(t*12))*24*(p<1?1:0);break;}}
    if(s<=0.01)return;
    for(const a of acts)if(a.act==='throw'){const t0=a.at?wordTime(i,a.at):L.s+.3,t1=a.to?wordTime(i,a.to):t0+.5;if(t0==null||t1==null)continue;const q=(t-t0)/Math.max(.2,t1-t0);if(q>0&&q<1.02){const dir=flip?-1:1;
      const sx=x+dir*80*s,sy=y-880*s,ex=a.tx??(x+dir*560),ey=a.ty??(y-900*s);const px=lerp(sx,ex,q),py=lerp(sy,ey,q)-Math.sin(q*Math.PI)*120;
      g.save();g.strokeStyle='rgba(255,214,74,.85)';g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(lerp(sx,ex,Math.max(0,q-.12)),lerp(sy,ey,Math.max(0,q-.12))-Math.sin(Math.max(0,q-.12)*Math.PI)*120);g.lineTo(px,py);g.stroke();
      P(()=>{g.beginPath();g.ellipse(px,py,30,24,t*8,0,7);},'#a29d93',8);g.restore();}}
    g.save();if(flip){g.translate(x,0);g.scale(-1,1);g.translate(-x,0);}if(rot){g.translate(x,y);g.rotate(rot);g.translate(-x,-y);}figX(x,y,s,o,t);g.restore();});}
{const _drawCast=drawCast,_cam=cam,_render=window.render,_vig2=vignette;
  drawCast=function(cast,t,i,L,u){return S()?drawCast2(cast,t,i,L,u):_drawCast(cast,t,i,L,u);};
  cam=function(z,cx,cy,rot=0){const T=window.__T;if(S()&&T!=null&&TL&&SJ){const li=curLine(T),J=(SJ.lines||[])[li]||{};if(J.cam2){const t0=J.cam2at?wordTime(li,J.cam2at):TL.lines[li].s+.5;if(t0!=null){const b=ss(t0-.1,t0+.7,T);z=lerp(z,J.cam2[0]*(z/((J.cam||[1])[0]||1)),b);cx=lerp(cx,J.cam2[1],b);cy=lerp(cy,J.cam2[2],b);}}cx+=Math.sin(T*.7)*7;cy+=Math.cos(T*.53)*6;const k=hitK(T);z*=1+.09*k;cx+=Math.sin(T*73)*20*k;cy+=Math.cos(T*61)*15*k;rot+=Math.sin(T*47)*.012*k;}return _cam(z,cx,cy,rot);};
  window.render=function(t){window.__T=t;return _render(t);};
  vignette=function(a){_vig2(a);const T=window.__T;if(S()&&T!=null){const k=hitK(T);if(k>.55){g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle=`rgba(255,250,235,${(k-.55)*.9})`;g.fillRect(0,0,W,H);g.restore();}}};}
