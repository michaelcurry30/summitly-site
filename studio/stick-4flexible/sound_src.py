# cue sheet mirroring index.html T (stick-4flexible)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: splits on day one — stretch, a creak per notch lower, OUCH (rip), topples, thud
cues += [C(1.0, 'whoosh_short', -15, pitch=2), C(1.2, 'pop', -12)] + [C(2.6 + k * .8, 'file:creak', -15) for k in range(8)]
cues += [C(4.0, 'pop', -13), C(6.0, 'pop', -13), C(8.4, 'file:rip', -8), C(8.42, 'impact_soft', -8), C(8.5, 'uhoh', -10), C(8.9, 'whoosh_long', -11), C(9.05, 'impact_hard', -7), C(9.2, 'file:clatter', -15)]
# blue: watch videos only — plop on the couch, save after save, yawn, phone drops, snores
cues += [C(1.05, 'impact_soft', -13)] + [c for k in range(7) for c in (C(1.6 + k * .9, 'pop', -14, pitch=k % 3), C(1.62 + k * .9, 'notif_ding', -17, pitch=k % 3))]
cues += [C(7.8, 'file:yawn', -13), C(9.1, 'file:clatter', -14), C(9.3, 'impact_soft', -14)] + [C(9.6 + k * 1.5, 'file:snore', -15) for k in range(4)]
# red: bounce really hard — a boing per bounce (louder), HARDER pop, back locks, hobble taps
cues += [C(1.35 + k * .7, 'file:boing', -18 + min(k, 6), pitch=0) for k in range(10)]
cues += [C(4.4, 'pop', -12), C(8.35, 'file:crack', -4), C(8.37, 'impact_hard', -8), C(8.45, 'uhoh', -10)] + [C(9.6 + k * .6, 'soft_tap', -16) for k in range(8)]
# purple: gentle every day — soft swish per stretch, ding + chime on each calendar tick, easy deep stretch
for k in range(12):
    d = 1.0 + k * 1.0
    cues += [C(d, 'whoosh_short', -18, pitch=3), C(d + .85, 'file:ding', -14), C(d + .87, 'soft_chime', -15, pitch=k % 3)]
cues += [C(13.0, 'swell', -14), C(13.4, 'pop', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
