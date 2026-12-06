# ZEVRA narrated story builder (style Michael picked 2026-12-05): narrator voice, ONE big word at a time,
# quick cuts with slow zoom, beat underneath, clip sound low. No shop card overlay.
# Usage: python3 build.py story.json  -> writes the mp4 named in story["out"] (path relative to repo root)
# story.json: {"out":"media/zevra/zv_20261206a.mp4","voice":"am_michael","speed":1.08,
#  "lines":[{"text":"Then he walked in.","shot":["clip","media/zevra/flow/x.mp4",2.6]},
#           {"text":"The room went quiet.","shot":["still","media/zevra/stills/x.png"]}, ...]}
# The LAST line must be the call to action, e.g. "Get yours at ZEVRA Athletics dot store. Link in bio."
import json, subprocess, sys, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
st=json.load(open(sys.argv[1]));W,H=1080,1920;GAP=0.28;SR=48000
tmp=os.path.join('/tmp','zvs_'+os.path.basename(st['out']).replace('.mp4',''));os.makedirs(tmp,exist_ok=True)
k=Kokoro(os.path.join(ROOT,'studio/tts/kokoro.onnx'),os.path.join(ROOT,'studio/tts/voices.bin'))
def P(p):return p if p.startswith('/') else os.path.join(ROOT,p)
segs=[];t=0.0
for i,L in enumerate(st['lines']):
    a,sr=k.create(L['text'],voice=st.get('voice','am_michael'),speed=st.get('speed',1.08),lang='en-us');a=np.asarray(a,dtype=np.float32)
    nz=np.where(np.abs(a)>0.008)[0];a=a[max(0,nz[0]-300):nz[-1]+900];vf=f'{tmp}/vo{i:02d}.wav';sf.write(vf,a,sr)
    vd=len(a)/sr;d=vd+GAP+(0.6 if i==len(st['lines'])-1 else 0);sh=L['shot'];out=f'{tmp}/seg{i:02d}.mp4'
    if sh[0]=='clip':
        z=f"fps=30,scale=w='trunc(1080*(1.0+0.08*t/{d:.3f})/2)*2':h='trunc(1920*(1.0+0.08*t/{d:.3f})/2)*2':eval=frame:flags=lanczos,crop={W}:{H},setsar=1"
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(sh[2] if len(sh)>2 else 0),'-t',f'{d:.3f}','-i',P(sh[1]),'-vf',z,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out],check=True)
    else:
        n=int(round(d*30));z=f"scale=2160:-1:flags=lanczos,zoompan=z='1.0+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,setsar=1"
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',P(sh[1]),'-vf',z,'-frames:v',str(n),'-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out],check=True)
    segs.append(dict(i=i,file=out,start=t,dur=d,vdur=vd,vo=vf,text=L['text'],sh=sh));t+=d
open(f'{tmp}/list.txt','w').write(''.join(f"file '{s['file']}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/list.txt','-c','copy',f'{tmp}/base.mp4'],check=True)
TOT=t;n=int(TOT*SR)+SR;mix=np.zeros(n)
def load(f):
    a,s=sf.read(f,always_2d=True);a=a.mean(1)
    if s!=SR:
        import scipy.signal as ss;a=ss.resample_poly(a,SR,s)
    return a
for s in segs:
    a=load(s['vo']);p=int((s['start']+0.08)*SR);mix[p:p+len(a)]+=a
    if s['sh'][0]=='clip':
        r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['sh'][2] if len(s['sh'])>2 else 0),'-t',f"{s['dur']:.3f}",'-i',P(s['sh'][1]),'-vn','-ac','1','-ar',str(SR),f'{tmp}/c.wav'])
        if r.returncode==0 and os.path.exists(f'{tmp}/c.wav'):
            c=load(f'{tmp}/c.wav');p=int(s['start']*SR);c=c[:max(0,n-p)];mix[p:p+len(c)]+=c*0.22
b=load(os.path.join(HERE,'beat.wav'));b=np.tile(b,int(np.ceil(n/len(b))))[:n];mix+=b*0.16
fl=int(0.8*SR);mix[-fl:]*=np.linspace(1,0,fl);mix/=np.max(np.abs(mix))*1.05;sf.write(f'{tmp}/mix.wav',np.stack([mix,mix],1),SR)
font=os.path.join(HERE,'mont900.ttf');filt=[]
for s in segs:
    words=s['text'].split();Lc=sum(len(w)+1 for w in words);cur=s['start']+0.08
    for w in words:
        dw=s['vdur']*(len(w)+1)/Lc;txt=w.upper().replace("'","’").replace(':','\\:').replace(',','').replace('.','')
        filt.append(f"drawtext=fontfile={font}:text='{txt}':fontsize=96:fontcolor=white:borderw=7:bordercolor=black@0.85:shadowx=0:shadowy=6:shadowcolor=black@0.6:x=(w-text_w)/2:y=h*0.73:enable='between(t,{cur:.3f},{cur+dw:.3f})'");cur+=dw
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{tmp}/base.mp4','-i',f'{tmp}/mix.wav','-filter_complex',f"[0:v]{','.join(filt)},format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.5[a]",
  '-map','[v]','-map','[a]','-t',f'{TOT:.3f}','-c:v','libx264','-crf','19','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',P(st['out'])],check=True)
print('wrote',st['out'],round(TOT,2),'s')
