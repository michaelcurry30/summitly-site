// ---------- TOON STYLES (2026-11-28) ----------
// Michael wanted cartoons like his reference clips (expressive faces, thick outlines, cel shading, rich scenery),
// and every channel looking different. A script picks its look with "style" in <id>.json (or ?style= in the URL):
//   bold  = Rep Atlas      (thick black lines, bright flat colours, white spaced caps + glowing coloured keywords)
//   gold  = Focus Forge    (clean lines, warm grade, big gold word-pop captions)
//   story = animatedstickhabit / Parables (brown ink, paper texture, serif captions with the spoken word highlighted)
//   cine  = What If / Beginnings (dramatic teal-orange grade, white caps + gold script keyword)
//   soft  = Satisfy / Women of faith (pastel grade, coloured pill captions)
//   line  = white line-art people on bright painted scenery, big gold word-pop captions (Michael's 2nd reference, 2026-11-29)
// Without a style the old storybook-sketch look is used (bb01/bs01 stay as they were posted).
const STYLES={
  bold:{line:'#15110e',lw:1.15,cel:.2,cap:'glow',grade:'bold'},
  gold:{line:'#2a2018',lw:.95,cel:.16,cap:'gold',grade:'warm'},
  story:{line:'#4a3220',lw:.85,cel:.14,cap:'serif',grade:'paper'},
  cine:{line:'#0e0d12',lw:1,cel:.32,cap:'cine',grade:'teal'},
  soft:{line:'#4d3346',lw:.8,cel:.12,cap:'soft',grade:'pastel',blush:1},
  line:{line:'#26221f',lw:1.3,cel:.13,cap:'gold',grade:'bold',mono:1},
  anime:{line:'#0a0a12',lw:1.4,cel:.34,cap:'cine',grade:'night',director:1,anime:1},
  // action-style channel variants (Michael 2026-11-29: "make my videos look like this from now on"); same look, own colour mood each
  anime_blue:{line:'#0a0a12',lw:1.4,cel:.34,cap:'glow',grade:'night',director:1,anime:1},
  anime_gold:{line:'#140c04',lw:1.4,cel:.32,cap:'gold',grade:'amber',director:1,anime:1},
  anime_ember:{line:'#120606',lw:1.4,cel:.34,cap:'cine',grade:'ember',director:1,anime:1},
  anime_jade:{line:'#04100c',lw:1.4,cel:.32,cap:'serif',grade:'jade',director:1,anime:1},
  anime_rose:{line:'#170812',lw:1.3,cel:.3,cap:'soft',grade:'rose',director:1,anime:1}};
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


// ---------- body-part helpers ----------
function capPath(x0,y0,x1,y1,w0,w1,flat){const a=Math.atan2(y1-y0,x1-x0),h=Math.PI/2;g.beginPath();g.arc(x0,y0,w0,a+h,a-h);
  if(flat){g.lineTo(x1+Math.cos(a-h)*w1,y1+Math.sin(a-h)*w1);g.lineTo(x1+Math.cos(a+h)*w1,y1+Math.sin(a+h)*w1);}else g.arc(x1,y1,w1,a-h,a+h);g.closePath();}
// hand at the wrist, fingers along angle a. kind: relax | open | fist | point. ts: which side the thumb is on.
function hand(x,y,a,kind,ts,SK){g.save();g.translate(x,y);g.rotate(a);const fsh=shade(SK,.1);
  const finger=(x0,y0,x1,y1,w)=>P(()=>capPath(x0,y0,x1,y1,w,w*.9),SK,6);
  const thumb=(x1,y1)=>P(()=>capPath(8,ts*14,x1,y1,10,8.5),fsh,6);
  if(kind==='open'){for(let k=0;k<4;k++){const fa=(k-1.5)*.24*-ts,y0=(k-1.5)*11*-ts,len=k===0||k===3?40:48;finger(26,y0,26+Math.cos(fa)*len,y0+Math.sin(fa)*len,8.5);}
    P(()=>{g.beginPath();g.ellipse(18,0,27,26,0,0,7);},SK,7);thumb(26,ts*44);}
  else if(kind==='fist'){P(()=>{g.beginPath();g.roundRect(-4,-27,54,54,22);},SK,7);g.strokeStyle=shade(SK,.35);g.lineWidth=4;g.lineCap='round';for(const yy of[-13,0,13]){g.beginPath();g.moveTo(36,yy);g.lineTo(48,yy);g.stroke();}
    P(()=>capPath(14,ts*20,34,ts*16,10,9),fsh,6);}
  else if(kind==='point'){for(let k=0;k<3;k++)finger(30,(-ts)*(k*10+2),46,(-ts)*(k*10+2),8);finger(28,ts*12,84,ts*10,8.5);
    P(()=>{g.beginPath();g.roundRect(-4,-25,46,50,19);},SK,7);thumb(30,ts*30);}
  else{for(let k=0;k<4;k++){const y0=(k-1.5)*10.5*-ts,len=k===0||k===3?26:32;finger(26,y0,26+len,y0+ts*4,8.5);}
    P(()=>{g.beginPath();g.ellipse(18,0,26,25,0,0,7);},SK,7);g.strokeStyle=shade(SK,.3);g.lineWidth=3.5;for(const yy of[-6,5])  {g.beginPath();g.moveTo(40,yy*-ts);g.lineTo(52,yy*-ts);g.stroke();}thumb(24,ts*30);}
  g.restore();}

