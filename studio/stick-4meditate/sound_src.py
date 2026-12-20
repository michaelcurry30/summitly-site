# cue sheet mirroring index.html T (stick-4meditate)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = [C(1.0, 'file:gong', -9)]
# yellow: two hours — clock ticks, bored sigh, SO LONG, yawn, nods, tips over, snores
cues += [C(1.5 + k * .5, 'file:tick', -21) for k in range(14)] + [C(3.2, 'file:yawn', -15), C(4.4, 'pop', -13), C(5.8, 'file:yawn', -13)]
cues += [C(8.6, 'whoosh_short', -12), C(8.9, 'impact_soft', -7), C(9.0, 'uhoh', -12)] + [C(9.6 + k * 1.5, 'file:snore', -15) for k in range(4)]
# blue: phone by your side — buzz buzz buzz, grab, ONE SEC, notification flood, stressed
cues += [C(a, 'notif_ding', -13, pitch=k) for k, a in enumerate([1.6, 2.5, 3.3])] + [C(2.6, 'soft_tap', -15), C(4.0, 'whoosh_short', -13), C(4.2, 'pop', -13)]
cues += [C(4.6 + k * .5, 'notif_ding', -16, pitch=k % 3) for k in range(8)] + [C(8.5, 'impact_hard', -9), C(8.55, 'uhoh', -10), C(8.6, 'pop', -12)]
# red: force an empty mind — a bloop per thought cloud (faster, louder), burst, AAAH
cues += [C(1.4 + k * .8, 'file:bloop', -16 + k * .6, pitch=k % 3) for k in range(9)] + [C(5.0, 'fizz', -17)]
cues += [C(8.8, 'impact_hard', -6), C(8.82, 'whoosh_short', -10), C(8.9, 'pop', -10), C(8.95, 'uhoh', -10)]
# purple: two minutes every day — breath, ding + chime per calendar tick
for k in range(12):
    d = 1.0 + k * 1.0
    cues += [C(d, 'file:breath', -18), C(d + .85, 'file:ding', -14), C(d + .87, 'soft_chime', -15, pitch=k % 3)]
cues += [C(13.6, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
