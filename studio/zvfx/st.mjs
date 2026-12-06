// node st.mjs <page> <t1,t2,...|render> [out.mp4]
import { chromium } from '/home/claude/summitly-site/studio/node_modules/playwright/index.mjs';
import { spawn } from 'child_process';
import fs from 'fs'; import path from 'path';
const [page,times,out]=process.argv.slice(2);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CERR',m.text())});
const ROOT='/home/claude/summitly-site/studio';
const MT={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.ttf':'font/ttf'};
await p.route('http://local.test/**',async r=>{const u=new URL(r.request().url());const f=path.join(ROOT,decodeURIComponent(u.pathname));try{await r.fulfill({status:200,body:fs.readFileSync(f),contentType:MT[path.extname(f)]||'application/octet-stream'});}catch(e){await r.fulfill({status:404,body:'nf'});}});
await p.goto('http://local.test/zvfx/'+page);await p.waitForFunction('window.READY',null,{timeout:300000});
if(times!=='render'){for(const t of times.split(',')){await p.evaluate(`window.render(${t})`);await p.screenshot({path:`/tmp/fx_${t}.jpg`,type:'jpeg',quality:85});}await b.close();process.exit(0);}
const N=Math.ceil(await p.evaluate('window.EP.dur')*30);
const ff=spawn('ffmpeg',['-y','-nostdin','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],{stdio:['pipe','ignore','inherit']});
const t0=Date.now();
for(let i=0;i<N;i++){await p.evaluate(`window.render(${i/30})`);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%60==10)console.log(i,'/',N,'s/frame',((Date.now()-t0)/(i+1)/1000).toFixed(2));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('frames',N);await b.close();
