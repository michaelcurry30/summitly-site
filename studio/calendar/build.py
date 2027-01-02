"""Build one calendar habit video. Usage: python3 build.py spec.json
spec: {"out":"name.mp4","pov":["POV: line one","line two"],"emoji":"\U0001F4C5",
 "clips":[{"file":"s1.mp4","start":0,"end":7.85,"speech":[1.4,6.8],"pov_y":"low"},{"file":"s2.mp4","start":0,"end":7.1,"speech":[0.1,6.5],"pov_y":"high"}]}
ACT SHOTS (still pictures with camera movement): a clip can be {"image":"act_write.webp","sec":2.2,"from":[cx,cy,zoom],"to":[cx,cy,zoom],"pov_y":"high"}
 cx,cy = middle of the camera in the picture (0-1), zoom 1 = whole picture, 1.25 = closer.
VOICE OVER: "voice":[{"file":"s1.mp4","from":0.4,"to":7.4,"at":3.9}] puts a spoken stretch of a clip over the act shots ("at" = second in the finished video).
 A clip with "mute":true keeps its picture only.
CLOSER: "crop":[x,y,zoom] on a clip, x,y 0-1 = left/top to right/bottom (hides something odd at an edge).
BEAT: "beat":{"drop":8.0,"mood":0} = our hip-hop story beat (beat.py); drop = the second the hook ends, mood 0-3, change it every video.
MUSIC: "music":0.4 = louder music in the parts without talking (it still drops under voices). Stories with talking all the way: 0.22.
POPS: "pops":[[12.4,520],[15.0,560]] = a soft pop at that second (a square gets marked).
WORDS: "captions":true + "say" on each talking clip = one word at a time when it is said (captions.py). Never "pov" (Michael). pov_y is ignored then.
pov_y: low = over the hoodie (850), high = top of the picture (112). Output is kept under 7.4 MB for the Google Drive upload."""
import subprocess,sys,os,json,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont
E=subprocess.run("fc-list | grep -i coloremoji | cut -d: -f1 | head -1",shell=True,capture_output=True,text=True).stdout.strip()
print('emoji font:',E)
S=3
def font(sz):
    f=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf",sz*S);f.set_variation_by_axes([700]);return f
ef=ImageFont.truetype(E,109) if E else None
def emo(c,h):
    im=Image.new('RGBA',(160,160));ImageDraw.Draw(im).text((10,10),c,font=ef,embedded_color=True)
    im=im.crop(im.getbbox());return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
def line(im,txt,em,cx,y,sz,left=None):
    f=font(sz);d=ImageDraw.Draw(im);w=d.textlength(txt,font=f)
    e=emo(em,int(sz*S*.95)) if em and ef else None
    gap=int(sz*S*.25);tot=w+((gap+e.width) if e else 0);x=left*S if left else cx*S-tot/2
    assert x>30*S and x+tot<690*S,(txt,x/S,(x+tot)/S)
    d.text((x,y*S),txt,font=f,fill='white',stroke_width=int(sz*S*.055),stroke_fill='black')
    if e: im.alpha_composite(e,(int(x+w+gap),int(y*S+sz*S*.17)))
SRM=44100; rng=np.random.default_rng(4)
def env(n,d): return np.exp(-np.arange(n)/SRM/d)
def pluck(f,d=.28):
    n=int(SRM*.9); t=np.arange(n)/SRM
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*4*f*t)*env(n,.05)+.15*np.sin(2*np.pi*2*f*t))*env(n,d)*np.minimum(1,np.arange(n)/60)
def kick():
    n=int(SRM*.3); t=np.arange(n)/SRM; return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*30))/3))*env(n,.09)
def shaker():
    n=int(SRM*.06); x=rng.normal(size=n); return np.diff(x,prepend=0)*env(n,.014)*.35
def clap():
    n=int(SRM*.16); x=rng.normal(size=n); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SRM); X[(f<900)|(f>5000)]=0; return np.fft.irfft(X,n)*env(n,.035)*1.6
def pop(f=520):
    n=int(SRM*.12); t=np.arange(n)/SRM; return np.sin(2*np.pi*(f*t+900*t*t))*env(n,.03)
