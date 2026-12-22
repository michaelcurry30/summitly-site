# cue sheet mirroring index.html T (stick-4laundry)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: wait till it's all dirty — LATER, a whoosh + fwump per toss, NOTHING CLEAN, pile avalanche, HELP
cues += [C(1.2, 'pop', -13)] + [C(1.8 + k * .45 - .1, 'whoosh_short', -21, pitch=2) for k in range(11)] + [C(1.8 + k * .45 + .35, 'file:fwump', -20) for k in range(11)]
cues += [C(6.9, 'pop', -12), C(6.92, 'uhoh', -15)] + [C(8.5 + k * .08, 'file:rustle', -14) for k in range(6)]
cues += [C(8.9, 'file:fwump', -8), C(8.9, 'impact_soft', -9), C(9.0, 'pop', -11), C(9.05, 'uhoh', -11)]
# blue: cram it all in — stuffing, IT FITS, rumble/shake, foam fizz, boom, wreck, NOOO
cues += [C(1.0 + k * .55, 'file:fwump', -18) for k in range(9)] + [C(3.0, 'pop', -13), C(3.02, 'chime_up', -17)]
cues += [C(4.6 + k * .35, 'file:clatter', -19 + k * .4) for k in range(12)] + [C(5.6, 'fizz', -14), C(7.0, 'fizz', -12)]
cues += [C(8.8, 'impact_hard', -6), C(8.8, 'file:shatter', -10), C(8.82, 'file:splash', -9), C(9.15, 'file:thud', -9), C(9.1, 'pop', -11), C(9.15, 'uhoh', -11)]
cues += [C(10.0 + k * 1.6, 'fizz', -20) for k in range(4)]
# red: wear it one more day — pick up, sniff, STILL GOOD, drape, stink, flies buzz, EW, faint
cues += [C(1.0, 'file:swish', -16), C(1.5, 'file:breath', -14), C(2.3, 'pop', -13), C(3.2, 'file:swish', -17), C(3.6, 'file:stink', -16)]
cues += [C(a, 'file:fly', -17) for a in (4.4, 5.6, 6.8)] + [C(a + 1.0, 'file:fly', -20) for a in (4.4, 5.6, 6.8)]
cues += [C(7.6, 'file:breath', -12), C(7.8, 'pop', -11), C(7.82, 'file:squeak', -15), C(8.6, 'whoosh_short', -12), C(8.95, 'file:thud', -8), C(8.97, 'impact_soft', -9), C(9.05, 'uhoh', -11)]
cues += [C(10.0 + k * 1.5, 'file:fly', -21) for k in range(4)]
# purple: one small load a week — toss in, short spin, folded on top, chime
for k in range(11):
    d = 1.0 + k * 1.1; cues += [C(d + .1, 'file:swish', -19), C(d + .4, 'file:clink', -21), C(d + .6, 'file:fwump', -21), C(d + .75, 'soft_chime', -14, pitch=k % 3)]
cues += [C(13.4, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 6)
