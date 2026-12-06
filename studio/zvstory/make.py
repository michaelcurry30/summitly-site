#!/usr/bin/env python3
"""ZEVRA narrated story builder (Michael 2026-12-05: narrator + one big word at a time + quick cuts + beat,
NO shop card overlay, narrator ends with where to get the clothes).
Usage: python3 make.py spec.json  ->  media/zevra/stories/<id>.mp4
spec = {"id":"zs_20261206a","voice":"am_michael","speed":1.08,
        "lines":[{"text":"...","clip":"media/zevra/flow/p1.mp4","st":0.0} | {"text":"...","img":"path.png"}, ...],
        "outro":{"text":"Get your fit at ZEVRA Athletics dot store. Link in bio.","clip"/"img":...}}
Paths are relative to the repo root. Each line = one shot, shot length = spoken length + 0.28 s."""
import json, os, sys, subprocess, tempfile, numpy as np, soundfile as sf
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'));HERE=os.path.dirname(os.path.abspath(__file__))
spec=json.load(open(sys.argv[1]));W,H=1080,1920;GAP=0.28;sr=48000
from kokoro_onnx import Kokoro
k=Kokoro(os.path.join(ROOT,'studio/tts/kokoro.onnx'),os.path.join(ROOT,'studio/tts/voices.bin'))
lines=list(spec['lines'])+([spec['outro']] if spec.get('outro') else [])
tmp=tempfile.mkdtemp();segs=[];t=0
def res(a,s):
    if s==sr:return a
    import scipy.signal as ss;return ss.resample_poly(a,sr,s)
for i,L in enumerate(lines):
    say=L.get('say',L['text']);a,s=k.create(say,voice=spec.get('voice','am_michael'),speed=spec.get('speed',1.08),lang='en-us')
    a=np.asarray(a,dtype=np.float32);nz=np.where(np.abs(a)>0.008)[0];a=a[max(0,nz[0]-300):nz[-1]+900];a=res(a,s)
    d=len(a)/sr+GAP+(0.6 if i==len(lines)-1 else 0);out=f'{tmp}/s{i:02d}.mp4'
    if 'clip' in L:
        vf=f"fps=30,scale=w='trunc(1080*(1.0+0.08*t/{d:.3f})/2)*2':h='trunc(1920*(1.0+0.08*t/{d:.3f})/2)*2':eval=frame:flags=lanczos,crop={W}:{H},setsar=1"
        cmd=['ffmpeg','-v','error','-y','-ss',str(L.get('st',0)),'-t',f'{d:.3f}','-i',os.path.join(ROOT,L['clip']),'-vf',vf,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out]
    else:
        n=int(round(d*30));vf=f"scale=2160:-1:flags=lanczos,crop=2160:3840,zoompan=z='1.0+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,setsar=1"
        cmd=['ffmpeg','-v','error','-y','-loop','1','-i',os.path.join(ROOT,L['img']),'-vf',vf,'-frames:v',str(n),'-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True);segs.append(dict(L=L,a=a,file=out,start=t,dur=d,text=L['text']));t+=d
open(f'{tmp}/list.txt','w').write(''.join(f"file '{s['file']}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/list.txt','-c','copy',f'{tmp}/base.mp4'],check=True)
TOT=t;n=int(TOT*sr)+sr;mix=np.zeros(n)
def load(f):
    a,s=sf.read(f,always_2d=True);return res(a.mean(1),s)
for s in segs:
    p=int((s['start']+0.08)*sr);mix[p:p+len(s['a'])]+=s['a']
    if 'clip' in s['L']:
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['L'].get('st',0)),'-t',f"{s['dur']:.3f}",'-i',os.path.join(ROOT,s['L']['clip']),'-vn','-ac','1','-ar',str(sr),f'{tmp}/c.wav'],check=False)
        if os.path.exists(f'{tmp}/c.wav'):
            c=load(f'{tmp}/c.wav');p=int(s['start']*sr);mix[p:p+len(c)]+=c[:max(0,n-p)]*0.22;os.remove(f'{tmp}/c.wav')
b=load(os.path.join(HERE,'beat.wav'));b=np.tile(b,int(np.ceil(n/len(b))))[:n];mix+=b*0.16
fl=int(0.8*sr);mix[-fl:]*=np.linspace(1,0,fl);mix/=np.max(np.abs(mix))*1.05;sf.write(f'{tmp}/mix.wav',np.stack([mix,mix],1),sr)
filt=[];fnt=os.path.join(HERE,'mont900.ttf')
for s in segs:
    words=s['text'].split();Lc=sum(len(w)+1 for w in words);cur=s['start']+0.08;dv=len(s['a'])/sr
    for w in words:
        dw=dv*(len(w)+1)/Lc;txt=w.upper().replace("'","’").replace(':','').replace(',','').replace('.','')
        filt.append(f"drawtext=fontfile={fnt}:text='{txt}':fontsize=96:fontcolor=white:borderw=7:bordercolor=black@0.85:shadowx=0:shadowy=6:shadowcolor=black@0.6:x=(w-text_w)/2:y=h*0.73:enable='between(t,{cur:.3f},{cur+dw:.3f})'");cur+=dw
os.makedirs(os.path.join(ROOT,'media/zevra/stories'),exist_ok=True);dst=os.path.join(ROOT,'media/zevra/stories',spec['id']+'.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{tmp}/base.mp4','-i',f'{tmp}/mix.wav','-filter_complex',f"[0:v]{','.join(filt)},format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.5[a]",
  '-map','[v]','-map','[a]','-t',f'{TOT:.3f}','-c:v','libx264','-crf','19','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',dst],check=True)
print(dst,round(TOT,2))