def whoosh():
    n=int(SRM*.35); x=np.cumsum(rng.normal(size=n)); x-=np.convolve(x,np.ones(400)/400,'same'); return x/np.abs(x).max()*np.sin(np.pi*np.arange(n)/n)**2
def make(dur,bpm,chords,mel,cuts,pops,out):
    N=int(SRM*(dur+1)); a=np.zeros(N)
    def add(x,t,g):
        i=int(t*SRM)
        if 0<=i<N: m=min(len(x),N-i); a[i:i+m]+=x[:m]*g
    b=60/bpm; k,sh,cl=kick(),shaker(),clap()
    hz=lambda m:440*2**((m-69)/12)
    for i in range(int(dur/b)+1):
        add(k,i*b,.75)
        if i%2: add(cl,i*b,.28)
        add(sh,i*b+b/2,.5); add(sh,i*b,.25)
        c=chords[(i//4)%len(chords)]
        if i%2==0: add(pluck(hz(c[0]-12),.4),i*b,.42)
        for j,m in enumerate(mel):
            if j//2==i%4 and m is not None: add(pluck(hz(c[m%3]+12*(m//3))),i*b+(j%2)*b/2,.26)
    for c in cuts: add(whoosh(),c-.15,.22)
    for p,f in pops: add(pop(f),p,.4)
    a=a[:int(SRM*dur)]; f=int(SRM*.35); a[-f:]*=np.linspace(1,0,f)
    a=np.tanh(a*.9); a=a/np.abs(a).max()*.8
    w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SRM); w.writeframes((a*32767).astype('<i2').tobytes()); w.close()
C=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)]; G=[(62,66,69),(67,71,74),(59,62,66),(69,73,76)]; E=[(65,69,72),(60,64,67),(62,65,69),(58,62,65)]
W,H,F=1080,1920,30
def frames(f,a,z,sp=1.0,crop=None):
    c='' if not crop else f"crop=iw/{crop[2]}:ih/{crop[2]}:(iw-iw/{crop[2]})*{crop[0]}:(ih-ih/{crop[2]})*{crop[1]},"
    v=f"trim={a}:{z},setpts=(PTS-STARTPTS)/{sp},fps={F},{c}scale={W}:{H}:flags=lanczos"
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-an","-vf",v,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def still(f,sec,a,b):
    """Slow camera move over a picture, with a little floating dust so it feels alive."""
    im=Image.open(f).convert('RGB'); w,h=im.size; cw=min(w,h*W/H); ch=cw*H/W; n=round(sec*F)
    r=np.random.default_rng(len(f)); d=r.random((34,5)); yy,xx=np.mgrid[-14:15,-14:15]
    for i in range(n):
        t=i/max(1,n-1); t=.75*t+.25*t*t*(3-2*t)
        cx,cy,z=[p+(q-p)*t for p,q in zip(a,b)]; vw,vh=cw/z,ch/z
        x0=min(max(cx*w-vw/2,0),w-vw); y0=min(max(cy*h-vh/2,0),h-vh)
        x=np.asarray(im.transform((W,H),Image.AFFINE,(vw/W,0,x0,0,vh/H,y0),Image.BICUBIC)).astype(np.float32)
        for px,py,s,sp,ph in d:
            X=int((px*W+40*np.sin(i/F*.9+ph*6)+i*sp*.6)%(W-60))+30; Y=int((py*H-i*(.5+sp))%(H-60))+30; rad=2+3*s
            g=np.exp(-(xx**2+yy**2)/(2*rad*rad))*(26+22*np.sin(i/F*1.6+ph*6)); x[Y-14:Y+15,X-14:X+15]+=g[...,None]*np.array([1,.93,.75])
        yield np.clip(x,0,255).astype(np.uint8)
def ov(ls):
    im=Image.new('RGBA',(720*S,1280*S))
    for l in ls: line(im,*l)
    return im.resize((W,H),Image.LANCZOS)
def st(a,b,e,cx=556,y=140,sz=42): return ov([(a,None,cx,y,sz),(b,e,cx,y+56,sz)])