// ---------- the toon figure: feet at (x,y), ~1000 units tall ----------
function fig2(x,y,s,o,t=0){const ST=S();toonCast();o={head:'cloth',beard:true,eyes:'open',mouth:'line',arms:[[.15,.1],[.15,.1]],robe:'#efeae1',look:0,skin:'#d9a27a',...o};
  // "line" style (Michael 2026-11-29 reference): white line-art people, all colour lives in the painted background
  if(ST.mono&&!o.angel){const W1='#faf8f4',W2='#ece8e1';o={...o,skin:W1,robe:W1,sash:W2,hairCol:W2,beardCol:W2,clothCol:W1,hoodCol:W2,band:W2,hoodie:W1};if(o.mantle)o.mantle=W2;}
  const SK=o.skin,K=ST.line,HAIR=o.hairCol||'#3a2a1e';
  g.save();g.translate(x,y);g.scale(s,s);if(o.lie)g.rotate(-Math.PI/2+.05);if(o.squash)g.scale(1+o.squash*.6,1-o.squash);
  if(!o.lie){g.fillStyle='rgba(0,0,0,.22)';g.beginPath();g.ellipse(0,0,165,24,0,0,7);g.fill();}
  const B=o.breath?Math.sin(t*2.2)*4:0;
  if(o.lean)g.rotate(o.lean);
  // legs / feet
  if(o.modern){P(()=>{g.beginPath();g.moveTo(-72,-420);g.lineTo(-82,-24);g.lineTo(-18,-24);g.lineTo(0,-320);g.lineTo(18,-24);g.lineTo(82,-24);g.lineTo(72,-420);g.closePath();},cel(-82,82,'#33445e'),10);
    for(const sx of[-1,1])P(()=>{g.beginPath();g.roundRect(sx<0?-108:8,-40,100,42,18);},'#f4f4f4',9);}
  else{for(const sx of[-1,1]){const st=o.step!=null,ph=st?o.step+(sx>0?Math.PI:0):0;const fx=sx*52+(st?Math.sin(ph)*40:0),fy=-14-(st?Math.max(0,Math.cos(ph))*28:0);P(()=>{g.beginPath();g.ellipse(fx,fy,46,19,0,0,7);},SK,8);g.strokeStyle='#5a3a22';g.lineWidth=7;g.beginPath();g.moveTo(fx-26,fy-10);g.lineTo(fx+20,fy+8);g.stroke();}}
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
  // arms: tapered sleeves with a bend at the elbow, flared cuff, real hands
  const sleeve=o.modern?(o.hoodie||'#1c1c1e'):(o.mantle||o.robe);const HK=o.hands||['relax','relax'];
  // Human proportions (Michael 2026-11-29: "no wobbly stick arms, look like a human body"): fixed bone lengths (no stretching),
  // elbow bends one way only, thick shoulder/upper arm tapering to a narrower forearm and wrist, rounded shoulder cap.
  for(const [i,sx] of[[0,-1],[1,1]]){let [a1,a2]=o.arms[i];a2=Math.max(0.04,Math.min(2.5,a2));const L1=158,L2=150,sxp=sx*92,syp=-600+B;
    const ex=sxp+Math.sin(a1)*L1*sx,ey=syp+Math.cos(a1)*L1,wx=ex+Math.sin(a1+a2)*L2*sx,wy=ey+Math.cos(a1+a2)*L2;const fa=Math.atan2(wy-ey,wx-ex);
    const flare=o.modern?27:40;
    const gr=(x0,y0,x1,y1,w)=>{const a=Math.atan2(y1-y0,x1-x0),nx=-Math.sin(a),ny=Math.cos(a),mx=(x0+x1)/2,my=(y0+y1)/2;const gg=g.createLinearGradient(mx-nx*w*sx,my-ny*w*sx,mx+nx*w*sx,my+ny*w*sx);const sh=shade(sleeve,ST.cel);gg.addColorStop(0,sleeve);gg.addColorStop(.58,sleeve);gg.addColorStop(.58,sh);gg.addColorStop(1,sh);return gg;};
    // one seamless shape: outline both parts first, then fill both, so there is no line at the elbow or down the sleeve
    g.strokeStyle=K;g.lineWidth=20*ST.lw;g.lineJoin='round';capPath(sxp,syp,ex,ey,48,38);g.stroke();capPath(ex,ey,wx,wy,37,o.modern?31:flare,true);g.stroke();
    g.fillStyle=sleeve;capPath(sxp,syp,ex,ey,48,38);g.fill();capPath(ex,ey,wx,wy,37,o.modern?31:flare,true);g.fill();
    // blend the shoulder into the torso: repaint the part of the upper arm that lies inside the body with the body's own fill,
    // so the arm grows out of the shoulder instead of being a tube stuck on top
    if(!o.armor){g.save();g.beginPath();
    if(o.modern){g.moveTo(-104,-645+B);g.bezierCurveTo(-122,-560,-116,-470,-108,-390);g.quadraticCurveTo(0,-368,108,-390);g.bezierCurveTo(116,-470,122,-560,104,-645+B);g.quadraticCurveTo(0,-678+B,-104,-645+B);}
    else{g.moveTo(-104,-645+B);g.bezierCurveTo(-128,-500,-160,-200,-150,-26);g.quadraticCurveTo(0,-2,150,-26);g.bezierCurveTo(160,-200,128,-500,104,-645+B);g.quadraticCurveTo(0,-676+B,-104,-645+B);}
    g.clip();g.fillStyle=o.mantle&&!o.modern?sleeve:cel(o.modern?-120:-150,o.modern?120:150,o.modern?(o.hoodie||'#1c1c1e'):o.robe);
    const mx=sxp+(ex-sxp)*.6,my=syp+(ey-syp)*.6;capPath(sxp,syp,mx,my,62,52);g.fill();g.restore();}
    g.save();g.translate(wx,wy);g.rotate(fa);g.fillStyle=shade(sleeve,.55);g.beginPath();g.ellipse(-2,0,8,flare-8,0,0,7);g.fill();g.restore();
    hand(wx-Math.cos(fa)*2,wy-Math.sin(fa)*2,fa,HK[i],sx,SK);}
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
  const up=o.brow==='up',worry=!up&&(wide||o.eyes==='down'||o.brow==='worry'),angry=o.brow==='angry';
  for(const sx of[-1,1]){const iy=up?EY-58:angry?EY-28:worry?EY-(wide?60:52):EY-42,oy=up?EY-54:angry?EY-54:worry?EY-(wide?46:38):EY-46;g.beginPath();g.moveTo(hx+sx*14,iy);g.quadraticCurveTo(hx+sx*36,Math.min(iy,oy)-8,hx+sx*58,oy);g.stroke();}g.restore();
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
  else if(kind==='night'){const vg=g.createRadialGradient(W/2,H*.45,H*.3,W/2,H*.5,H*.8);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(5,5,30,.5)');g.fillStyle=vg;g.fillRect(0,0,W,H);}
  else if(kind==='amber'||kind==='ember'||kind==='jade'||kind==='rose'){const C={amber:'rgba(255,170,60,.32)',ember:'rgba(255,70,40,.3)',jade:'rgba(40,200,160,.28)',rose:'rgba(255,110,190,.28)'}[kind];
    g.globalCompositeOperation='soft-light';g.fillStyle=C;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';
    const vg=g.createRadialGradient(W/2,H*.45,H*.3,W/2,H*.5,H*.8);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(10,5,20,.5)');g.fillStyle=vg;g.fillRect(0,0,W,H);}
  else if(kind==='warm'){g.globalCompositeOperation='soft-light';g.fillStyle='rgba(255,170,70,.25)';g.fillRect(0,0,W,H);}
  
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
  // speech bubble: a line with "say":"I'M NOT GOD" pops a comic bubble at the top of the frame for that line (Michael's 2nd reference)
  function bubble(t){if(!TL||!SJ)return;const li=curLine(t),J=(SJ.lines||[])[li]||{};if(!J.say)return;const L=TL.lines[li];
    const a=ss(L.s,L.s+.18,t)*(1-ss(L.e-.15,L.e+.05,t));if(a<=0)return;const ST=S();g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=Math.min(1,a*1.4);
    const txt=String(J.say).toUpperCase();let fs=88;g.font=`900 ${fs}px MS`;while(g.measureText(txt).width>860&&fs>40){fs-=4;g.font=`900 ${fs}px MS`;}
    const tw=g.measureText(txt).width,bw=tw+110,bh=fs+90,bx=540-bw/2,by=150,sc=.7+.3*Math.min(1,a*1.2)+.06*Math.sin(Math.min(1,a)*Math.PI);
    g.translate(540,by+bh/2);g.scale(sc,sc);g.translate(-540,-(by+bh/2));
    g.fillStyle='#fff';g.strokeStyle=ST?ST.line:'#111';g.lineWidth=11;g.lineJoin='round';
    g.beginPath();g.roundRect(bx,by,bw,bh,bh/2);g.moveTo(540-60,by+bh-4);g.lineTo(540-95,by+bh+60);g.lineTo(540+10,by+bh-4);g.fill();
    g.beginPath();g.roundRect(bx,by,bw,bh,bh/2);g.stroke();g.beginPath();g.moveTo(540-60,by+bh+2);g.lineTo(540-95,by+bh+60);g.lineTo(540+10,by+bh+2);g.stroke();
    g.fillStyle='#fff';g.fillRect(540-62,by+bh-14,70,16);
    g.fillStyle=ST?ST.line:'#111';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,540,by+bh/2+4);g.restore();}
  caption=function(t){bubble(t);const ST=S();if(!ST||ST.cap==='gold')return _caption(t);if(!TL||window.__capSkip)return;({glow:capGlow,serif:capSerif,cine:capCine,soft:capSoft})[ST.cap](t);};}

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
const outBack=p=>{const c=1.9;p=Math.min(1,Math.max(0,p));return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);};
// smooth "beat" energy from the last few words: rises on each word, decays naturally (stressed/long words count more)
function beat(t,i){const ws=TL.lines[i].words||[];let e=0,idx=0;for(let k=0;k<ws.length;k++){const d=t-ws[k].s;if(d<0)break;idx=k;if(d>2)continue;
  const bare=ws[k].w.replace(/[^A-Za-z]/g,'');const str=(bare.length>=6||/[!?]/.test(ws[k].w)||/^[A-Z]/.test(bare)&&k>0)?1:.35;e+=str*(d<.14?d/.14:Math.exp(-(d-.14)*3.2));}
  return {e:Math.min(1.2,e),idx};}
