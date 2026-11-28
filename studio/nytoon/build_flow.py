# Build a Flow-style (3D AI clips/stills) Bible short.
# usage: python3 build_flow.py <id>
# <id>.json lines each have "shot": a key in "shots": {key: "path/to/file.jpg|.mp4" (relative to repo media/), ...}
#   optional per line "from": start second inside a clip. Stills get a slow Ken Burns move (alternating directions).
# Produces out/<id>_bg.webm, sets "bg"/"cuts" in <id>.json, renders captions + sound -> media/bible/<id>.mp4
import json,sys,subprocess,os
ep=sys.argv[1];J=json.load(open(f'{ep}.json'));T=json.load(open(f't/{ep}.json'));R='/home/claude/summitly-site/media/'
L=T['lines'];n=len(L);END=L[-1]['e']+.5+3.0
cuts=[max(0,L[k]['s']-.12) for k in range(1,n)];bounds=[0]+cuts+[END]
os.makedirs(f'out/{ep}',exist_ok=True);segs=[]
E=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-an']
moves=[('1.0','1.12','iw/2-(iw/zoom/2)','ih/2-(ih/zoom/2)'),('1.14','1.0','iw/2-(iw/zoom/2)','ih/2-(ih/zoom/2)'),
       ('1.1','1.1','(iw-iw/zoom)*on/N','ih/2-(ih/zoom/2)'),('1.1','1.1','(iw-iw/zoom)*(1-on/N)','ih/2-(ih/zoom/2)'),
       ('1.04','1.15','iw/2-(iw/zoom/2)','(ih-ih/zoom)*0.3'),('1.1','1.1','iw/2-(iw/zoom/2)','(ih-ih/zoom)*(1-on/N)')]
for k in range(n):
    d=bounds[k+1]-bounds[k];sh=J['lines'][k]['shot'];f=R+J['shots'][sh];out=f'out/{ep}/s{k}.mp4';segs.append(out)
    if f.endswith('.mp4'):
        st=J['lines'][k].get('from',0);clen=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
        sp=max(1.0,d/max(.5,clen-st));vf=f'scale=1080:1920:flags=lanczos,setpts={sp:.3f}*PTS,fps=30'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-i',f,'-t',f'{d:.3f}','-vf',vf]+E+[out],check=True)
    else:
        N=int(round(d*30));z0,z1,x,y=moves[k%len(moves)];x=x.replace('N',str(N));y=y.replace('N',str(N))
        vf=f"scale=2160:3840:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='{x}':y='{y}':d=1:s=1080x1920:fps=30,format=yuv420p"
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',f,'-vf',vf,'-frames:v',str(N)]+E+[out],check=True)
open(f'out/{ep}/list.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'out/{ep}/list.txt','-c:v','libvpx-vp9','-b:v','6M','-deadline','realtime','-cpu-used','8','-row-mt','1','-an',f'out/{ep}_bg.webm'],check=True)
J['bg']=f'out/{ep}_bg.webm';J['cuts']=[round(c,3) for c in cuts];json.dump(J,open(f'{ep}.json','w'),indent=1)
subprocess.run(['python3','bible_sfx.py',ep],check=True)
subprocess.run(['python3','../bhc/sound.py',open(f'out/{ep}_sfx.json').read(),f'out/{ep}.wav',f'out/{ep}_vo.wav'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run(['node','st.mjs',f'bible.html?ep={ep}','render',f'out/{ep}_v.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{ep}_v.mp4','-i',f'out/{ep}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'../../media/bible/{ep}.mp4'],check=True)
print('done',ep)
