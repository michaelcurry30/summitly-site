# cue sheet mirroring index.html T (stick-4dishes)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: let it pile up — a clink per plate, LATER!, phone taps, TOMORROW!, wobble, UH OH, crash
cues += [C(1.1 + k * .5 + .2, 'file:clink', -17 + k * .4) for k in range(14)]
cues += [C(1.6, 'pop', -13), C(2.6, 'ui_tap', -16), C(5.0, 'pop', -13), C(7.9, 'uhoh', -10), C(7.9, 'fizz', -16)]
cues += [C(8.7, 'whoosh_short', -11), C(8.9, 'file:shatter', -5), C(8.92, 'impact_hard', -9), C(9.3, 'file:clatter', -10)]
# blue: soak it forever — splash, SOAK IT, stink, flies, EWWW, faint
cues += [C(1.3, 'file:splash', -9), C(1.4, 'pop', -13), C(3.0, 'pop', -15), C(5.4, 'pop', -15), C(2.8, 'file:stink', -16)]
cues += [C(3.4 + k * .65, 'file:fly', -22 + k * .5) for k in range(7)] + [C(4.8, 'soft_tap', -14), C(6.4, 'file:stink', -13)]
cues += [C(8.3, 'file:stink', -7), C(8.4, 'pop', -11), C(8.45, 'uhoh', -10), C(8.9, 'impact_soft', -6)] + [C(10.0 + k * 1.4, 'file:fly', -20) for k in range(3)]
# red: paper plates only — whoosh per toss, rustle in the bin, coins for new packs, bags thud, avalanche
for k in range(11):
    a = 1.25 + k * .6; cues += [C(a, 'whoosh_short', -20, pitch=3), C(a + .38, 'file:rustle', -16)]
cues += [C(3.8, 'file:cashreg', -12), C(3.6, 'pop', -14), C(6.2, 'file:cashreg', -12)] + [C(5.6 + k * .45 + .3, 'file:bagthud', -12) for k in range(6)]
cues += [C(8.6, 'whoosh_long', -11), C(8.9, 'file:bagthud', -6), C(8.92, 'impact_hard', -8), C(9.0, 'pop', -11), C(9.05, 'uhoh', -11)]
# purple: wash as you go — scrub, squeak, clink onto the clean stack, chime per tick
for k in range(11):
    d = 1.0 + k * 1.1; cues += [C(d, 'file:brush', -18), C(d + .6, 'file:squeak', -16), C(d + 1.0, 'file:clink', -16), C(d + .82, 'soft_chime', -14, pitch=k % 3)]
cues += [C(13.4, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
