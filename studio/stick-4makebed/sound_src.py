# cue sheet mirroring index.html T (stick-4makebed)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: make it perfect — smoothing rustles, ALMOST, ruler taps, NOT PERFECT, tug strain, rip, fall, wrapped, HELP
cues += [C(1.0 + k * .4, 'file:brush', -20) for k in range(6)] + [C(2.4, 'pop', -14)] + [C(3.5 + k * .5, 'soft_tap', -17, pitch=k % 3) for k in range(4)]
cues += [C(5.2, 'pop', -13)] + [C(5.4 + k * .3, 'file:brush', -17) for k in range(4)] + [C(6.6, 'file:grunt', -12), C(7.3, 'file:grunt', -11), C(7.9, 'file:rip', -10)]
cues += [C(8.2, 'whoosh_short', -11), C(8.2, 'file:fwump', -10), C(8.7, 'file:thud', -6), C(8.72, 'impact_soft', -8), C(8.9, 'pop', -11), C(8.95, 'uhoh', -11)]
# blue: jump back in — quick smooth, DONE!, yawn, flop into bed (boing), 5 MIN, snores, alarm rings and rings, LATE!!
cues += [C(1.0 + k * .3, 'file:brush', -19) for k in range(3)] + [C(2.0, 'chime_up', -15), C(2.0, 'pop', -13), C(2.8, 'file:yawn', -11), C(3.85, 'file:boing', -11), C(4.2, 'pop', -14)]
cues += [C(5.0, 'file:fwump', -13)] + [C(5.6 + k * 1.4, 'file:snore', -15) for k in range(2)] + [C(7.2 + k * .95, 'file:alarm', -15) for k in range(2)]
cues += [C(8.8, 'file:alarm', -10), C(8.85, 'impact_hard', -10), C(8.9, 'uhoh', -10)] + [C(9.8 + k * 1.5, 'file:snore', -16) for k in range(3)]
# red: never bother — WHO CARES, a whoosh + soft thump per toss, MY KEYS, digging, sock lands on the head, UGH
cues += [C(1.4, 'pop', -13)] + [C(2.0 + k * .42 - .1, 'whoosh_short', -21, pitch=2) for k in range(11)] + [C(2.0 + k * .42 + .35, 'file:fwump', -21) for k in range(11)]
cues += [C(6.9, 'pop', -12), C(6.92, 'notif_ding', -16)] + [C(7.0 + k * .12, 'file:rustle', -17) for k in range(11)] + [C(8.6, 'file:boing', -11), C(8.62, 'impact_soft', -9), C(8.7, 'pop', -11), C(8.75, 'uhoh', -11)]
# purple: right when you wake up — fwump, smooth, sparkle, tick
for k in range(11):
    d = 1.0 + k * 1.1; cues += [C(d, 'file:fwump', -17), C(d + .2, 'file:brush', -19), C(d + .6, 'shimmer', -19), C(d + .72, 'soft_chime', -14, pitch=k % 3)]
cues += [C(13.4, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