SR=48000
def aud(f):
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
CROP={}; MUSIC=.2; BEAT=None
rms=lambda x:float(np.sqrt((x**2).mean()))
def build(out,SEG,AUD,mus,hits,VO=(),POPS=()):
    A={};nf=0;st0=[]
    q=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p _v.mp4",shell=True,stdin=subprocess.PIPE)
    for f,a,z,sp,caps in SEG:
        st0.append(nf/F)
        for n,x in enumerate(still(*f) if isinstance(f,tuple) else frames(f,a,z,sp,CROP.get(len(st0)-1))):
            im=Image.fromarray(x)
            for p,p2,o in caps:
                if p<=n/F<p2: im=im.convert('RGBA'); im.alpha_composite(*(o if isinstance(o,tuple) else (o,))); im=im.convert('RGB')
            q.stdin.write(im.tobytes()); nf+=1
    q.stdin.close(); assert q.wait()==0
    D=nf/F; print(out,'len',D,[round(s,2) for s in st0])
    mix=np.zeros(int(D*SR)+SR,np.float32)
    for f,a,z,seg,off,sa,sz in AUD:   # sa,sz: spoken stretch used to match loudness (None = ambience only)
        if f not in A: A[f]=aud(f)
        x=A[f][int(a*SR):int(z*SR)].copy()
        g=0.085/rms(A[f][int(sa*SR):int(sz*SR)]) if sa is not None else .5
        x*=min(g,3); n=len(x);i=int(.03*SR);j=int(.05*SR);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j)
        k=int((st0[seg]+off)*SR);m=min(n,len(mix)-k);mix[k:k+m]+=x[:m]
    for v in VO:
        x=aud(v['file'])[int(v['from']*SR):int(v['to']*SR)].copy()
        x*=min(.085/rms(x),3); i=int(.04*SR); x[:i]*=np.linspace(0,1,i); x[-i:]*=np.linspace(1,0,i)
        k=int(v['at']*SR); m=min(len(x),len(mix)-k); mix[k:k+m]+=x[:m]
    mix=mix[:int(D*SR)]
    w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes());w.close()
    if BEAT:
        import beat; beat.make('music.wav',D,BEAT.get('drop',8.0),BEAT.get('mood',0),BEAT.get('bpm',86))
    else: make(D,108,C,mus,[st0[i] for i in hits],POPS,'music.wav')
    subprocess.run(f"ffmpeg -v error -y -i _v.mp4 -i voice.wav -i music.wav -filter_complex \"[1:a]aformat=channel_layouts=stereo,asplit[v][k];[2:a]aresample=48000,volume={MUSIC},aformat=channel_layouts=stereo[m];[m][k]sidechaincompress=threshold=0.04:ratio=6:attack=15:release=350[mm];[v][mm]amix=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]\" -map 0:v -map '[a]' -c:v copy -c:a aac -b:a 160k -t {D} -movflags +faststart {out}",shell=True,check=True)

if __name__=='__main__':
    s=json.load(open(sys.argv[1])); a,b=s.get('pov') or (None,None); e=s.get('emoji','\U0001F4C5')
    P=lambda y:ov([(a,None,360,y,44),(b,e,360,y+58,44)])
    o={'low':P(850),'high':P(112)} if a else {}
    cap=lambda c:[(0,99,o[c.get('pov_y','low')])] if a else []
    seg=[((c['image'],c['sec'],c['from'],c['to']),0,0,1,cap(c)) if 'image' in c else (c['file'],c['start'],c['end'],1,cap(c)) for c in s['clips']]
    if s.get('captions'):
        import captions
        seg=[(*g[:4],g[4]+captions.caps(c)) if c.get('say') else g for g,c in zip(seg,s['clips'])]
    au=[(c['file'],c['start'],c['end'],i,0,*c['speech']) for i,c in enumerate(s['clips']) if 'file' in c and not c.get('mute')]
    MUSIC=s.get('music',.2); BEAT=s.get('beat')
    CROP.update({i:c['crop'] for i,c in enumerate(s['clips']) if 'crop' in c})
    build('_big.mp4',seg,au,[3,None,4,5,None,4,3,None],list(range(1,len(seg))) or [0],s.get('voice',()),s.get('pops',()))
    subprocess.run(['ffmpeg','-v','error','-y','-i','_big.mp4','-c:v','libx264','-crf','21','-preset','slow','-maxrate',s.get('rate','3300k'),'-bufsize','4000k','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',s['out']],check=True)
    print(s['out'],os.path.getsize(s['out'])/1e6,'MB')
