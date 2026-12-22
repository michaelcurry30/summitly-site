# cue sheet mirroring index.html T (stick-4language)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: memorize the dictionary — page flips, cards fly, crumple, jitter, TOO MUCH, cards scatter, asleep
cues += [C(1.0 + k * .5, 'file:rustle', -21) for k in range(12)] + [C(1.1, 'pop', -14)]
cues += [C(1.2 + k * .62 + .38, 'file:swish', -21) for k in range(10)]
cues += [C(3.7, 'file:rustle', -14), C(4.6, 'whoosh_short', -18, pitch=2), C(6.4, 'file:squeak', -16)]
cues += [C(7.6, 'pop', -12), C(7.62, 'impact_soft', -10), C(7.7, 'file:shatter', -16), C(7.7, 'whoosh_short', -12), C(8.8, 'file:thud', -9), C(8.85, 'uhoh', -11)]
cues += [C(9.6 + k * 1.5, 'file:snore', -16) for k in range(4)]
# blue: wait for the big trip — relax, days crossed out, grab suitcase, local walks in, BONJOUR, HUH, suitcase drops
cues += [C(1.0, 'file:fwump', -14), C(1.5, 'pop', -14)] + [C(1.3 + k * .72, 'file:xmark', -18) for k in range(8)]
cues += [C(4.2, 'file:yawn', -13), C(6.8, 'file:creak', -15), C(7.35, 'file:bagthud', -14), C(7.3, 'chime_up', -16), C(7.3, 'pop', -14)]
cues += [C(7.6 + k * .45, 'soft_tap', -19, pitch=k % 3) for k in range(2)] + [C(8.15, 'pop', -12), C(8.17, 'file:doorbell', -17)]
cues += [C(9.3, 'impact_hard', -11), C(9.5, 'pop', -11), C(9.52, 'uhoh', -11), C(9.6, 'file:bagthud', -9)]
# red: translator app — pick up, EASY, taps, battery drain, DEAD
cues += [C(1.0, 'ui_tap', -14), C(2.2, 'pop', -13), C(2.2, 'chime_up', -17)] + [C(3.4 + k * .6, 'ui_tap', -21, pitch=k % 3) for k in range(5)]
cues += [C(6.6 + k * .35, 'file:click', -18) for k in range(5)] + [C(7.6, 'file:alarm', -20)]
cues += [C(8.4, 'file:drain', -9), C(8.55, 'impact_soft', -9), C(8.6, 'pop', -11), C(8.65, 'uhoh', -11)]
# purple: a few words every day — card pickup, write, chime per day, HOLA
for k in range(11):
    d = 1.0 + k * 1.1; cues += [C(d, 'file:swish', -18), C(d + .5, 'file:brush', -22), C(d + .75, 'soft_chime', -14, pitch=k % 3)]
cues += [C(12.0, 'pop', -12), C(12.02, 'chime_up', -16), C(13.4, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
