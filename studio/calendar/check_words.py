"""python3 check_words.py clip.mp4 "exact words he should say"  -> what was heard + word times (needs pocketsphinx)"""
import sys,subprocess,wave,re
from pocketsphinx import Decoder
f,t=sys.argv[1],re.sub(r"[^a-z' ]","",sys.argv[2].lower())
subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','16000','-ac','1','_w.wav'],check=True)
d=wave.open('_w.wav').readframes(10**9)
def run(dec): dec.start_utt();dec.process_raw(d,full_utt=True);dec.end_utt();return dec
h=run(Decoder(samprate=16000)).hyp();print('heard:',h.hypstr if h else None)
dec=Decoder(samprate=16000,lm=None)
X={'planners':'P L AE N ER Z',"would've":'W UH D AH V'}
for w in t.split():
    if dec.lookup_word(w) is None: dec.add_word(w,X.get(w,'AH'),True); print('not in dictionary:',w)
dec.set_align_text(t);run(dec);print([(s.word,s.start_frame/100,s.end_frame/100) for s in dec.seg() if '<' not in s.word])
