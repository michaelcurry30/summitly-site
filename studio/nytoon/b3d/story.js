// CHOSEN 3D STORY ENGINE (Michael 2026-11-30: "I want the videos like this on all channels").
// One script JSON drives everything: sets, realistic human cast (Xbot mocap bodies + Bible clothing + human faces),
// animations, camera shots, effects. Script format: see studio/BIBLE.md "3D VIDEOS".
export const needs=['Xbot'];
const CAST={
 JESUS:{robe:'#f2eee4',mantle:'#2f5b9a',beard:1,longHair:1,hair:'#3a2618',skin:'#c08055',sash:'#c9a24a'},
 DAVID:{robe:'#c9a46a',hair:'#5a3418',skin:'#d09a6c',s:.92},GOLIATH:{robe:'#5b4a3a',mantle:'#3a3028',helmet:1,beard:1,spear:1,skin:'#a86d48',s:1.45},
 MOSES:{robe:'#b89a72',mantle:'#7a2e2a',beard:1,hair:'#d8d2c8',wrap:'#e6dcc6',band:'#7a2e2a',skin:'#b07650'},
 NOAH:{robe:'#a68a64',mantle:'#55613d',beard:1,hair:'#cfc8bd',skin:'#b98058'},ABRAHAM:{robe:'#9c7f5c',mantle:'#5a3f66',beard:1,hair:'#d6d0c6',wrap:'#e3d9c3',band:'#5a3f66',skin:'#b07650'},
 PETER:{robe:'#8a7356',mantle:'#3f5f7a',beard:1,hair:'#4a3020',skin:'#b98058'},PAUL:{robe:'#9a8466',mantle:'#6b2f2f',beard:1,hair:'#2b1d14',skin:'#c08a60'},
 JOHN:{robe:'#b9a27e',mantle:'#2f6a5a',hair:'#3a2618',skin:'#c98d63'},DISCIPLE:{robe:'#a08868',mantle:'#5c6b4a',beard:1,skin:'#b07650'},
 MARY:{woman:1,wrap:'#2f5b9a',robe:'#e9e2d2',skin:'#c98d63'},MARTHA:{woman:1,wrap:'#8a5a2a',robe:'#d9c7a0',skin:'#b98058'},WOMAN:{woman:1,wrap:'#8a4a5a',robe:'#d8c4a2',skin:'#c58a62'},
 RAHAB:{woman:1,wrap:'#b8324a',robe:'#e6c9a0',mantle:'#9b2a3c',skin:'#c58a62'},ESTHER:{woman:1,wrap:'#6a2f8a',robe:'#e8d6f0',mantle:'#c9a24a',skin:'#c98d63'},
 RUTH:{woman:1,wrap:'#a86a2a',robe:'#e0c8a0',skin:'#c08a60'},HANNAH:{woman:1,wrap:'#4a6a8a',robe:'#d6cbb6',skin:'#b98058'},GIRL:{woman:1,robe:'#efe3cf',hair:'#3a2618',skin:'#c98d63',s:.72},
 BOY:{robe:'#d0b88a',hair:'#3a2618',skin:'#c98d63',s:.72},LAZARUS:{robe:'#f4f1ea',wrap:'#f4f1ea',beard:1,skin:'#c9a07c'},
 DANIEL:{robe:'#7a5a8a',mantle:'#c9a24a',beard:1,skin:'#b07650'},JONAH:{robe:'#8c7a5a',beard:1,hair:'#3a2618',skin:'#b98058'},ELIJAH:{robe:'#7a5a3a',mantle:'#4a3a2a',beard:1,hair:'#bfb6aa',skin:'#a86d48'},
 SAMSON:{robe:'#9a6a3a',beard:1,hair:'#2b1d14',skin:'#a86d48',s:1.05},JOSEPH:{robe:'#d24a3a',mantle:'#e0b23a',hair:'#2b1d14',skin:'#c08a60'},
 KING:{robe:'#7a2e5a',mantle:'#c9a24a',beard:1,wrap:'#c9a24a',band:'#7a2e5a',skin:'#c08a60'},PHARAOH:{robe:'#efe7d4',mantle:'#2a5aa8',wrap:'#e0b23a',band:'#2a5aa8',skin:'#a8704a'},
 SOLDIER:{robe:'#8a6a48',mantle:'#6a3f2a',helmet:1,spear:1,beard:1,skin:'#b07650'},PRIEST:{robe:'#f1ece0',wrap:'#efe6d2',band:'#2f5aa8',beard:1,skin:'#c98d63'},
 PHARISEE:{robe:'#3a3a5a',mantle:'#c9b48a',wrap:'#3a3a5a',band:'#c9b48a',beard:1,skin:'#b98058'},SHEPHERD:{robe:'#a89070',wrap:'#d9cfb8',band:'#7a3b22',beard:1,skin:'#a86d48'},
 MAN:{robe:'#a89070',beard:1,skin:'#b07650'},MAN2:{robe:'#7d8a6a',wrap:'#d9cfb8',band:'#5b4a6e',skin:'#c98d63'},ELDER:{robe:'#8e7e6a',mantle:'#5a4a3a',beard:1,hair:'#cfc8bd',skin:'#b98058'},
 ANGEL:{robe:'#ffffff',mantle:'#f4e7b0',hair:'#e6c68a',skin:'#e8c4a0',glow:1},CROWD:null};
