"""Original story beat (made by us, free to use): quiet keys + kick, tiny stop, then bass and drums DROP when the story turns.
python3 beat.py out.wav length drop_second [mood 0-3] [bpm]     drop = end of the hook clip (about 8). Also used by build.py: "beat":{"drop":8.0,"mood":0}"""
import sys,numpy as np,wave
SR=44100
def hz(m): return 440*2**((m-69)/12)
MOODS=[ # chords (midi) and a bass note, 1 bar each; all written by us
 [([60,63,67,70],36),([56,60,63,67],32),([58,62,65,68],34),([55,58,62,65],31)],
 [([57,60,64,67],33),([62,65,69,72],38),([53,57,60,64],29),([56,59,64,68],32)],
 [([62,65,69,76],38),([58,62,65,72],34),([55,58,62,69],31),([57,61,64,67],33)],
 [([64,67,71,74],40),([60,64,67,71],36),([57,60,64,71],33),([59,63,66,69],35)]]
MEL=[[0,None,2,None,None,3,None,1],[None,2,None,3,2,None,0,None],[3,None,None,2,None,1,None,None],[None,0,None,2,None,None,3,2]]
def make(out,dur,drop,mood=0,bpm=86):
    rng=np.random.default_rng(7+mood); N=int(SR*(dur+3)); L=np.zeros((N,2)); ch=MOODS[mood%4]; b=60/bpm
    drop=max(b*4,drop); t0=drop-np.ceil(drop/(4*b))*4*b      # bar line lands exactly on the drop
    def add(x,t,g,pan=0):
        i=int(round(t*SR))
        if i<0: x=x[-i:]; i=0
        m=min(len(x),N-i)
        if m>0: L[i:i+m,0]+=x[:m]*g*(1-max(0,pan)); L[i:i+m,1]+=x[:m]*g*(1+min(0,pan))
    def key(f,d=1.1,v=1):
        n=int(SR*d*2.2); t=np.arange(n)/SR; x=sum(a*np.sin(2*np.pi*f*k*t+.9*np.exp(-t*7)*np.sin(2*np.pi*f*2*t))*np.exp(-t*(2.2+k*1.3)/d) for k,a in((1,1),(2,.28),(3,.1)))
        return x*np.minimum(1,t*220)*v
    def kick():
        n=int(SR*.35); t=np.arange(n)/SR; return np.sin(2*np.pi*(46*t+(1-np.exp(-t*38))*3.4))*np.exp(-t*9)+.25*np.exp(-t*300)*rng.normal(size=n)
    def band(x,lo,hi):
        X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4); return np.fft.irfft(X,len(x))
    def snare():
        n=int(SR*.28); t=np.arange(n)/SR; return band(rng.normal(size=n),700,7000)*np.exp(-t*17)*1.5+.5*np.sin(2*np.pi*190*t)*np.exp(-t*28)
    def hat(d=.045):
        n=int(SR*.12); t=np.arange(n)/SR; return band(rng.normal(size=n),6500,15000)*np.exp(-t/d)
    def bass(f,d):
        n=int(SR*d); t=np.arange(n)/SR; g=f*(1+.5*np.exp(-t*45)); x=np.tanh(3.2*np.sin(2*np.pi*np.cumsum(g)/SR))*np.exp(-t*1.3); k=int(SR*.03); x[-k:]*=np.linspace(1,0,k); return x
    def pad(f,d):
        n=int(SR*d); t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*q*t+p) for q,p in((.997,0),(1.003,1),(2.001,2)))/3; e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5); return x*e
    K,S=kick(),snare(); bar=0; t=t0; kicksAt=[]
    while t<dur:
        c,ro=ch[bar%4]; post=t>=drop-.01
        for j,m in enumerate(c): add(key(hz(m),1.3),t+j*.018,.24 if post else .17,(-.35,.2,-.1,.35)[j]); add(pad(hz(m-12),4*b),t,.05 if post else .03,(-.5,.5,-.3,.3)[j])
        for s,k in enumerate(MEL[(bar+mood)%4]):
            if k is not None: add(key(hz(c[k]+12),.7),t+s*b/2+(.02 if s%2 else 0),.22 if post else .15,.25 if s%2 else -.25)
        last=not post and t+4*b>=drop-.01
        for q in ((0,1.75,2.5) if post else (0,2.5)):
            if not(last and q>2): add(K,t+q*b,.6 if post else .5); kicksAt.append(t+q*b)
        if post:
            add(S,t+b,.5); add(S,t+3*b,.5)
            for q,l in ((0,1.7),(1.75,.7),(2.5,1.4)): add(bass(hz(ro if q!=1.75 else ro+12),l*b),t+q*b,.2)
            for h in range(8): add(hat(),t+h*b/2+(.018 if h%2 else 0),.16 if h%2 else .1,.3)
            if bar%2: [add(hat(.025),t+3.5*b+h*b/6,.1,-.3) for h in range(3)]
        else:
            for q in (1,3):
                if not(last and q==3): add(S,t+q*b,.1)
        t+=4*b; bar+=1
    # the tiny stop right before the drop
    i,j=int((drop-.42*b)*SR),int(drop*SR); f=int(.02*SR)
    if i>0: L[i-f:i]*=np.linspace(1,0,f)[:,None]; L[i:j]*=.03
    wet=np.zeros_like(L); 
    for d,g in((.031,.22),(.047,.18),(.071,.14),(.113,.1)): k=int(d*SR); wet[k:]+=L[:-k,::-1]*g
    L=(L+wet)[:int(SR*dur)]; e=int(SR*.5); L[-e:]*=np.linspace(1,0,e)[:,None]
    L=np.tanh(L*1.15/np.percentile(np.abs(L),99.8)); L*=.85/np.abs(L).max()
    w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__':
    a=sys.argv; make(a[1],float(a[2]),float(a[3]),int(a[4]) if len(a)>4 else 0,float(a[5]) if len(a)>5 else 86)