function drawCast2(cast,t,i,L,u){if(!cast)return;const speakers=cast.filter(c=>c.speak||c.pose==='talk').map(c=>c.x??540);
  cast.forEach((c,ci)=>{const base=CAST[c.c]||CAST.MAN;const pose=c.pose||'stand';let s=c.s||.8;
    let x=(c.x??540)+(c.dx||0)*u,y=c.y??1400,rot=0,flip=!!c.flip;const ph=ci*2.1+(c.x||0)*.01;
    // idle life: weight shift, breathing, wandering eyes
    const wsh=Math.sin(t*.85+ph);x+=wsh*6;
    const o={...base,arms:(POSE[pose]||POSE.stand).map(a=>[...a]),hands:['relax','relax'],eyes:'open',mouth:'line',breath:1,lean:wsh*.012};
    const myX=c.x??540,other=speakers.find(sx=>sx!==myX);
    o.look=c.look??(other!=null&&!(c.speak||pose==='talk')?Math.sign(other-myX)*(flip?-1:1)*.8:.55*Math.pow(Math.sin(t*.45+ph),3));
    if(S().anime){if(c.aura)o.aura=c.aura;if(!c.hero&&!c.aura)o.gray=1;if(c.sweat||pose==='scared'||pose==='fight'||pose==='sad')o.sweat=1;}
    if(pose==='walk'||pose==='run'){const run=pose==='run',stp=t*(run?11:6.5);o.step=stp;y-=Math.abs(Math.sin(stp))*(run?22:9);const sw=Math.sin(stp)*(run?.75:.38);
      o.arms=[[.22+sw,.35+(run?.6:0)],[.22-sw,.35+(run?.6:0)]];o.lean=(run?.08:.03)*(c.dx>=0?1:-1)*(flip?-1:1);}
    if(pose==='sit'||pose==='sleep')y+=60;
    if(pose==='scared'){o.eyes='wide';o.mouth='open';x+=Math.sin(t*38)*2.5;o.hands=['open','open'];o.lean-=.03;}
    if(pose==='pray'){o.eyes='closed';o.tilt=.08;o.hands=['open','open'];}if(pose==='sleep'){o.eyes='closed';o.tilt=.32+Math.sin(t*1.5)*.02;}
    if(pose==='sad'){o.eyes='down';o.tilt=.12;o.lean+=.02;}if(pose==='cheer'||pose==='wave'){o.mouth='smile';o.hands[1]='open';}
    if(pose==='wave'){const wv=Math.sin(t*7);o.arms[1]=[2.35+wv*.18,.5-wv*.25];}
    if(pose==='cheer'){const ch=Math.abs(Math.sin(t*5));o.arms=[[2.45+ch*.15,.35-ch*.2],[2.45+ch*.15,.35-ch*.2]];y-=ch*22;o.squash=-.04*ch;o.hands=['open','open'];}
    if(pose==='raise'){o.eyes=c.face==='open'?'open':'closed';o.mouth='smile';o.hands=['open','open'];}
    if(pose==='bless'||pose==='point')o.hands[1]=pose==='point'?'point':'open';
    if(pose==='fight'){o.brow='angry';o.mouth='shout';o.hands=['fist','fist'];o.arms[1]=[2.3+Math.sin(t*2.2)*.07,.5+Math.sin(t*2.2+.6)*.05];o.lean+=.03;}
    if(pose==='lie'){o.lie=true;o.eyes='closed';y-=40;}
    if(c.face==='smile')o.mouth='smile';else if(c.face==='open')o.mouth='open';else if(c.face==='wide')o.eyes='wide';else if(c.face==='down')o.eyes='down';
    // talking: mouth shapes on every word, gestures land on stressed words, head and brows follow the speech
    if(pose==='talk'||c.speak){const m=mouthK(t,i);o.mouthK=m;o.mouth=m>.05?'open':(o.mouth==='smile'?'smile':'line');
      const {e,idx}=beat(t,i);const side=(Math.floor(idx/3)%2)?0:1;
      if(['talk','stand','point'].includes(pose)&&!(pose==='point'&&side===1)){o.arms[side]=[.62+e*.75,1.0-e*.45];o.hands[side]=e>.35?'open':'relax';
        o.arms[1-side]=[o.arms[1-side][0]+e*.12,o.arms[1-side][1]+e*.15];}
      o.tilt=(o.tilt||0)+e*.045*(idx%2?1:-1)+Math.sin(t*2.3+ph)*.015;if(e>.7&&o.brow!=='angry')o.brow='up';o.lean+=.015+e*.015;y-=e*4;}
    // secondary motion: arms drift with a lag (overlapping action)
    o.arms=o.arms.map(([a1,a2],k)=>[a1+Math.sin(t*1.1+ph+k*1.3)*.012,a2+Math.sin(t*1.1+ph+k*1.3-.8)*.015]);
    // blink (sometimes double)
    if(o.eyes==='open'){const bc=(t+ci*1.37)%3.7;if(bc<.1||(ci%2&&bc>.22&&bc<.3))o.eyes='closed';}
    // timed actions, eased with anticipation + follow-through
    const acts=c.acts||(c.act?[c]:[]);
    for(const a of acts){const t0=a.at?wordTime(i,a.at):L.s+.3;if(t0==null)continue;const p=ss(t0-.05,t0+.35,t),pre=ss(t0-.5,t0-.05,t),ob=outBack((t-t0+.05)/.42);
      switch(a.act){
      case 'jump':{if(t<t0){const cr=ss(t0-.32,t0-.04,t);o.squash=.13*cr;o.arms=[[lerp(o.arms[0][0],.9,cr),.6],[lerp(o.arms[1][0],.9,cr),.6]];}
        else{const q=(t-t0)/.6;if(q<1){y-=Math.sin(q*Math.PI)*210;o.squash=-.09*Math.sin(q*Math.PI);o.arms=[[2.4,.25],[2.4,.25]];o.hands=['open','open'];o.mouth='smile';}
        else{const d=t-t0-.6;o.squash=.14*Math.exp(-d*7)*Math.max(0,Math.cos(d*18));}}break;}
      case 'throw':{const rel=ss(t0-.07,t0+.08,t);o.arms[1]=[lerp(lerp(o.arms[1][0],2.95,pre),1.15+.25*Math.min(1,ss(t0+.08,t0+.5,t)),rel),lerp(lerp(o.arms[1][1],.5,pre),0,rel)];
        o.hands[1]=t<t0?'fist':'open';o.brow='angry';if(pre>0&&t<t0+.6)o.mouth='shout';o.lean+=lerp(-.05*pre,.06,rel);x+=(flip?-1:1)*lerp(-12*pre,18,rel);break;}
      case 'strike':{const rel=ss(t0-.06,t0+.08,t);for(const k of[0,1]){o.arms[k]=[lerp(lerp(o.arms[k][0],2.85,pre),1.1,rel),.12];o.hands[k]='fist';}o.brow='angry';o.mouth='shout';o.lean+=lerp(-.06*pre,.09,rel);x+=(flip?-1:1)*45*rel;break;}
      case 'fall':{const q=Math.min(1,Math.max(0,(t-t0)/.42));rot=-1.5*q*q;if(q>=1){const d=t-t0-.42;rot+=Math.exp(-d*7)*Math.sin(d*26)*.07;}if(t>t0){o.eyes='closed';o.mouth='open';o.hands=['open','open'];o.arms=[[lerp(o.arms[0][0],1.6,q),.3],[lerp(o.arms[1][0],2.2,q),.3]];}break;}
      case 'raise':o.arms=[[lerp(o.arms[0][0],2.7,ob),.06],[lerp(o.arms[1][0],2.7,ob),.06]];if(p>.3){o.mouth='smile';o.hands=['open','open'];}break;
      case 'point':o.arms[1]=[lerp(o.arms[1][0],1.62,ob),lerp(o.arms[1][1],0,ob)];if(p>.2)o.hands[1]='point';o.look=1;o.lean+=.03*p;break;
      case 'shake':if(t>t0){x+=Math.sin(t*48)*7*Math.max(.4,Math.exp(-(t-t0)*1.5));o.eyes='wide';o.mouth='open';o.hands=['open','open'];}break;
      case 'kneel':y+=lerp(0,150,ob);o.squash=.05*Math.sin(p*Math.PI);o.tilt=(o.tilt||0)+.15*p;if(p>.3){o.arms=[[.75,1.75],[.75,1.75]];o.eyes='closed';o.hands=['open','open'];}break;
      case 'bow':o.tilt=(o.tilt||0)+.35*ob;o.lean+=.08*p;o.eyes=p>.5?'closed':o.eyes;break;
      case 'turn':if(t>t0)flip=!flip;if(Math.abs(t-t0)<.12)o.squash=-.04;break;
      case 'nod':if(t>t0&&t<t0+1.1)o.tilt=(o.tilt||0)+Math.max(0,Math.sin((t-t0)*8))*.11*Math.exp(-(t-t0)*1.5);break;
      case 'appear':s*=t<t0-.05?0:outBack((t-t0+.05)/.5);break;
      case 'recoil':{const q=Math.min(1,Math.max(0,(t-t0)/.3));x-=(flip?-1:1)*90*outBack(q);o.lean-=(flip?-1:1)*.08*q*Math.exp(-Math.max(0,t-t0-.3)*2);if(t>t0){o.eyes='wide';o.mouth='open';o.arms=[[1.9,.5],[2.0,.4]];o.hands=['open','open'];}break;}
      case 'cheer':if(t>t0){const ch=Math.abs(Math.sin((t-t0)*6));o.arms=[[2.55,.2],[2.55,.2]];o.hands=['open','open'];o.mouth='smile';y-=ch*40;o.squash=ch<.15?.08:-.05;}break;
      case 'shout':if(t>t0-.05&&t<t0+1.2){o.mouth='shout';o.eyes='wide';o.brow='angry';o.lean+=.05*ss(t0-.05,t0+.1,t);o.hands=['fist','fist'];}break;
      case 'run':x+=(flip?-1:1)*lerp(-260,0,p);if(p<1){o.step=t*11;y-=Math.abs(Math.sin(t*11))*22;}break;}}
    if(s<=0.01)return;
    for(const a of acts)if(a.act==='throw'){const t0=a.at?wordTime(i,a.at):L.s+.3,t1=a.to?wordTime(i,a.to):t0+.5;if(t0==null||t1==null)continue;const q=(t-t0)/Math.max(.2,t1-t0);if(q>0&&q<1.02){const dir=flip?-1:1;
      const sx=x+dir*420*s,sy=y-470*s,ex=a.tx??(x+dir*560),ey=a.ty??(y-900*s);const px=lerp(sx,ex,q),py=lerp(sy,ey,q)-Math.sin(q*Math.PI)*120;
      g.save();g.strokeStyle='rgba(255,214,74,.85)';g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(lerp(sx,ex,Math.max(0,q-.12)),lerp(sy,ey,Math.max(0,q-.12))-Math.sin(Math.max(0,q-.12)*Math.PI)*120);g.lineTo(px,py);g.stroke();
      P(()=>{g.beginPath();g.ellipse(px,py,30,24,t*8,0,7);},'#a29d93',8);g.restore();}}
    g.save();if(flip){g.translate(x,0);g.scale(-1,1);g.translate(-x,0);}if(rot){g.translate(x,y);g.rotate(rot);g.translate(-x,-y);}figX(x,y,s,o,t);g.restore();});}
{const _drawCast=drawCast,_cam=cam,_render=window.render,_vig2=vignette;
  drawCast=function(cast,t,i,L,u){return S()?drawCast2(cast,t,i,L,u):_drawCast(cast,t,i,L,u);};
// AUTO-DIRECTOR (Michael 2026-11-29: "make it look like these" - his references cut between close-ups, two-shots and wides with
// constant push-ins). For any story line without its own "cam"/"cam2", the camera frames the action itself:
// speaker -> big close-up on the face; every 2nd talking line -> over-the-shoulder two-shot; throws/strikes/runs/falls or
// every 4th line -> wide shot that fits everyone. Each new line is a hard cut; inside a line the camera slowly pushes in.
// It overrides a line's plain "cam" (old wide framings); "cam2" moves still win. Opt out per line with "wide":1 (keeps "cam") or for a whole script with "director":false.
function director(li,T){const J=(SJ.lines||[])[li]||{};if(!S().director||J.cam2||J.wide||SJ.director===false)return null;const cast=J.cast;if(!cast||!cast.length)return null;
  const L=TL.lines[li],u=ss(L.s,L.e,T);
  const PP=c=>{const s=c.s||.8,x=(c.x??540)+(c.dx||0)*u,y=(c.y??1400)+((c.pose==='sit'||c.pose==='sleep')?60:0);return c.pose==='lie'?{x:x-420*s,hy:y-450,s}:{x,hy:y-795*s,s};};
  const spk=cast.filter(c=>c.speak||c.pose==='talk'),act=cast.filter(c=>c.act||c.acts);
  const actStr=c=>(c.act||'')+' '+(c.acts||[]).map(q=>q.act||'').join(' ');
  const big=act.some(c=>/throw|strike|run|fall|jump/.test(actStr(c))||c.to!=null||c.tx!=null)||cast.some(c=>c.pose==='run'||c.pose==='walk'&&c.dx);
  const k=li%4;let z,cx,cy,dut=0;const ps=cast.map(PP);
  if(big||k===3||cast.some(c=>c.pose==='lie')&&!spk.length){const x0=Math.min(...ps.map(p=>p.x)),x1=Math.max(...ps.map(p=>p.x));
    z=Math.max(1,Math.min(big?1.15:1.3,1000/(x1-x0+460)));cx=(x0+x1)/2;cy=Math.min(...ps.map(p=>p.hy))+340;}
  else{const f=spk[0]||act[0]||cast[0],p=PP(f);
    if(k===1&&cast.length>1){const o=cast.filter(c=>c!==f).map(PP).sort((a,b)=>Math.abs(a.x-p.x)-Math.abs(b.x-p.x))[0];
      z=Math.max(1.1,Math.min(1.4,900/(Math.abs(o.x-p.x)+420)));cx=p.x*.62+o.x*.38;cy=Math.min(p.hy,o.hy)+250;}
    else{z=1.75*Math.sqrt(.8/p.s);cx=p.x;cy=p.hy+300;dut=(li%2?.045:-.045);}}
  z*=1+.08*u;cx+=Math.sin(T*.5)*10;return[z,cx,cy,dut];}
  cam=function(z,cx,cy,rot=0){const T=window.__T;if(S()&&T!=null&&TL&&SJ){const li=curLine(T),J=(SJ.lines||[])[li]||{};const D=director(li,T);if(D){z=D[0];cx=D[1];cy=D[2];rot+=D[3]||0;}if(J.cam2){const t0=J.cam2at?wordTime(li,J.cam2at):TL.lines[li].s+.5;if(t0!=null){const b=ss(t0-.1,t0+.7,T);z=lerp(z,J.cam2[0]*(z/((J.cam||[1])[0]||1)),b);cx=lerp(cx,J.cam2[1],b);cy=lerp(cy,J.cam2[2],b);}}cx+=Math.sin(T*.7)*7;cy+=Math.cos(T*.53)*6;const k=hitK(T);z*=1+.09*k;cx+=Math.sin(T*73)*20*k;cy+=Math.cos(T*61)*15*k;rot+=Math.sin(T*47)*.012*k;}return _cam(z,cx,cy,rot);};
  window.render=function(t){window.__T=t;return _render(t);};
  vignette=function(a){_vig2(a);const T=window.__T;if(S()&&T!=null){const k=hitK(T);if(k>.55){g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle=`rgba(255,250,235,${(k-.55)*.9})`;g.fillRect(0,0,W,H);g.restore();}}};}

