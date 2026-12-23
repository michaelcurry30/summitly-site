# cue sheet mirroring index.html T (stick-4trash)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: let it overflow — tosses land, STILL FITS, stink, flies, slide, EW + gag
for k, a in enumerate((1.0, 1.9, 2.8, 3.7, 4.6, 5.5, 6.4, 7.3)): cues += [C(a + .45, 'whoosh_short', -20, pitch=4), C(a + .8, 'file:clink' if k % 2 else 'file:rustle', -15)]
cues += [C(3.0, 'pop', -13), C(4.0, 'file:stink', -14), C(5.4, 'file:fly', -14), C(6.6, 'file:fly', -16), C(8.3, 'file:clatter', -10), C(8.8, 'impact_soft', -12), C(8.6, 'pop', -11), C(8.65, 'uhoh', -11), C(8.7, 'file:grunt', -10)]
cues += [C(9.6 + k * 1.2, 'file:fly', -19) for k in range(4)]
# blue: stomp it down — stomp thuds, IT FITS / COME ON, creaks, BURST, peel splat
for a in (1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4): cues += [C(a + .43, 'file:bagthud', -10), C(a + .45, 'impact_soft', -17)]
cues += [C(2.6, 'pop', -13), C(5.8, 'pop', -13), C(6.2, 'file:creak', -14), C(7.2, 'file:creak', -12)]
cues += [C(8.4, 'file:splash', -9), C(8.4, 'impact_hard', -8), C(8.45, 'file:clatter', -10), C(8.5, 'pop', -11), C(8.6, 'uhoh', -11), C(8.9, 'file:boing', -10), C(9.0, 'file:stink', -14), C(9.8, 'whoosh_short', -18)]
# red: carry 10 bags — bag pick-ups, ONE TRIP, wobble, fall, bags thump
for k in range(10): cues.append(C(1.0 + k * .55 + .27, 'file:bagthud', -16))
cues += [C(1.6, 'pop', -13), C(6.4, 'file:creak', -17), C(7.4, 'pop', -12), C(7.5, 'file:creak', -13), C(8.4, 'whoosh_short', -11)]
cues += [C(8.8, 'file:thud', -8), C(8.82, 'impact_hard', -9), C(8.9, 'pop', -11), C(9.0, 'uhoh', -11)] + [C(8.95 + k * .06, 'file:bagthud', -14) for k in range(5)]
# purple: one bag every night — lift, toss, lid clank, check chime
for k in range(9):
    d = 1.0 + k * 1.3; cues += [C(d + .35, 'file:rustle', -19), C(d + .62, 'whoosh_short', -20), C(d + .95, 'file:bagthud', -15), C(d + 1.0, 'soft_chime', -13, pitch=k % 5)]
cues += [C(13.3, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
