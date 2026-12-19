# cue sheet mirroring index.html T (stick-4posture)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: gaming chair — comfy sigh, a creak per notch, slides off, thud
cues += [C(1.0, 'whoosh_short', -15, pitch=-3), C(1.15, 'pop', -12)] + [C(2.4 + k, 'file:creak', -14) for k in range(7)]
cues += [C(8.4, 'pop', -12), C(8.9, 'whoosh_long', -11), C(9.2, 'impact_hard', -6), C(9.25, 'uhoh', -11), C(9.4, 'file:clatter', -14)]
# blue: super straight — pop on perfect, tense taps, stiff, crack, slump
cues += [C(1.4, 'pop', -12), C(1.5, 'soft_chime', -14)] + [C(2.0 + k * 1.0, 'soft_tap', -17) for k in range(7)]
cues += [C(5.0, 'fizz', -15), C(6.4, 'pop', -12), C(9.3, 'file:crack', -4), C(9.35, 'impact_hard', -8), C(9.45, 'uhoh', -10)]
# red: ignore it — notification per pop, back locks, bent hobble
cues += [C(1.3 + k * .95, 'notif_ding', -16, pitch=k % 3) for k in range(7)]
cues += [C(8.3, 'file:crack', -5), C(8.32, 'impact_soft', -8), C(8.4, 'uhoh', -10), C(8.5, 'whoosh_short', -14), C(8.75, 'file:clatter', -15)] + [C(9.6 + k * .6, 'soft_tap', -16) for k in range(8)]
# purple: stand up every hour — alarm ring, whoosh up, stretch, sit, tick
for k in range(4):
    c = 1.0 + k * 3.3
    cues += [C(c + 2.0, 'file:alarm', -16), C(c + 2.1, 'whoosh_short', -14, pitch=3), C(c + 2.3, 'swell', -18), C(c + 3.0, 'impact_soft', -16), C(c + 3.05, 'file:ding', -12), C(c + 3.08, 'soft_chime', -13, pitch=k)]
cues += [C(13.6, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