// ---------- FLOW MODE: real 3D clips from Google Flow as the picture (script has "bg":"out/<id>_bg.mp4") ----------
// The background video is cut to the voiceover with ffmpeg first; this layer adds captions in the channel's style,
// verse title, quick cut flashes and the CHOSEN end card.
let FV=null;
async function flowFrame(t){if(!FV){FV=document.createElement('video');FV.muted=true;FV.preload='auto';FV.src=URL.createObjectURL(await (await fetch(SJ.bg)).blob());await new Promise(r=>FV.addEventListener('loadeddata',r,{once:true}));}
  const tt=Math.min(t,FV.duration-0.04);if(Math.abs(FV.currentTime-tt)>0.001){FV.currentTime=tt;await new Promise(r=>FV.addEventListener('seeked',r,{once:true}));}
  g.drawImage(FV,0,0,W,H);}
async function flowRender(t){g.setTransform(1,0,0,1,0,0);g.filter='none';const n=TL.lines.length,END=TL.lines[n-1].e+.5;
  await flowFrame(t);
  const cuts=SJ.cuts||[];for(const c of cuts){const d=t-c;if(d>=0&&d<.12){g.fillStyle=`rgba(255,248,230,${.35*(1-d/.12)})`;g.fillRect(0,0,W,H);}}
  const vg=g.createLinearGradient(0,H*.45,0,H);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.45)');g.fillStyle=vg;g.fillRect(0,0,W,H);
  let i=0;for(let k=0;k<n;k++)if(t>=TL.lines[k].s-.12)i=k;const J=(SJ.lines||[])[i]||{},L=TL.lines[i];
  if(J.title){g.save();g.globalAlpha=ss(L.s,L.s+.4,t)*(1-ss(L.e-.4,L.e,t));g.font='700 64px CZ';g.textAlign='center';g.fillStyle='#fff';g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=18;g.letterSpacing='6px';g.fillText(J.title,540,300);g.restore();}
  CAPY=SJ.capy||1240;if(t<END)caption(t);
  if(t>=END){const u=t-END,a=ss(0,.5,u);g.save();g.fillStyle=`rgba(8,8,8,${.82*a})`;g.fillRect(0,0,W,H);g.globalAlpha=a;g.textAlign='center';g.fillStyle='#f5f3ee';g.strokeStyle='#f5f3ee';g.lineWidth=10;
    g.beginPath();g.moveTo(540,560);g.lineTo(540,690);g.moveTo(500,600);g.lineTo(580,600);g.stroke();g.font='700 150px CZ';g.fillText('CHOSEN',540,850);g.fillRect(250,880,580,4);g.font='700 44px CZ';g.fillText(SJ.ref||'',540,960);
    g.font='800 46px MS';g.fillStyle='#ffd54a';g.fillText('FOLLOW FOR A BIBLE STORY EVERY DAY',540,1070);g.font='600 44px HG';g.fillStyle='#ddd';g.fillText('Chosen clothing · link in bio',540,1150);g.restore();}}
{const _r=window.render;window.render=function(t){if(SJ&&SJ.bg){window.__T=t;return flowRender(t);}return _r(t);};}

