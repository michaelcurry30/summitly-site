// "You live in Jericho" (Joshua 2 & 6) - realistic human bodies with motion-captured movement, voice 2 (Adam) narrating
export const needs=['Xbot'];
export function build(C,TL){const {THREE,scene,cam,mesh,M,human,brickWall,collapse,sky,lights,ground,shot,V,ss}=C;
  scene.fog=new THREE.Fog('#d7ecff',30,140);sky('#4c9be8','#dff1ff');lights();ground();
  const L=TL.lines,S=i=>L[i].s,E=i=>L[i].e;const word=(i,w)=>{const x=(L[i].words||[]).find(q=>q.w.toLowerCase().startsWith(w));return x?x.s:(S(i)+E(i))/2;};
  const rows=16,WH=rows*.22;
  const wA=brickWall({x0:-16,x1:3.2,z:0,h:WH,rows}),wB=brickWall({x0:3.2,x1:6.3,z:0,h:WH,rows}),wC=brickWall({x0:6.3,x1:18,z:0,h:WH,rows});wB.keep=true;
  const hx=4.75,hy=WH,pl=M('#ead8b2',{r:.95});
  const fw=(w,h,x,y)=>mesh(new THREE.BoxGeometry(w,h,.14),pl,[x,y,.55]);
  fw(1.1,2.3,hx-1.0,hy+1.15);fw(1.1,2.3,hx+1.0,hy+1.15);fw(.9,.85,hx,hy+.42);fw(.9,.75,hx,hy+1.93);
  mesh(new THREE.BoxGeometry(3.1,2.3,.14),pl,[hx,hy+1.15,-.95]);for(const sx of[-1,1])mesh(new THREE.BoxGeometry(.14,2.3,1.6),pl,[hx+sx*1.5,hy+1.15,-.2]);
  mesh(new THREE.BoxGeometry(3.3,.16,1.9),M('#c9b48c'),[hx,hy+2.36,-.2]);mesh(new THREE.BoxGeometry(3.0,.05,1.5),M('#7a6448'),[hx,hy+.02,-.2]);
  for(const [w,h,x,y] of[[1.0,.08,hx,hy+.83],[1.0,.08,hx,hy+1.57],[.08,.8,hx-.47,hy+1.2],[.08,.8,hx+.47,hy+1.2]])mesh(new THREE.BoxGeometry(w,h,.18),M('#7a4e2c'),[x,y,.6]);
  const inl=new THREE.PointLight('#ffcf8a',2.2,4);inl.position.set(hx,hy+1.6,-.3);scene.add(inl);
  const cord=mesh(new THREE.CylinderGeometry(.03,.03,2.6,8),M('#d0141c',{r:.5}),[0,-1.3,0]);const cp=new THREE.Group();cp.position.set(hx+.2,hy+.86,.66);cp.add(cord);scene.add(cp);
  const SKN=['#b07650','#c98d63','#a86d48','#d9a47c'];
  const rahab=human({woman:1,wrap:'#b8324a',robe:'#e6c9a0',mantle:'#9b2a3c',skin:'#c58a62'});
  const you=human({robe:'#6d8fb0',hair:'#3a2618',skin:'#c98d63',sash:'#3d4f66'});
  const march=[];for(let i=0;i<12;i++){const pr=i<5;march.push(human(pr?{robe:'#f1ece0',wrap:'#efe6d2',band:'#2f5aa8',beard:1,horn:1,skin:SKN[i%4]}:
      {robe:['#8a6a48','#7d5a3c','#937155'][i%3],helmet:1,beard:i%2,spear:1,mantle:'#6a3f2a',skin:SKN[i%4]}));}
  const family=[0,1,2].map(i=>human({robe:['#c7b08a','#8e9f7a','#b9a48a'][i],wrap:i===1?'#7a6a8a':null,woman:i===1,beard:i===0,skin:SKN[i]}));
  const spies=[0,1].map(i=>human({robe:'#9a7b58',mantle:'#5b4a6e',beard:1,wrap:'#d9cfb8',band:'#5b4a6e',skin:SKN[i+1]}));
  const bone=(H,n)=>H.m.getObjectByName('mixamorig'+n);
  function cheer(H,t,k){for(const s of['Left','Right']){const a=bone(H,s+'Arm'),f=bone(H,s+'ForeArm');a.rotation.x+=2.4*k+Math.sin(t*9)*.12*k;f.rotation.x+=.3*k;}H.m.updateMatrixWorld(true);}
  return{frame(t){
    const shout=word(2,'shout');
    march.forEach((p,i)=>{let x=t<shout?-19+((t*1.4+i*1.25)%38):-19+((shout*1.4+i*1.25)%38);let ry=t<shout?Math.PI/2:Math.PI;
      if(t>=S(4)-.1){x=hx+(i%2?1:-1)*(4.5+i*.6);ry=i%2?-1.2:1.2;}
      p.m.position.set(x,0,5.2+(i%2)*.7);p.m.rotation.y=ry;p.play(t<shout?'walk':'idle',t+i*.37);if(t>=shout)cheer(p,t+i,ss(shout,shout+.35,t)*(t<S(4)-.1?1:0));});
    you.m.position.set(-3,WH,-.05);you.m.rotation.y=0;you.play(t>=S(3)-.2?'sad_pose':'idle',t);you.m.visible=t<E(3)+.2;
    collapse(wA,t,S(3));collapse(wC,t,S(3)+.1);
    const out=t>=S(5)-.05,u=t-S(5);
    if(!out){rahab.m.position.set(hx,hy,.2);rahab.m.rotation.y=0;rahab.play(t>S(3)&&t<S(4)?'sad_pose':'idle',t+.5);}
    else{rahab.m.position.set(hx-.3,0,2.2+u*1.05);rahab.m.rotation.y=0;rahab.play('walk',t);}
    cp.rotation.z=Math.sin(t*1.7)*.05;cp.rotation.x=Math.sin(t*1.1)*.04;
    family.forEach((p,i)=>{p.m.visible=out;p.m.position.set(hx+[.7,-1.0,1.2][i],0,1.5-i*.55+u*1.05);p.m.rotation.y=0;p.play('walk',t+i*.41);});
    spies.forEach((p,i)=>{p.m.visible=out;p.m.position.set(hx+(i?1.5:-1.7),0,3.0+u*1.05);p.m.rotation.y=0;p.play('walk',t+i*.6+.2);});
    if(t<E(0)+.1){const u=ss(0,E(0),t);shot(V(-10,7.8,15),V(-7.5,6.8,12.5),V(-1,2.4,2),V(-2,2.8,2.5),u);}
    else if(t<E(1)+.1){const u=ss(S(1),E(1),t);const mx=-19+((t*1.4+2*1.25)%38);shot(V(mx+4.2,1.5,8.8),V(mx+3.4,1.45,8.3),V(mx,1.55,5.4),V(mx-.3,1.55,5.4),u);}
    else if(t<E(2)+.1){const u=ss(S(2),E(2),t);const k=Math.exp(-Math.max(0,t-shout)*3)*(t>shout?.12:0);shot(V(1.5,2.6,13.5),V(.8,2.3,11.5),V(0,2.4,4),V(0,2.6,4),u,k,t);}
    else if(t<E(3)+.15){const u=ss(S(3),E(3)+.1,t);const k=.18*Math.exp(-(t-S(3))*1.2);shot(V(-1,6,20),V(0,5,17.5),V(0,1.8,0),V(1,1.6,0),u,k,t);}
    else if(t<E(4)+.1){const u=ss(S(4),E(4),t);shot(V(hx-1.4,2.4,11),V(hx+.1,hy+1.05,4.6),V(hx,hy,0),V(hx,hy+1.25,.4),u);}
    else{const u=ss(S(5),E(5)+.5,t);shot(V(hx+1.2,1.8,9.5),V(hx+.8,1.7,12.5),V(hx,1.3,3),V(hx-.1,1.3,7.5),u);}
  }};}
