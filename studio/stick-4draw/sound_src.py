# cue sheet mirroring index.html T (stick-4draw)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: copy a masterpiece — scribbles, crumples, tosses, I QUIT + pencil snap
cues += [C(1.0, 'shimmer', -16)]
for a, b in [(1.0, 2.8), (3.7, 5.0), (5.9, 7.0)]:
    x = a
    while x < b - .2: cues.append(C(x, 'file:scribble', -16)); x += .45
for a in (2.8, 5.0, 7.0): cues += [C(a + .05, 'file:rustle', -12), C(a + .1, 'pop', -14), C(a + .5, 'whoosh_short', -18), C(a + .9, 'file:thud', -20)]
cues += [C(1.9, 'ui_tap', -18), C(8.5, 'file:crack', -8), C(8.55, 'impact_hard', -10), C(8.6, 'pop', -11), C(8.7, 'uhoh', -11)]
# blue: buy all the supplies — pop + ding per item, wobble creak, topple clatter, fall, thud
for k, a in enumerate((1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4)): cues += [C(a, 'pop', -15, pitch=k % 4), C(a + .05, 'file:ding', -22)]
cues += [C(1.8, 'pop', -13), C(5.0, 'pop', -13), C(7.6, 'file:creak', -14), C(7.9, 'pop', -13), C(8.5, 'file:clatter', -9), C(8.5, 'whoosh_short', -12), C(8.85, 'file:thud', -8), C(8.87, 'impact_soft', -9), C(8.95, 'pop', -11), C(9.0, 'uhoh', -11)]
cues += [C(9.4 + k * .9, 'file:tick', -24) for k in range(5)]
# red: wait for inspiration — clock ticks, bulb flickers, SOON / ALMOST, bulb pops, snore
cues += [C(1.2 + k * .6, 'file:tick', -22) for k in range(13)]
for a in (2.4, 4.6, 6.8): cues += [C(a, 'file:click', -12), C(a + .05, 'file:bloop', -16), C(a + .3, 'file:click', -14)]
cues += [C(3.0, 'pop', -13), C(5.2, 'pop', -13), C(8.6, 'file:shatter', -11), C(8.62, 'impact_hard', -11), C(8.7, 'pop', -11), C(8.8, 'uhoh', -11), C(10.0, 'file:snore', -6), C(12.0, 'file:snore', -8)]
# purple: one doodle a day — short scribble, whoosh to the wall, pin, chime
for k in range(9):
    d = 1.0 + k * 1.3; cues += [C(d, 'file:scribble', -18), C(d + .7, 'whoosh_short', -21), C(d + 1.05, 'soft_tap', -14), C(d + 1.05, 'soft_chime', -14, pitch=k % 5)]
cues += [C(13.3, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 5)
