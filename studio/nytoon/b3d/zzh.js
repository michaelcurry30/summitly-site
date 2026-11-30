export const needs=['Xbot'];
export function build(C,TL){const {THREE,scene,cam,human,sky,lights,ground,brickWall,V}=C;sky();lights();ground();brickWall({x0:-10,x1:10,z:-2.5,h:3.5,rows:16});
 const P=[human({robe:'#f1ece0',beard:1,wrap:'#efe6d2',band:'#2f5aa8',skin:'#c98d63'}),human({robe:'#9a7b58',mantle:'#5b4a6e',beard:1,skin:'#b07650',wrap:'#d9cfb8',band:'#5b4a6e'}),
   human({robe:'#8a6a48',beard:1,skin:'#a86d48'}),human({woman:1,wrap:'#b8324a',robe:'#e6c9a0',mantle:'#9b2a3c',skin:'#c58a62'})];
 return{frame(t){P.forEach((p,i)=>{if(i<3){p.play('walk',t+i*.3);p.m.position.set(-4+((t*1.15+i*1.3)%9),0,-.4+i*.15);p.m.rotation.y=Math.PI/2;}else{p.play('idle',t);p.m.position.set(1.2,0,1.2);p.m.rotation.y=-.5;}});
   cam.position.set(1.8+Math.sin(t*.3)*.3,1.55,4.6);cam.lookAt(-.2,1.15,0);}};}
