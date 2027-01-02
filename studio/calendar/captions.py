"""One word at a time on the screen, exactly when it is said (Michael, Jan 1 2027 9:59 PM).
In spec.json every talking clip gets "say": the exact words heard between its start and end (take them from the Flow prompt), with . ? !
 and the spec gets "captions": true. Optional "cap_y": 0-1 height for one clip (default 0.58).
words(file,start,end,say) -> [(WORD, from, to)] seconds inside the piece. Needs pocketsphinx."""
import subprocess,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
SR=16000; FONT='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
X={'planners':'P L AE N ER Z',"planner's":'P L AE N ER Z',"would've":'W UH D AH V'}
def words(f,a,z,say):
    """say = text, or a list of [text, from, to] (seconds in the source file) when sounds between the lines confuse it"""
    if isinstance(say,list):
        r=[]
        for t,p,q in say: r+=[(w,s+p-a,e+p-a) for w,s,e in _words(f,p,q,t)]
        return r
    r=_words(f,a,z,say)
    for (w,s,e),(w2,s2,e2) in zip(r,r[1:]):
        if s2-s>.9 and w[-1] not in '.?!,': print('!! CHECK: long hole inside a line after',w,round(a+s,2),'-> give this line its own [text, from, to]')
    return r
def _words(f,a,z,say):
    from pocketsphinx import Decoder
    pad=.25
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a-pad)),'-t',str(z-a+2*pad),'-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    lead=min(a,pad); x=np.frombuffer(raw,'<i2').astype(float)
    show=say.split(); parts=[re.sub(r"[^a-z' ]","",w.lower().replace('-',' ')).split() for w in show]
    flat=[p for q in parts for p in q]
    d=Decoder(samprate=SR,lm=None)
    for w in flat:
        if d.lookup_word(w) is None:
            assert w in X,('add how this word sounds to X in captions.py:',w); d.add_word(w,X[w],True)
    d.set_align_text(' '.join(flat)); d.start_utt(); d.process_raw(raw,full_utt=True); d.end_utt()
    got=[(re.sub(r'\(\d\)','',s.word),s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word[0] not in '<[']
    assert [g[0] for g in got]==flat,('words and sound do not fit together',flat,got)
    # loudness of the voice band, 10 ms steps
    F=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); F[(q<150)|(q>7000)]=0; y=np.fft.irfft(F,len(x))
    e=np.sqrt(np.array([(y[max(0,i-80):i+240]**2).mean() for i in range(0,len(y)-240,160)])+1e-9); db=20*np.log10(e/e.max())
    lo,hi=np.percentile(db,12),np.percentile(db,95); th=max(lo+.3*(hi-lo),hi-26)
    out=[];i=0
    for w,p in zip(show,parts):
        s,t=got[i][1],got[i+len(p)-1][2]; i+=len(p)
        k=int(s*100); m=max(k+1,int(t*100)-3); prev=int(out[-1][1]*100)+6 if out else 0
        if db[min(k,len(db)-1)]<th:                       # starts in silence: move to where the voice comes up
            for j in range(k,min(m,len(db))):
                if db[j]>=th and db[min(j+2,len(db)-1)]>=th: k=j; break
        else:                                             # voice was already on after a pause: go back to its start
            j=k
            while j>prev and k-j<9 and db[j-1]>=th: j-=1
            if j>prev and db[j-1]<th: k=j
        s=k/100
        out.append([w.upper(),s,t])
    r=[]
    for k,(w,s,t) in enumerate(out):
        n=out[k+1][1] if k+1<len(out) else None
        end=n if n is not None and n-t<.35 else t+.18
        r.append((w,max(0,s-lead),min(z-a,end-lead)))
    return r
def img(w,scale=1.0,W=1080):
    sz=118; f=ImageFont.truetype(FONT,sz)
    while f.getlength(w)>W*.84: sz-=4; f=ImageFont.truetype(FONT,sz)
    b=f.getbbox(w,stroke_width=9); m=14
    im=Image.new('RGBA',(b[2]-b[0]+2*m,b[3]-b[1]+2*m)); d=ImageDraw.Draw(im); o=(m-b[0],m-b[1])
    d.text((o[0]+3,o[1]+6),w,font=f,fill=(0,0,0,150),stroke_width=9,stroke_fill=(0,0,0,150))
    d.text(o,w,font=f,fill='white',stroke_width=9,stroke_fill='black')
    return im if scale==1 else im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
def timed(c):
    """words of a clip with the hand fixes: "nudge":{"FIVE!":7.7} = that word really starts at this second of the source file;
    "hold":[["O'CLOCK.",0,0.17]] = a word from the clip before that is still being said after the cut (seconds in the piece)"""
    r=[list(x) for x in words(c['file'],c['start'],c['end'],c['say'])]
    for i,x in enumerate(r):
        if x[0] in c.get('nudge',{}):
            n=c['nudge'][x[0]]-c['start']
            if i and r[i-1][2]>n-.35: r[i-1][2]=n
            x[1]=n
    return [tuple(x) for x in c.get('hold',[])]+[tuple(x) for x in r]
def caps(c,W=1080,H=1920,F=30):
    """-> [(from,to,(picture,(x,y)))] for build.py, with a quick 2 frame pop"""
    o=[]; y=c.get('cap_y',.58)*H
    for w,s,t in timed(c):
        s=round(s*F)/F; t=round(t*F)/F
        for a,b,z in ((s,s+1/F,.78),(s+1/F,s+2/F,.93),(s+2/F,t,1.0)):
            if b>a:
                p=img(w,z); o.append((a-1e-4,min(b,t)-1e-4,(p,(int(W/2-p.width/2),int(y-p.height/2)))))
    return o

def sheet(c,out):
    """picture of the sound with every word drawn on it: each word must sit on its own stripe of voice"""
    from scipy.signal import spectrogram
    a,z=c['start'],c['end']
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(z-a),'-i',c['file'],'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,'<i2').astype(float)
    f,t,S=spectrogram(x,SR,nperseg=400,noverlap=320); S=10*np.log10(S[f<5000]+1); S=np.clip((S-S.max()+65)/65,0,1)
    im=Image.fromarray((S[::-1]*255).astype(np.uint8)).resize((int(330*(z-a)),220)).convert('RGB'); d=ImageDraw.Draw(im); fo=ImageFont.truetype(FONT,22)
    for i,(w,s,e) in enumerate(timed(c)): d.line((s*330,0,s*330,220),fill=(255,60,60),width=2); d.text((s*330+4,4+26*(i%2)),w,font=fo,fill=(255,230,0))
    im.save(out)
