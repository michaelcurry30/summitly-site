"""ZEVRA narrated story builder (Michael 2026-12-05 style: narrator voice, one big word on screen at a time,
quick cuts with slow zoom, beat underneath, clip sound low, NO shop card, last line = narrator CTA).
Usage: python3 studio/zvfx/narrated.py studio/zvfx/stories/<id>.json  ->  media/zevra/<id>.mp4
Spec: {"id":"zvn_YYYYMMDD_a","voice":"am_michael","speed":1.08,
       "lines":[{"text":"Then he walked in.","clip":"media/zevra/flow/x.mp4","from":2.6} | {"text":"...","img":"media/zevra/img/x.png"}, ...]}
Paths are relative to the repo root. Keep 9-13 lines, 2-4 s each; the LAST line must be the call to action,
e.g. "Get your fit at zevraathletics dot store." (spoken) - its caption shows ZEVRAATHLETICS.STORE."""
import json, subprocess, sys, os, tempfile, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/';Z=R+'studio/zvfx/'
spec=json.load(open(sys.argv[1]));ID=spec['id'];T=tempfile.mkdtemp();W,H=1080,1920;SR=48000
k=Kokoro(R+'studio/tts/kokoro.onnx',R+'studio/tts/voices.bin')
def load(f):
    a,s=sf.read(f,always_2d=True);a=a.mean(1)
    if s!=SR:
        import scipy.signal as ss;a=ss.resample_poly(a,SR,s)
    return a
segs=[];t=0;GAP=0.28
for i,L in enumerate(spec['lines']):
    a,sr=k.create(L['text'],voice=spec.get('voice','am_michael'),speed=spec.get('speed',1.08),lang='en-us');a=np.asarray(a,dtype=np.float32)
    nz=np.where(np.abs(a)>0.008)[0];a=a[max(0,nz[0]-300):nz[-1]+900];vf=f'{T}/vo{i}.wav';sf.write(vf,a,sr)
    d=len(a)/sr+GAP+(0.6 if i==len(spec['lines'])-1 else 0);out=f'{T}/s{i:02d}.mp4'
    if 'clip' in L:
        v=(f"fps=30,scale=w='trunc(1080*(1.0+0.08*t/{d:.3f})/2)*2':h='trunc(1920*(1.0+0.08*t/{d:.3f})/2)*2':eval=frame:flags=lanczos,crop={W}:{H},setsar=1")
        cmd=['ffmpeg','-v','error','-y','-ss',str(L.get('from',0)),'-t',f'{d:.3f}','-i',R+L['clip'],'-vf',v,'-an','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out]
    else:
        n=int(round(d*30));zin=L.get('zoom',0.10)
        v=(f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1.0+{zin}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,setsar=1")
        cmd=['ffmpeg','-v','error','-y','-loop','1','-i',R+L['img'],'-vf',v,'-frames:v',str(n),'-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True);segs.append(dict(i=i,file=out,start=t,dur=d,vo=vf,dv=len(a)/sr,L=L));t+=d
open(f'{T}/list.txt','w').write(''.join(f"file '{s['file']}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{T}/list.txt','-c','copy',f'{T}/base.mp4'],check=True)
TOT=t;n=int(TOT*SR)+SR;mix=np.zeros(n)
for s in segs:
    a=load(s['vo']);p=int((s['start']+0.08)*SR);mix[p:p+len(a)]+=a
    if 'clip' in s['L']:
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['L'].get('from',0)),'-t',f"{s['dur']:.3f}",'-i',R+s['L']['clip'],'-vn','-ac','1','-ar',str(SR),f'{T}/c.wav'],check=True)
        c=load(f'{T}/c.wav');p=int(s['start']*SR);mix[p:p+len(c)]+=c*0.22
b=load(Z+'beat.wav');b=np.tile(b,int(np.ceil(n/len(b))))[:n];mix+=b*0.16
fl=int(0.8*SR);mix[-fl:]*=np.linspace(1,0,fl);mix/=np.max(np.abs(mix))*1.05;sf.write(f'{T}/mix.wav',np.stack([mix,mix],1),SR)
filt=[]
for j,s in enumerate(segs):
    text=s['L'].get('caption',s['L']['text'])
    if j==len(segs)-1: text=s['L'].get('caption','GET YOUR FIT @ ZEVRAATHLETICS.STORE')
    words=text.split();Ln=sum(len(w)+1 for w in words);cur=s['start']+0.08
    for w in words:
        dw=s['dv']*(len(w)+1)/Ln;tx=w.upper().replace("'","’").replace(':','\\:').replace(',','').rstrip('.!')
        if j==len(segs)-1 and w is words[-1]: dw=max(dw,s['dur']-(cur-s['start']))
        fs=96 if len(tx)<=11 else int(96*11/len(tx))
        filt.append(f"drawtext=fontfile={Z}mont900.ttf:text='{tx}':fontsize={fs}:fontcolor=white:borderw=7:bordercolor=black@0.85:shadowx=0:shadowy=6:shadowcolor=black@0.6:x=(w-text_w)/2:y=h*0.73:enable='between(t,{cur:.3f},{cur+dw:.3f})'")
        cur+=dw
out=R+f'media/zevra/{ID}.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{T}/base.mp4','-i',f'{T}/mix.wav','-filter_complex',f"[0:v]{','.join(filt)},format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.5[a]",
  '-map','[v]','-map','[a]','-t',f'{TOT:.3f}','-c:v','libx264','-crf','19','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print(out,round(TOT,2))
