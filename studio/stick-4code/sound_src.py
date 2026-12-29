# cue sheet mirroring index.html T (stick-4code)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: buy all the courses — click BUY, cash register, box whoosh + thud, SALE / ONE MORE / UMM, the pile topples
for k in range(12):
    b = 1.2 + k * .6; cues += [C(b - .16, 'file:click', -14), C(b, 'file:coin', -20), C(b, 'whoosh_short', -22, pitch=k % 4), C(b + .45, 'file:thud', -18)]
cues += [C(2.0, 'file:cashreg', -14), C(4.6, 'pop', -13), C(6.6, 'pop', -13)]
cues += [C(8.6, 'file:creak', -12), C(9.05, 'impact_hard', -8), C(9.1, 'file:clatter', -12), C(8.7, 'pop', -11), C(8.8, 'uhoh', -11)]
# blue: huge app on day one — fast typing, error blips speeding up, MY APP / ERROR, alarm, BOOM
cues += [C(1.0 + k * .25, 'file:click', -22) for k in range(33)] + [C(2.4 + k * (.6 * .9 ** k), 'file:xmark', -24) for k in range(14)]
cues += [C(2.2, 'pop', -13), C(5.6, 'pop', -13)] + [C(a, 'file:alarm', -20) for a in (6.4, 7.4, 8.4)]
cues += [C(9.3, 'flare', -8), C(9.3, 'impact_hard', -8), C(9.35, 'file:shatter', -12), C(9.4, 'pop', -11), C(9.5, 'uhoh', -11), C(10.1, 'file:steam', -15)]
# red: copy and paste it all — paste slams, PASTE / EASY, relax, run, bugs skitter out, IT BROKE
cues += [C(1.0 + k * .5 + .3, 'file:click', -10) for k in range(6)] + [C(1.0 + k * .5 + .32, 'pop', -22, pitch=k % 4) for k in range(6)]
cues += [C(1.3, 'pop', -13), C(4.3, 'pop', -13), C(4.3, 'chime_up', -18), C(7.14, 'file:click', -10)]
cues += [C(10.0, 'file:xmark', -10), C(10.0, 'impact_soft', -9), C(10.05, 'uhoh', -10), C(10.1, 'pop', -11)] + [C(10.0 + k * .25, 'file:squeak', -18) for k in range(6)]
# purple: a little every day — short typing, green check chime; POWER: the app pops out
for d in [1.0 + k * 1.3 for k in range(9)] + [13.3]:
    cues += [C(d, 'file:click', -18), C(d + .2, 'file:click', -19), C(d + .4, 'file:click', -19), C(d + .6, 'soft_chime', -13)]
cues += [C(13.3, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
