"""Extra talking for story videos, so somebody talks from the first second to the last.
python3 say.py lines.json outdir   lines.json: {"match":{"nia":["af_jessica","c1.mp4",2.6,5.2]},"lines":[["01","nia","Every night after work, I baked.",1.0]]}
match = voice name + a stretch of a Veo clip where that person really talks: the tone is matched to it.
Needs: pip install kokoro-onnx soundfile; kokoro-v1.0.onnx + voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ (put the folder in KOKORO=...). Prints the length of every line."""
import sys,os,json,subprocess,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
D=os.environ.get('KOKORO','.'); k=Kokoro(D+'/kokoro-v1.0.onnx',D+'/voices-v1.0.bin'); SR=24000
j=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
def spec(x):
    L=1200; x=x/np.abs(x).max(); S=[np.abs(np.fft.rfft(x[i:i+L]*np.hanning(L)))**2 for i in range(0,len(x)-L,480) if np.sqrt((x[i:i+L]**2).mean())>.03]
    P=10*np.log10(np.mean(S,0)+1e-9); w=np.array([P[max(0,int(i*.8)):int(i*1.25)+2].mean() for i in range(len(P))]); return w
eq={}
def tone(who):
    if who not in eq:
        v,f,a,b=j['match'][who]
        t=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
        x,_=k.create('Every night after work, I tried it again. Then I marked one square and went home.',voice=v,speed=1.0,lang='en-us')
        g=spec(t)-spec(x); f0=np.fft.rfftfreq(1200,1/SR); band=(f0>150)&(f0<7000); g-=g[band].mean(); g=np.clip(g*.7,-6,6); g[f0<120]=-6; eq[who]=(f0,g)
    return eq[who]
for n,who,txt,sp in j['lines']:
    x,_=k.create(txt,voice=j['match'][who][0],speed=sp,lang='en-us')
    f0,g=tone(who); X=np.fft.rfft(x,len(x)+4800); x=np.fft.irfft(X*10**(np.interp(np.fft.rfftfreq(len(x)+4800,1/SR),f0,g)/20))
    r=np.random.default_rng(1).normal(size=2400)*np.exp(-np.arange(2400)/500); r/=np.sqrt((r**2).sum()); wet=np.convolve(x,r)[:len(x)]; x=x+.12*wet   # small room
    e=np.abs(x)>.02*np.abs(x).max(); i=np.flatnonzero(e); x=x[max(0,i[0]-480):i[-1]+1800]
    sf.write(f'{out}/{n}_{who}.wav',(x/np.abs(x).max()*.8).astype(np.float32),SR); print(n,who,round(len(x)/SR,2),txt)