const CROWDC=['MAN','MAN2','WOMAN','ELDER','SHEPHERD','DISCIPLE'];
export function build(C,TL,SJ){const {THREE,scene,cam,mesh,M,human,sky,V,ss,cl,rnd}=C;
  const lines=SJ.lines,L=TL.lines,S=i=>L[i].s,E=i=>L[i].e;
  const wordT=(i,w)=>{if(!w)return null;const x=(L[i].words||[]).find(q=>q.w.toLowerCase().replace(/[^a-z]/g,'').startsWith(w.toLowerCase()));return x?x.s:null;};
  // ---------- lighting ----------
  const hemi=new THREE.HemisphereLight('#cfe8ff','#c49a62',1.15);scene.add(hemi);
  const sun=new THREE.DirectionalLight('#fff1d6',2.6);sun.position.set(9,16,10);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);
  Object.assign(sun.shadow.camera,{left:-16,right:16,top:16,bottom:-16,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;scene.add(sun);scene.add(sun.target);
  sky('#4c9be8','#dff1ff');const skyM=scene.children[scene.children.length-1];
  // ---------- sets (each built once, shown when a line uses it) ----------
  const SETS={};const G=()=>{const g=new THREE.Group();scene.add(g);g.visible=false;return g;};
  const ad=(g,geo,mat,p,rot)=>{const m=mesh(geo,mat,p,g);if(rot)m.rotation.set(...rot);return m;};
  const sand=M('#d9b57c',{r:.95}),grass=M('#8aa05a',{r:.95}),rock=M('#9c8a72',{r:1}),plaster=M('#e6d4ae',{r:.95}),wood=M('#7a5434',{r:.8}),stoneM=M('#cfc4b0',{r:.9}),dark=M('#2a2420',{r:1});
  function floor(g,mat,size=120){const f=ad(g,new THREE.PlaneGeometry(size,size),mat,[0,0,0],[-Math.PI/2,0,0]);f.castShadow=false;return f;}
  function palm(g,x,z){ad(g,new THREE.CylinderGeometry(.09,.14,3.4,8),M('#8a6a42'),[x,1.7,z]);for(let i=0;i<7;i++){const l=ad(g,new THREE.ConeGeometry(.28,1.9,4),M('#4f8a3a'),[x,3.4,z]);l.rotation.set(Math.PI/2.4,i*.9,0);l.translateY(.9);}}
  function olive(g,x,z){ad(g,new THREE.CylinderGeometry(.12,.18,1.6,8),M('#6a5236'),[x,.8,z]);for(let i=0;i<4;i++)ad(g,new THREE.SphereGeometry(.7+rnd()*.3,10,8),M('#6f8a4a',{r:1}),[x+(rnd()-.5)*.9,1.9+rnd()*.5,z+(rnd()-.5)*.9]);}
  function rocks(g,n,spread,z0){for(let i=0;i<n;i++){const r=.15+rnd()*.5;const k=ad(g,new THREE.DodecahedronGeometry(r,0),rock,[(rnd()-.5)*spread,r*.35,z0+(rnd()-.5)*spread*.6]);k.rotation.set(rnd()*3,rnd()*3,0);}}
  function house(g,x,z,w=3,h=2.6,d=3,c='#e2cfa6'){const m=M(c,{r:.95});ad(g,new THREE.BoxGeometry(w,h,d),m,[x,h/2,z]);ad(g,new THREE.BoxGeometry(w+.2,.15,d+.2),M('#b9a27a'),[x,h+.07,z]);ad(g,new THREE.BoxGeometry(.7,1.4,.05),dark,[x,.7,z+d/2+.01]);ad(g,new THREE.BoxGeometry(.5,.45,.05),dark,[x+w*.28,h*.68,z+d/2+.01]);}
  const water=[];function sea(g,z0=-2,dark_=false){const geo=new THREE.PlaneGeometry(160,120,80,60);const w=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:dark_?'#24485e':'#2f86b8',roughness:.25,metalness:.1}));
    w.rotation.x=-Math.PI/2;w.position.set(0,.05,z0-60);w.receiveShadow=true;g.add(w);water.push(w);return w;}
  function boat(g,x,z,s=1){const b=new THREE.Group();b.position.set(x,0,z);b.scale.setScalar(s);g.add(b);const hull=new THREE.Mesh(new THREE.CylinderGeometry(1.3,.9,1,24,1,false,0,Math.PI),wood);hull.rotation.set(0,0,Math.PI);hull.scale.set(2.6,1,1);hull.position.y=.5;hull.castShadow=true;b.add(hull);
    const deck=new THREE.Mesh(new THREE.BoxGeometry(6.4,.08,2.2),M('#9a7048'));deck.position.y=.55;deck.receiveShadow=true;b.add(deck);const mast=new THREE.Mesh(new THREE.CylinderGeometry(.06,.07,4.5,8),wood);mast.position.set(.3,2.8,0);b.add(mast);
    const sail=new THREE.Mesh(new THREE.PlaneGeometry(2.6,2.6),M('#e8dcc0',{x:{side:THREE.DoubleSide}}));sail.position.set(.3,3.2,.05);b.add(sail);return b;}
  const B={
   desert(){const g=G();floor(g,sand);for(let i=0;i<8;i++){const d=ad(g,new THREE.SphereGeometry(6+rnd()*6,16,10),sand,[(rnd()-.5)*80,-4,-25-rnd()*30]);d.scale.y=.35;}
     for(let i=0;i<5;i++)ad(g,new THREE.ConeGeometry(10+rnd()*8,8+rnd()*6,6),M('#b79a7a',{r:1}),[(rnd()-.5)*110,3,-70-rnd()*20]);rocks(g,30,40,-4);for(let i=0;i<4;i++)palm(g,(rnd()-.5)*30,-8-rnd()*10);return g;},
   hills(){const g=G();floor(g,grass);for(let i=0;i<9;i++){const h=ad(g,new THREE.SphereGeometry(8+rnd()*7,18,10),M(['#8aa05a','#9cab62','#7e9452'][i%3],{r:1}),[(rnd()-.5)*90,-5,-22-rnd()*30]);h.scale.y=.45;}
     rocks(g,24,36,-3);for(let i=0;i<6;i++)olive(g,(rnd()-.5)*30,-6-rnd()*14);return g;},
   field(){const g=B.hills();for(let i=0;i<120;i++){const w=ad(g,new THREE.ConeGeometry(.05,.6,4),M('#d9b85a',{r:1}),[(rnd()-.5)*16,.3,-1-rnd()*10]);}return g;},
   town(){const g=G();floor(g,M('#cdb489',{r:.95}));const pal=['#e2cfa6','#d9c095','#e8d8b8','#cfb68a'];
     for(let i=0;i<9;i++)house(g,-12+i*3.2,-6-(i%2)*2.2,2.8,2.2+(i%3)*.6,2.6,pal[i%4]);for(let i=0;i<6;i++)house(g,-9+i*3.6,-12,3,3,3,pal[(i+1)%4]);
     ad(g,new THREE.CylinderGeometry(.55,.6,.8,20),stoneM,[3,.4,-2]);palm(g,-5,-3);palm(g,6,-4);rocks(g,10,20,0);return g;},
   house(){const g=G();floor(g,M('#8a6440',{r:.8}),20);ad(g,new THREE.BoxGeometry(10,4,.2),plaster,[0,2,-3.2]);ad(g,new THREE.BoxGeometry(.2,4,8),plaster,[-5,2,.5]);ad(g,new THREE.BoxGeometry(.2,4,8),plaster,[5,2,.5]);
     ad(g,new THREE.BoxGeometry(1.1,.9,.25),M('#bfe3ff'),[1.8,2.2,-3.1]);ad(g,new THREE.BoxGeometry(2.2,.08,1),wood,[-1.6,.75,-1.6]);for(const x of[-2.5,-.7])ad(g,new THREE.BoxGeometry(.08,.75,.8),wood,[x,.375,-1.6]);
     for(let i=0;i<4;i++)ad(g,new THREE.SphereGeometry(.25,12,10),M('#b8683a'),[3.6+(i%2)*.5,.25,-2.6+(i>>1)*.5]);const lp=new THREE.PointLight('#ffc070',3,7);lp.position.set(-1.6,1.4,-1.6);g.add(lp);return g;},
   sea(){const g=G();floor(g,sand);sea(g,-1);boat(g,-3,-9,.9);rocks(g,12,20,1);palm(g,6,1);return g;},
   boat(){const g=G();sea(g,40,true);const b=boat(g,0,0,1.15);g.userData.boat=b;return g;},
   temple(){const g=G();floor(g,M('#e8dcc4',{r:.6}),60);for(const x of[-4,4])for(let z=-14;z<=2;z+=3.2){ad(g,new THREE.CylinderGeometry(.35,.4,6,20),stoneM,[x,3,z]);ad(g,new THREE.BoxGeometry(1,.3,1),stoneM,[x,6.1,z]);}
     ad(g,new THREE.BoxGeometry(10,.5,18),stoneM,[0,6.4,-6]);for(let i=0;i<4;i++)ad(g,new THREE.BoxGeometry(6,.2,.6),stoneM,[0,.1+i*.2,-14.5-i*.6]);
     const gold=M('#d9b040',{m:.7,r:.3});ad(g,new THREE.CylinderGeometry(.05,.12,1.6,10),gold,[0,.8,-12]);for(let i=-3;i<=3;i++)ad(g,new THREE.SphereGeometry(.07,8,6),gold,[i*.18,1.6+(3-Math.abs(i))*.08,-12]);return g;},
   palace(){const g=B.temple();ad(g,new THREE.BoxGeometry(2.2,.03,16),M('#9a1f2a',{r:.9}),[0,.02,-6]);const gold=M('#d9b040',{m:.7,r:.3});
     ad(g,new THREE.BoxGeometry(1.4,.6,1),gold,[0,1.0,-13]);ad(g,new THREE.BoxGeometry(1.4,1.8,.2),gold,[0,1.6,-13.5]);for(const x of[-3,3])ad(g,new THREE.PlaneGeometry(1,3),M('#7a2e5a',{x:{side:THREE.DoubleSide}}),[x,4,-14.9]);return g;},
   cave(){const g=G();floor(g,M('#6a5a4a',{r:1}));for(let i=0;i<40;i++){const r=1+rnd()*2.4;const a=-Math.PI*.9+rnd()*Math.PI*.8;ad(g,new THREE.DodecahedronGeometry(r,0),M('#5a4c40',{r:1}),[Math.cos(a)*7,r*.6+rnd()*3,Math.sin(a)*7-3]);}
     const st=ad(g,new THREE.CylinderGeometry(1.2,1.2,.35,28),M('#8a7a66'),[2.6,1.2,-4.2],[Math.PI/2,0,0]);g.userData.stone=st;ad(g,new THREE.CircleGeometry(1.05,28),dark,[1.2,1.15,-4.6]);
     const tl=new THREE.PointLight('#ff9a40',4,9);tl.position.set(-2,2,-2);g.add(tl);g.userData.dim=.45;return g;},
   mountain(){const g=G();floor(g,rock);ad(g,new THREE.ConeGeometry(16,26,9),M('#8a7a62',{r:1}),[0,10,-30]);for(let i=0;i<4;i++)ad(g,new THREE.ConeGeometry(9,14,7),M('#9a8a70',{r:1}),[(i-1.5)*16,5,-40]);rocks(g,30,30,-3);return g;},
   river(){const g=B.hills();const w=sea(g,-3);w.scale.set(1,.12,1);w.position.set(0,.06,-5);for(let i=0;i<60;i++)ad(g,new THREE.ConeGeometry(.04,1.2,4),M('#6f8a4a'),[(rnd()-.5)*30,.6,-2.5-rnd()*.6]);return g;},
   prison(){const g=G();floor(g,M('#5a5248',{r:1}),20);ad(g,new THREE.BoxGeometry(8,4,.4),M('#6a6258',{r:1}),[0,2,-3]);for(const x of[-4,4])ad(g,new THREE.BoxGeometry(.4,4,8),M('#6a6258',{r:1}),[x,2,1]);
     for(let i=-6;i<=6;i++)ad(g,new THREE.CylinderGeometry(.03,.03,3,6),M('#3a3a3a',{m:.6}),[i*.3,1.5,2.8]);const lp=new THREE.PointLight('#ffb060',2.5,6);lp.position.set(0,3,-2);g.add(lp);g.userData.dim=.5;return g;},
  };
  // ---------- cast ----------
  const people={};function getP(c){if(people[c])return people[c];let base=CAST[c.replace(/\d+$/,'')];if(base===undefined)base=CAST.MAN;if(base===null)base=CAST[CROWDC[Object.keys(people).length%CROWDC.length]];
    const H=human({...base});H.base=base;if(base.glow){const l=new THREE.PointLight('#fff2c0',3,4);l.position.set(0,1.7,.6);H.m.add(l);}people[c]=H;return H;}
  lines.forEach(l=>(l.cast||[]).forEach(c=>getP(c.c)));const setNames=[...new Set(lines.map(l=>l.set||'desert'))];setNames.forEach(n=>{SETS[n]=(B[n]||B.desert)();});
  // ---------- effects ----------
  const rays=new THREE.Mesh(new THREE.ConeGeometry(2.2,14,32,1,true),new THREE.MeshBasicMaterial({color:'#fff3c4',transparent:true,opacity:.0,depthWrite:false,side:THREE.DoubleSide}));scene.add(rays);
  const stone=new THREE.Mesh(new THREE.SphereGeometry(.06,10,8),M('#8a8070'));stone.castShadow=true;scene.add(stone);
  const rain=new THREE.Points(new THREE.BufferGeometry().setAttribute('position',new THREE.Float32BufferAttribute(Array.from({length:3000*3},()=>(rnd()-.5)*40),3)),new THREE.PointsMaterial({color:'#cfe0ff',size:.05,transparent:true,opacity:.6}));scene.add(rain);
  const flash=document.createElement('div');Object.assign(flash.style,{position:'absolute',inset:0,background:'#fff',opacity:0,pointerEvents:'none'});document.body.appendChild(flash);
  // ---------- per-frame ----------
  const _p=new THREE.Vector3();function headPos(H){H.head.getWorldPosition(_p);return _p.clone();}
  function armUp(H,side,k,fwd=0){const a=H.m.getObjectByName('mixamorig'+side+'Arm'),f=H.m.getObjectByName('mixamorig'+side+'ForeArm');a.rotation.x+=2.4*k-fwd;f.rotation.x+=.3*k;}
  return{frame(t){
    let li=0;for(let i=0;i<L.length;i++)if(t>=S(i)-.15)li=i;const J=lines[li]||{},u=ss(S(li),E(li),t),lt=t-S(li);
    for(const n in SETS)SETS[n].visible=n===(J.set||'desert');const set=SETS[J.set||'desert'];
    const night=!!J.night||J.set==='boat'&&(J.fx||[]).includes('storm');const dim=(set.userData.dim||1)*(night?.35:1);
    sun.intensity=2.6*dim;hemi.intensity=1.15*(night?.45:dim);skyM.material.color=new THREE.Color(night?'#1b2848':'#ffffff');scene.fog=new THREE.Fog(night?'#1b2848':'#d7ecff',25,130);
    // water waves
    for(const w of water){const p=w.geometry.attributes.position;const k=(J.fx||[]).includes('storm')?.45:.08;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);p.setZ(i,Math.sin(x*.5+t*1.6)*k+Math.cos(y*.4+t*1.2)*k*.8);}p.needsUpdate=true;w.geometry.computeVertexNormals();}
    if(set.userData.boat){const b=set.userData.boat,k=(J.fx||[]).includes('storm')?1:.25;b.rotation.z=Math.sin(t*1.3)*.12*k;b.rotation.x=Math.sin(t*.9)*.06*k;b.position.y=Math.sin(t*1.7)*.25*k;}
    // cast
    for(const n in people)people[n].m.visible=false;const cs=J.cast||[];
    cs.forEach((c,i)=>{const H=getP(c.c);H.m.visible=true;const x=(c.x??(i-(cs.length-1)/2)*1.3)+(c.dx||0)*u,z=(c.z??0)+(c.dz||0)*u;let y=c.y||0;
      if(set.userData.boat)y+=.6+set.userData.boat.position.y;H.m.position.set(x,y,z);
      let ry=c.ry!=null?c.ry*Math.PI/180:0;if(c.face){const o=cs.find(q=>q.c===c.face);if(o)ry=Math.atan2((o.x??0)-x,(o.z??0)-z);}if(c.dx||c.dz)ry=Math.atan2(c.dx||0,c.dz||0);H.m.rotation.set(0,ry,0);
      let an=c.anim||(c.dx||c.dz?'walk':'idle');const at=wordT(li,c.at);if(at!=null&&t<at)an=c.pre||'idle';
      const clip={walk:'walk',run:'run',idle:'idle',nod:'agree',agree:'agree',no:'headShake',sad:'sad_pose',fear:'sad_pose',sneak:'sneak_pose',cheer:'idle',point:'idle',pray:'sad_pose',fall:'idle',talk:'idle'}[an]||'idle';
      H.play(clip,t+i*.37);
      if(an==='cheer'){const k=ss(at??S(li),(at??S(li))+.3,t);armUp(H,'Left',k*(1+Math.sin(t*9)*.05));armUp(H,'Right',k);}
      if(an==='point'){const k=ss(at??S(li),(at??S(li))+.3,t);armUp(H,'Right',k*.62);}
      if(an==='fall'){const k=ss(at??S(li),(at??S(li))+.45,t);H.m.rotation.x=-k*1.45;H.m.position.y+=k*.12;}
      H.m.updateMatrixWorld(true);
      // talking: mouth + small head nods while the line is spoken by this character
      const talking=c.speak&&t>S(li)&&t<E(li);if(H.mouth)H.mouth.scale.y=talking?1+Math.abs(Math.sin(t*15+i))*4:1;if(talking)H.head.rotation.x=Math.sin(t*5.5)*.05;else H.head.rotation.x=0;
    });
    // effects
    const fx=J.fx||[];const hit=wordT(li,J.hit)??(S(li)+E(li))/2;
    rays.material.opacity=fx.includes('glow')?.22*ss(S(li),S(li)+.5,t):0;if(fx.includes('glow')&&cs.length){const H=getP((cs.find(c=>c.speak)||cs[0]).c);rays.position.set(H.m.position.x,7,H.m.position.z);}
    stone.visible=false;if(fx.includes('stone')){const a=cs[0]&&getP(cs[0].c),b=cs[1]&&getP(cs[1].c);if(a&&b){const k=cl((t-hit+.5)/.5);if(k>0&&k<1){stone.visible=true;const pa=headPos(a),pb=headPos(b);stone.position.lerpVectors(pa,pb,k);stone.position.y+=Math.sin(k*Math.PI)*.6;}}}
    rain.visible=fx.includes('storm')||fx.includes('rain');if(rain.visible){const p=rain.geometry.attributes.position;for(let i=0;i<p.count;i++){let y=p.getY(i)-(t*14%40);p.setY(i,((y%20)+20)%20);}p.needsUpdate=true;rain.position.set(cam.position.x,0,cam.position.z);}
    let fl=0;if(fx.includes('flash'))fl=Math.max(0,1-Math.abs(t-hit)*4)*.8;if(fx.includes('storm'))fl=Math.max(fl,(Math.sin(t*2.3)>.97?.6:0));flash.style.opacity=fl;
    if(set.userData.stone&&fx.includes('roll')){set.userData.stone.position.x=2.6+ss(hit-.3,hit+1,t)*1.6;set.userData.stone.rotation.y=ss(hit-.3,hit+1,t)*2;}
    // ---------- camera ----------
    const shotT=(J.shot||(['wide','medium','close','medium'][li%4]));const tgt=J.on?cs.find(c=>c.c===J.on):(cs.find(c=>c.speak)||cs[0]);
    let cx=0,cz=0,minx=0,maxx=0;if(cs.length){const xs=cs.map((c,i)=>getP(c.c).m.position.x);minx=Math.min(...xs);maxx=Math.max(...xs);cx=(minx+maxx)/2;cz=cs.reduce((a,c)=>a+getP(c.c).m.position.z,0)/cs.length;}
    let fp=new THREE.Vector3(cx,1.3,cz);if(tgt){const H=getP(tgt.c);fp=headPos(H);}
    const side=(li%2?1:-1)*(J.angle??22)*Math.PI/180;let dist,h,look=fp.clone();
    if(shotT==='close'){dist=1.35;h=fp.y+.02;look.y-=.06;}else if(shotT==='medium'){dist=2.8;h=fp.y-.1;look.y-=.35;}
    else if(shotT==='low'){dist=3.2;h=.55;look.y-=.2;}else if(shotT==='high'){dist=6;h=fp.y+4.5;look.y-=.8;}
    else if(shotT==='aerial'){dist=14;h=12;look.set(cx,0,cz);}else{dist=Math.max(6,(maxx-minx)*1.25+5);h=2.6;look.set(cx,1.2,cz);}
    dist*=1.06-.08*u;
    let facing=0;if(tgt){facing=getP(tgt.c).m.rotation.y;}if(shotT==='wide'||shotT==='aerial')facing=0;
    const az=facing+side;cam.position.set(look.x+Math.sin(az)*dist,h,look.z+Math.cos(az)*dist);
    let shake=0;if(fx.includes('shake'))shake=.1*Math.exp(-Math.max(0,t-hit)*2)*(t>hit?1:0);if(fx.includes('storm'))shake=Math.max(shake,.03);
    cam.position.x+=Math.sin(t*61)*shake;cam.position.y+=Math.sin(t*47)*shake;cam.lookAt(look);
  }};}
