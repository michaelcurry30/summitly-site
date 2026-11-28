# Sound cues for a generic Bible short: python3 bible_sfx.py <id>  -> out/<id>_sfx.json
import json,sys
i=sys.argv[1];S=json.load(open(f'{i}.json'));T=json.load(open(f't/{i}.json'))
L=T['lines'];n=len(L);sfx=[[0.05,'pop']]
for k in range(1,n):
    s=L[k]['s'];J=(S['lines'][k] if k<len(S['lines']) else {});sc=J.get('scene','');fx=J.get('fx',[]);poses=[c.get('pose') for c in J.get('cast',[])]
    if k==n-1: sfx.append([s,'swell']);continue
    sfx.append([s-.12,'whoosh_short' if k%2 else 'whoosh_long'])
    if sc=='storm' or 'lightning' in fx: sfx.append([s,'STORM']);sfx.append([s+.2,'impact_hard'])
    if 'rays' in fx or 'glow' in fx or sc=='heaven': sfx.append([s+.15,'shimmer'])
    if 'scared' in poses: sfx.append([s+.1,'uhoh'])
    if 'lie' in poses: sfx.append([s+.4,'impact_hard'])
    if 'cheer' in poses or 'raise' in poses: sfx.append([s+.3,'chime_up'])
# word-timed action sounds (acts / hit words)
def wt(k,word):
    word=''.join(ch for ch in str(word).lower() if ch.isalpha() or ch=="'")
    for w in L[k].get('words',[]):
        if ''.join(ch for ch in w['w'].lower() if ch.isalpha() or ch=="'").startswith(word): return w['s']
    return None
SND={'throw':'whoosh_short','strike':'impact_hard','fall':'impact_hard','jump':'whoosh_short','shout':'impact_hard','recoil':'uhoh','appear':'shimmer','raise':'chime_up','cheer':'chime_up','kneel':'soft_chime','run':'whoosh_long'}
for k in range(1,n-1):
    J=(S['lines'][k] if k<len(S['lines']) else {})
    hs=J.get('hit',[]);hs=[hs] if isinstance(hs,str) else hs
    for h in hs:
        tt=wt(k,h)
        if tt is not None: sfx.append([tt,'impact_hard'])
    for c in J.get('cast',[]):
        for a in c.get('acts',[{'act':c['act'],'at':c.get('at')}] if c.get('act') else []):
            tt=wt(k,a['at']) if a.get('at') else L[k]['s']+.3
            if tt is None or a['act'] not in SND: continue
            off={'fall':.35,'throw':.05}.get(a['act'],0)
            if a['act']=='throw': sfx.append([tt-.2,'whoosh_short']);sfx.append([tt+.25,'impact_hard'])
            else: sfx.append([tt+off,SND[a['act']]])
sfx.append([L[-1]['e']+.5,'soft_chime'])
json.dump({'dur':T['dur']+3,'sfx':sfx},open(f'out/{i}_sfx.json','w'));print(len(sfx),'cues')