// ---------- ANIME ACTION look (Michael 2026-11-29 reference: night palette, glowing auras, embers, gray bystanders,
// sweat drops, dutch-angle close-ups, speed lines on impacts). Only for "style":"anime". Cast flags: "hero":1 keeps full colour,
// "aura":"evil"|"holy" adds a glow; everyone else is drawn in grays.
{const _fx=figX;const GR=h=>{let c=String(h).replace('#','');if(c.length===3)c=c.split('').map(x=>x+x).join('');const n=parseInt(c,16);if(isNaN(n))return h;
  const v=Math.round(((n>>16&255)*.3+(n>>8&255)*.59+(n&255)*.11)*.85+20).toString(16).padStart(2,'0');return '#'+v+v+v;};
  figX=function(x,y,s,o,t){const ST=S();if(!ST||!ST.anime)return _fx(x,y,s,o,t);
    if(o.gray){o={...o};for(const k of['robe','mantle','sash','skin','hairCol','beardCol','clothCol','hoodCol','band','hoodie'])if(o[k])o[k]=GR(o[k]);if(!o.skin)o.skin=GR('#d9a27a');}
    if(o.aura){const ev=o.aura==='evil',col=ev?'rgba(176,70,255,':'rgba(255,214,90,';
      g.save();g.translate(x,y);g.scale(s,s);g.globalCompositeOperation='lighter';
      const gl=g.createRadialGradient(0,-560,60,0,-560,640);gl.addColorStop(0,col+'.28)');gl.addColorStop(1,col+'0)');g.fillStyle=gl;g.fillRect(-700,-1250,1400,1300);

      g.restore();for(const bl of[60,22]){g.save();const m=g.getTransform();g.setTransform(m.a,m.b,m.c,m.d,m.e+20000,m.f);g.shadowOffsetX=-20000;g.shadowColor=col+'1)';g.shadowBlur=bl+12*Math.sin(t*9);_fx(x,y,s,o,t);g.restore();}_fx(x,y,s,o,t);}
    else _fx(x,y,s,o,t);
    if(o.sweat&&!o.lie){const dx=x+(o.look>=0?112:-112)*s,dy=y-(818+Math.abs(Math.sin(t*2))*10)*s,r=15*s;g.save();g.fillStyle='#bfe6ff';g.strokeStyle=ST.line;g.lineWidth=5*s;
      g.beginPath();g.moveTo(dx,dy-r*2.4);g.quadraticCurveTo(dx+r*1.2,dy-r*.2,dx,dy+r);g.quadraticCurveTo(dx-r*1.2,dy-r*.2,dx,dy-r*2.4);g.fill();g.stroke();g.restore();}};}
{const _v=vignette;vignette=function(a){_v(a);const ST=S(),T=window.__T;if(!ST||!ST.anime||T==null)return;g.save();g.setTransform(1,0,0,1,0,0);
  g.globalCompositeOperation='lighter';
  for(let i=0;i<46;i++){const sp=60+(i%7)*25,x=((i*263.7)%W)+Math.sin(T*1.3+i)*40,y=H+100-((T*sp+i*131)%(H+250)),r=2.5+(i%4)*1.6,fl=.55+.45*Math.sin(T*7+i*2.3);
    g.fillStyle=`rgba(255,${120+(i%3)*40},40,${.75*fl})`;g.shadowColor='rgba(255,140,40,1)';g.shadowBlur=14;g.beginPath();g.arc(x,y,r,0,7);g.fill();}
  g.globalCompositeOperation='source-over';g.shadowBlur=0;
  const k=hitK(T);if(k>.12){g.strokeStyle=`rgba(255,255,255,${Math.min(.75,k)})`;g.lineCap='round';for(let i=0;i<70;i++){const an=i*2.399+Math.floor(T*12)*.37,r0=330+(i*53%220);
    g.lineWidth=2+(i%4)*2;g.beginPath();g.moveTo(W/2+Math.cos(an)*r0,H*.45+Math.sin(an)*r0);g.lineTo(W/2+Math.cos(an)*1500,H*.45+Math.sin(an)*1500);g.stroke();}}
  g.restore();};}

