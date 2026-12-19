# cue sheet mirroring index.html T (stick-4snack)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: hide the chips — grab, drawer slam, glance, drawer open, crunch per bite, bag on head
cues += [C(1.0, 'file:rustle', -12), C(1.5, 'impact_soft', -12), C(1.55, 'file:click', -10), C(3.6, 'soft_tap', -16), C(4.4, 'pop', -12), C(5.4, 'file:creak', -14), C(5.8, 'file:rustle', -12)]
cues += [C(5.9 + .75 * k + .3, 'file:crunch', -12) for k in range(3)] + [C(7.6 + .4 * k + .15, 'file:crunch', -11) for k in range(3)]
cues += [C(8.8, 'file:rustle', -8), C(8.85, 'impact_soft', -8), C(8.9, 'uhoh', -10), C(9.6, 'file:rustle', -14), C(11.0, 'file:rustle', -16)]
# blue: no snacks — growls, hungry, pizza shimmer, chomp on the laptop
cues += [C(a, 'file:growl', -9 + k * .5) for k, a in enumerate([2.2, 3.4, 4.6, 5.8, 7.0, 8.0])]
cues += [C(5.0, 'pop', -12), C(7.2, 'shimmer', -10), C(7.25, 'swell', -14), C(9.0, 'whoosh_short', -12), C(9.05, 'file:crunch', -6), C(9.1, 'file:crack', -6), C(9.12, 'impact_hard', -7), C(9.35, 'pop', -11), C(9.4, 'uhoh', -10)]
# red: willpower — jar hops, one cookie?, snap, crunch storm, all gone
cues += [C(a, 'pop', -15, pitch=k % 5) for k, a in enumerate([2.2, 3.3, 5.0, 6.0, 6.8, 7.4, 7.9])]
cues += [C(3.8, 'pop', -12), C(8.3, 'impact_soft', -8), C(8.35, 'whoosh_short', -12)] + [C(8.6 + k * .32, 'file:crunch', -12) for k in range(5)] + [C(10.2, 'pop', -11), C(10.25, 'uhoh', -11)]
# purple: keep fruit — grab, bite, chime + tick per fruit
for k in range(5):
    c = 1.0 + k * 2.6
    cues += [C(c, 'soft_tap', -15), C(c + .5, 'file:crunch', -15), C(c + 1.0, 'file:crunch', -16), C(c + 1.35, 'file:ding', -12), C(c + 1.37, 'soft_chime', -13, pitch=k % 5), C(c + 1.4, 'pop', -14, pitch=k)]
cues += [C(13.5, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 6)
