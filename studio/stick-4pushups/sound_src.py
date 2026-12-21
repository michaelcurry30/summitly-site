# cue sheet mirroring index.html T (stick-4pushups)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: 100 on day one — a tick per counted rep, EASY!, slow grunts, SO TIRED, flop
hF, hR, hT, hS, hFl = 1.3, 2, 5.2, .45, 8.6
n0 = round((hT - hF) * hR / .9)
cues += [C(hF + (k + .5) * .9 / hR, 'ui_tap', -15, pitch=k % 4) for k in range(n0)]
cues += [C(hT + (k + .5) * .9 / hS, 'file:grunt', -12) for k in range(int((hFl - hT) * hS / .9 + .5))]
cues += [C(2.0, 'pop', -13), C(6.2, 'pop', -14), C(8.6, 'uhoh', -11), C(8.7, 'file:thud', -5), C(8.72, 'impact_soft', -9)]
# blue: wait to feel strong — sit (couch creak), scroll taps, TOMORROW / MONDAY, a buzz per crossed-out day, snore
cues += [C(1.1, 'file:creak', -14), C(2.0, 'pop', -13), C(5.0, 'pop', -13)] + [C(1.6 + k * .6, 'file:xmark', -20) for k in range(12)]
cues += [C(8.8, 'file:yawn', -12)] + [C(9.6 + k * 1.5, 'file:snore', -15) for k in range(4)]
# red: super fast — a swish per sloppy rep, FASTER!, back crack, OW
cues += [C(1.3 + k * .9 / 3.4, 'file:swish', -20, pitch=k % 3) for k in range(int((8.3 - 1.3) * 3.4 / .9))]
cues += [C(2.2, 'pop', -13), C(8.3, 'file:crack', -5), C(8.32, 'impact_hard', -8), C(8.4, 'uhoh', -10), C(8.45, 'pop', -12)]
# purple: one clean rep a day — soft grunt, tick chime, calendar tap
for k in range(11):
    d = 1.0 + k * 1.1; cues += [C(d + .5, 'soft_tap', -16), C(d + 1.0, 'soft_chime', -14, pitch=k % 3), C(d + 1.02, 'ui_tap', -18)]
cues += [C(13.3, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