// ---------- REALISM pass for the anime_* styles (Michael 2026-11-30: "make the videos look more realistic"):
// depth-of-field blur on the scenery, contact shadows under feet, warm key light from the top-left with cool shadow
// side, bloom on bright areas, fine film grain. Cartoon drawing stays; the lighting is what reads as "real".
{const _sc=scene;scene=function(name,t,L){const ST=S();if(!ST||!ST.anime)return _sc(name,t,L);g.save();g.filter='blur(2.2px) saturate(1.08)';_sc(name,t,L);g.restore();};
 const _f2=figX;figX=function(x,y,s,o,t){const ST=S();if(ST&&ST.anime&&!o.lie&&!o.angel){g.save();const sh=g.createRadialGradient(x,y+6*s,10*s,x,y+6*s,190*s);
   sh.addColorStop(0,'rgba(0,0,10,.45)');sh.addColorStop(1,'rgba(0,0,10,0)');g.fillStyle=sh;g.beginPath();g.ellipse(x,y+6*s,190*s,38*s,0,0,7);g.fill();g.restore();}
   return _f2(x,y,s,o,t);};
 const GN=document.createElement('canvas');GN.width=256;GN.height=256;{const q=GN.getContext('2d'),im=q.createImageData(256,256);
   for(let i=0;i<im.data.length;i+=4){const v=Math.random()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255;}q.putImageData(im,0,0);}
 const _v2=vignette;vignette=function(a){const ST=S(),T=window.__T;if(ST&&ST.anime&&T!=null){g.save();g.setTransform(1,0,0,1,0,0);
   // bloom
   g.globalCompositeOperation='screen';g.globalAlpha=.22;g.filter='blur(22px) brightness(1.15)';g.drawImage(g.canvas,0,0);g.filter='none';
   // key light top-left, cool shadow bottom-right
   g.globalAlpha=1;g.globalCompositeOperation='soft-light';const kl=g.createLinearGradient(0,0,W,H);kl.addColorStop(0,'rgba(255,236,200,.55)');kl.addColorStop(.55,'rgba(128,128,128,0)');kl.addColorStop(1,'rgba(20,30,80,.55)');g.fillStyle=kl;g.fillRect(0,0,W,H);
   // film grain
   g.globalCompositeOperation='overlay';g.globalAlpha=.07;const ox=(T*997|0)%256,oy=(T*571|0)%256;g.translate(-ox,-oy);g.fillStyle=g.createPattern(GN,'repeat');g.fillRect(0,0,W+256,H+256);
   g.restore();}
   _v2(a);};}
