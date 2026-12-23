# cue sheet mirroring index.html T (stick-4inbox)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: read every single email — typing, letters to the pile, notif dings speeding up, SO MANY, nodding, snore
cues += [C(1.0 + k * .8, 'file:rustle', -17) for k in range(10)] + [C(1.0 + k * .45, 'notif_ding', -24, pitch=k % 3) for k in range(17)]
cues += [C(5.6, 'pop', -13), C(7.4, 'file:yawn', -12), C(8.6, 'impact_soft', -10), C(8.7, 'uhoh', -12), C(9.0, 'file:snore', -6), C(11.5, 'file:snore', -8)]
# blue: ignore the badge — phone taps, buzzing laptop, LATER / HAHA, BOOM
cues += [C(1.0, 'ui_tap', -15)] + [C(1.0 + k * .6, 'file:tick', -22) for k in range(13)] + [C(3.0, 'pop', -13), C(5.4, 'pop', -13)]
cues += [C(a, 'file:alarm', -20) for a in (4.2, 5.6, 7.0, 7.8)]
cues += [C(8.6, 'flare', -8), C(8.6, 'impact_hard', -8), C(8.65, 'file:shatter', -12), C(8.7, 'pop', -11), C(8.8, 'uhoh', -11), C(9.4, 'file:steam', -15)]
# red: delete everything — DELETE ALL, slam, whoosh into the bin, DONE, ticket twinkle, MY TICKETS
cues += [C(1.2, 'pop', -13), C(2.0, 'impact_hard', -9), C(2.05, 'file:click', -8)] + [C(2.1 + k * .05, 'whoosh_short', -20, pitch=k % 4) for k in range(8)] + [C(2.6, 'file:bagthud', -14)]
cues += [C(3.0, 'pop', -12), C(3.0, 'chime_up', -16), C(7.8, 'shimmer', -11), C(7.8, 'file:ding', -14), C(8.6, 'pop', -11), C(8.65, 'impact_soft', -9), C(8.7, 'uhoh', -10)]
# purple: a little every morning — 3 letters in, quick typing, inbox zero chime
for k in range(9):
    d = 1.0 + k * 1.3; cues += [C(d - .3, 'notif_ding', -21, pitch=k % 3), C(d, 'file:click', -18), C(d + .2, 'file:click', -19), C(d + .4, 'file:click', -19), C(d + .6, 'soft_chime', -13, pitch=k % 5)]
cues += [C(13.3, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
