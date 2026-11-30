// "You live in Jericho" - Joshua 2 & 6 (test episode for the 3D look)
export function build(C,TL){const {THREE,scene,cam,mesh,M,person,pose,brickWall,collapse,sky,lights,ground,shot,V,lerp,ss,cl}=C;
  scene.fog=new THREE.Fog('#d7ecff',30,140);sky('#4c9be8','#dff1ff');lights();ground();
  const L=TL.lines,S=i=>L[i].s,E=i=>L[i].e;const word=(i,w)=>{const x=(L[i].words||[]).find(q=>q.w.toLowerCase().startsWith(w));return x?x.s:(S(i)+E(i))/2;};
  const rows=16,WH=rows*.22;
  const wA=brickWall({x0:-16,x1:3.2,z:0,h:WH,rows}),wB=brickWall({x0:3.2,x1:6.3,z:0,h:WH,rows}),wC=brickWall({x0:6.3,x1:18,z:0,h:WH,rows});wB.keep=true;
  // Rahab's house built into the wall (Joshua 2:15), window with the scarlet cord (2:18)
  const hx=4.75,hy=WH,pl=M('#ead8b2',{r:.95});
  const fw=(w,h,x,y)=>mesh(new THREE.BoxGeometry(w,h,.14),pl,[x,y,.55]);
  fw(1.1,2.3,hx-1.0,hy+1.15);fw(1.1,2.3,hx+1.0,hy+1.15);fw(.9,.85,hx,hy+.42);fw(.9,.75,hx,hy+1.93);
  mesh(new THREE.BoxGeometry(3.1,2.3,.14),pl,[hx,hy+1.15,-.95]);for(const sx of[-1,1])mesh(new THREE.BoxGeometry(.14,2.3,1.6),pl,[hx+sx*1.5,hy+1.15,-.2]);
  mesh(new THREE.BoxGeometry(3.3,.16,1.9),M('#c9b48c'),[hx,hy+2.36,-.2]);mesh(new THREE.BoxGeometry(3.0,.05,1.5),M('#7a6448'),[hx,hy+.02,-.2]);
  for(const [w,h,x,y] of[[1.0,.08,hx,hy+.83],[1.0,.08,hx,hy+1.57],[.08,.8,hx-.47,hy+1.2],[.08,.8,hx+.47,hy+1.2]])mesh(new THREE.BoxGeometry(w,h,.18),M('#7a4e2c'),[x,y,.6]);
  const inl=new THREE.PointLight('#ffcf8a',2.2,4);inl.position.set(hx,hy+1.6,-.3);scene.add(inl);
  const cord=mesh(new THREE.CylinderGeometry(.03,.03,2.6,8),M('#d0141c',{r:.5}),[0,-1.3,0]);const cp=new THREE.Group();cp.position.set(hx+.2,hy+.86,.66);cp.add(cord);scene.add(cp);
  const rahab=person({woman:1,wrap:'#b8324a',robe:'#e6c9a0',mantle:'#9b2a3c',skin:'#c58a62'});
  // the citizen ("you") on top of the wall
  const you=person({robe:'#6d8fb0',hair:'#3a2618',skin:'#c98d63',sash:'#3d4f66'});you.position.set(-3,WH,-.05);
  // Israelite marchers: priests with rams' horns in front, then soldiers (Joshua 6:8-9)
  const march=[];for(let i=0;i<12;i++){const pr=i<5;const p=person(pr?{robe:'#f1ece0',wrap:'#efe6d2',band:'#2f5aa8',beard:1,horn:1,skin:['#b07650','#c98d63','#a86d48'][i%3]}:
      {robe:['#8a6a48','#7d5a3c','#937155'][i%3],helmet:1,beard:i%2,spear:1,mantle:'#6a3f2a',skin:['#b07650','#c98d63','#a86d48'][i%3]});march.push(p);}
  const family=[0,1,2,3].map(i=>person({robe:['#c7b08a','#8e9f7a','#b9a48a','#a08060'][i],wrap:i%2?'#7a6a8a':null,woman:i===1,beard:i===0,s:i===3?.75:1,skin:SKc(i)}));
  function SKc(i){return['#c98d63','#b07650','#d9a47c','#a86d48'][i]}
  const spies=[0,1].map(i=>person({robe:'#9a7b58',mantle:'#5b4a6e',beard:1,wrap:'#d9cfb8',band:'#5b4a6e'}));
  return{frame(t){
    const shout=word(2,'shout');
    // marchers: walk along the wall until the shout, then stop and cheer
    march.forEach((p,i)=>{let x=t<shout?-19+((t*1.4+i*1.25)%38):-19+((shout*1.4+i*1.25)%38);if(t>=S(4)-.1)x=hx+(i%2?1:-1)*(4.5+i*.6);p.position.set(x,0,5.2+(i%2)*.7);p.rotation.y=t<shout?Math.PI/2:(t>=S(4)-.1?(i%2?-1.2:1.2):Math.PI);
      pose(p,t,{walk:t<shout,blow:i<5&&t<shout&&i%2===0,cheer:t>=shout,ph:i});});
    // citizen
    you.rotation.y=0;pose(you,t,{look:Math.sin(t*.7)*.4,fear:t>=S(3)-.2,ph:2});you.visible=t<E(3)+.2;
    // walls fall flat on the shout (Joshua 6:20)
    collapse(wA,t,S(3));collapse(wC,t,S(3)+.1);
    // Rahab in her window, then walking out with her family (Joshua 6:22-23)
    const out=t>=S(5)-.05;
    if(!out){rahab.position.set(hx,hy,.2);rahab.rotation.y=0;pose(rahab,t,{look:Math.sin(t*1.3)*.3,fear:t>S(3)&&t<S(4),ph:4});}
    else{const u=t-S(5);rahab.position.set(hx-.3,0,2.2+u*1.0);rahab.rotation.y=0;pose(rahab,t,{walk:1,ph:1});}
    cp.rotation.z=Math.sin(t*1.7)*.05;cp.rotation.x=Math.sin(t*1.1)*.04;
    family.forEach((p,i)=>{p.visible=out;const u=t-S(5);p.position.set(hx+[.6,-1.0,1.1,.1][i],0,1.6-i*.5+u*1.0);p.rotation.y=0;pose(p,t,{walk:1,ph:i*1.7});});
    spies.forEach((p,i)=>{p.visible=out;const u=t-S(5);p.position.set(hx+(i?1.4:-1.6),0,3.0+u*1.0);p.rotation.y=0;pose(p,t,{walk:1,ph:i*2.3+.5});});
    // ---- shots (hard cut on every line) ----
    if(t<E(0)+.1){const u=ss(0,E(0),t);shot(V(-10,7.8,15),V(-7.5,6.8,12.5),V(-1,2.4,2),V(-2,2.8,2.5),u);}
    else if(t<E(1)+.1){const u=ss(S(1),E(1),t);const mx=-19+((t*1.4+2*1.25)%38);shot(V(mx+4.2,1.45,8.6),V(mx+3.4,1.4,8.2),V(mx,1.6,5.4),V(mx-.3,1.6,5.4),u);}
    else if(t<E(2)+.1){const u=ss(S(2),E(2),t);const k=Math.exp(-Math.max(0,t-shout)*3)*(t>shout?.12:0);shot(V(1.5,2.6,13.5),V(.8,2.3,11.5),V(0,2.4,4),V(0,2.6,4),u,k,t);}
    else if(t<E(3)+.15){const u=ss(S(3),E(3)+.1,t);const k=.18*Math.exp(-(t-S(3))*1.2);shot(V(-1,6,20),V(0,5,17.5),V(0,1.8,0),V(1,1.6,0),u,k,t);}
    else if(t<E(4)+.1){const u=ss(S(4),E(4),t);shot(V(hx-1.4,2.4,11),V(hx+.1,hy+1.05,4.6),V(hx,hy,0),V(hx,hy+1.25,.4),u);}
    else{const u=ss(S(5),E(5)+.5,t);shot(V(hx+1.2,1.8,9.5),V(hx+.8,1.7,12.5),V(hx,1.3,3),V(hx-.1,1.3,7.5),u);}
  }};}
