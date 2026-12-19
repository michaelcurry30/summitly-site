# cue sheet mirroring index.html T (stick-4coffee)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: quit cold turkey — swipe, mug crash, drain, yawns, nods, sleep
cues += [C(1.0, 'whoosh_short', -12), C(1.5, 'file:clatter', -11), C(1.45, 'pop', -13), C(2.0, 'file:drain', -20), C(4.2, 'file:yawn', -9), C(5.6, 'file:yawn', -10),
         C(6.4, 'soft_tap', -16), C(7.5, 'soft_tap', -16), C(8.8, 'impact_hard', -8), C(8.9, 'uhoh', -11), C(9.6, 'file:snore', -6), C(12.2, 'file:snore', -8)]
# blue: energy drinks — can grab, slurp, toss per can, wired, crash
for k in range(6): a = 1.0 + k * 1.15; cues += [C(a, 'soft_tap', -15), C(a + .2, 'file:gulp', -12, pitch=k % 4), C(a + .75, 'whoosh_short', -17, pitch=4), C(a + 1.0, 'file:clatter', -17)]
cues += [C(4.4, 'file:charge', -14), C(5.6, 'file:charge', -14), C(7.0, 'pop', -12), C(8.7, 'uhoh', -10), C(9.5, 'whoosh_long', -12), C(9.7, 'impact_hard', -5), C(9.8, 'file:clatter', -9)]
# red: willpower — mug hops, sip?, snap, pot glug, jitters
cues += [C(a, 'pop', -15, pitch=k % 5) for k, a in enumerate([2.2, 3.3, 5.0, 6.0, 6.8, 7.4, 7.9])]
cues += [C(1.5, 'file:steam', -18), C(3.8, 'pop', -12), C(4.6, 'file:steam', -15), C(8.3, 'impact_soft', -8), C(8.35, 'whoosh_short', -12), C(8.7, 'file:pour', -8), C(9.0, 'file:slurp', -9), C(9.7, 'file:charge', -12), C(10.4, 'file:charge', -13)]
# purple: one less cup a week — sip + pop per cup, tick + chime per week
for k in range(4):
    for j in range(4 - k): a = 1.15 + k * 3.3 + j * .7; cues += [C(a + .1, 'file:slurp', -17), C(a + .3, 'pop', -14, pitch=j)]
    e = 1.15 + k * 3.3 + (3 - k) * .7 + .8; cues += [C(e, 'file:ding', -12), C(e + .02, 'soft_chime', -13, pitch=k)]
cues += [C(13.0, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 6)
