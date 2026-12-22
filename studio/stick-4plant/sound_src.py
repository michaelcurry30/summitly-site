# cue sheet mirroring index.html T (stick-4plant)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: water it all day long — pours, LOVE YOU, drips, MORE WATER, slip + splash, OOPS
for a in (1.0, 3.0, 4.6, 6.2): cues += [C(a + .1, 'file:pour', -15), C(a + .6, 'file:pour', -17)]
cues += [C(1.4, 'pop', -13)] + [C(2.6 + k * .66, 'file:bloop', -22, pitch=k % 3) for k in range(9)] + [C(6.4, 'pop', -12)]
cues += [C(8.4, 'file:squeak', -11), C(8.45, 'whoosh_short', -12), C(8.75, 'file:splash', -8), C(8.77, 'impact_soft', -9), C(8.95, 'pop', -11), C(9.0, 'uhoh', -11), C(9.2, 'file:clink', -14)]
# blue: forget it's there — phone taps, notifs, HAHA, leaves drop, OH NO
cues += [C(1.0, 'ui_tap', -15)] + [C(a, 'notif_ding', -16) for a in (1.6, 3.8, 6.4)] + [C(a, 'pop', -13) for a in (2.6, 5.2)]
cues += [C(2.5 + (k + 1) * 5.7 / 5 + .7, 'file:rustle', -18) for k in range(5)]
cues += [C(8.6, 'impact_hard', -11), C(8.75, 'pop', -11), C(8.8, 'uhoh', -11)]
# red: sun lamp — button clicks, lamp hum, MORE SUN, MAX, sizzle, fire, TOO HOT
cues += [C(a + .1, 'file:click', -12) for a in (1.0, 2.0, 3.2, 4.4, 5.6)] + [C(a + .15, 'charge', -18) if False else C(a + .15, 'file:charge', -17) for a in (1.0, 2.0, 3.2, 4.4, 5.6)]
cues += [C(2.0, 'pop', -13), C(5.6, 'pop', -12), C(6.6, 'file:sizzle', -15), C(7.5, 'file:sizzle', -13)]
cues += [C(8.3, 'flare', -8), C(8.3, 'impact_hard', -10), C(8.45, 'pop', -11), C(8.5, 'uhoh', -11), C(9.0, 'file:sizzle', -12), C(10.0, 'file:steam', -14)]
# purple: a little water each day — short pour, sparkle, chime
for k in range(11):
    d = 1.0 + k * 1.1; cues += [C(d + .1, 'file:pour', -21), C(d + .5, 'shimmer', -20), C(d + .6, 'soft_chime', -14, pitch=k % 3)]
cues += [C(13.4, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
