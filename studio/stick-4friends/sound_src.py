# cue sheet mirroring index.html T (stick-4friends)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: wait for them to text — clock ticks, phone buzz, grab, JUST AN AD, ANY DAY NOW, rain on the lonely cloud
cues += [C(1.0 + k * 1.0, 'file:tick', -22) for k in range(8)]
cues += [C(3.6, 'file:alarm', -22), C(4.0, 'whoosh_short', -16), C(4.3, 'pop', -12), C(4.35, 'uhoh', -14), C(6.4, 'pop', -13)]
cues += [C(8.6, 'impact_soft', -10), C(8.7, 'uhoh', -11), C(8.8, 'pop', -12), C(9.0, 'file:drain', -16)]
# blue: text everyone — send whooshes, ding flood speeding up, HEY ALL / SO MANY / HELP
cues += [C(1.2 + k * .2, 'ui_tap', -24) for k in range(38)] + [C(1.2 + k * .4, 'whoosh_short', -24, pitch=k % 4) for k in range(20)]
cues += [C(3.4 + k * .3 * .93 ** k, 'notif_ding', -21, pitch=k % 3) for k in range(22)]
cues += [C(1.6, 'pop', -13), C(6.0, 'pop', -13), C(9.3, 'impact_hard', -9), C(9.35, 'pop', -11), C(9.4, 'uhoh', -11), C(9.5, 'file:clatter', -14)]
# red: just like their posts — double-tap pops, LIKE / SO CLOSE, WHO? message, WAIT WHAT
cues += [C(1.3 + k * .45, 'pop', -22, pitch=k % 4) for k in range(19) if 1.3 + k * .45 + 1.0 <= 10.0]
cues += [C(1.6, 'pop', -13), C(5.4, 'pop', -13), C(10.0, 'notif_ding', -10), C(10.0, 'impact_hard', -9), C(10.1, 'uhoh', -10), C(10.2, 'pop', -11), C(10.35, 'file:clatter', -14)]
# purple: one text every day — send, heart reply chime, tick
for d in [1.0 + k * 1.3 for k in range(9)] + [13.3]:
    cues += [C(d, 'ui_tap', -16), C(d + .05, 'whoosh_short', -20), C(d + .55, 'notif_ding', -18), C(d + 1.0, 'soft_chime', -13)]
cues += [C(13.3, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
