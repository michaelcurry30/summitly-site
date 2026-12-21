#!/usr/bin/env python3
"""Build a STAIRS video project (Discipline vs Distraction staircase) from a spec.
usage: python3 make_stairs.py <project> <spec.json>
spec: {"hook","sub","items":[{"k":prop,"label":TEXT} x4],"lesson1","lesson2","cta", optional "hero","villain","wm"}
props: phone tv food snooze game soda monday notif shop couch later candy
"""
import json,sys,os,shutil
p,sp=sys.argv[1],sys.argv[2]
spec=json.load(open(sp))
assert len(spec['items'])==4 and len({i['k'] for i in spec['items']})==4
assert 'free' not in json.dumps(spec).lower()
os.makedirs(p,exist_ok=True)
if not os.path.islink(f'{p}/kit'): os.symlink('../kit',f'{p}/kit')
t=open('stairs-template.html').read().replace('/*SPEC*/{}',json.dumps(spec,ensure_ascii=False))
open(f'{p}/index.html','w').write(t)
if os.path.abspath(sp)!=os.path.abspath(f'{p}/spec.json'): shutil.copy(sp,f'{p}/spec.json')
shutil.copy('stairs-sound.json',f'{p}/sound.json')
print('built',p)
