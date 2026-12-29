# cue sheet mirroring index.html T (stick-4book)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: tell everyone — phone taps, hearts (pops), MY BOOK / BESTSELLER / SO FAMOUS, ZERO PAGES?! panic, phone drops
cues += [C(1.0, 'ui_tap', -15)] + [C(1.3 + k * .5, 'pop', -24, pitch=k % 4) for k in range(13)]
cues += [C(2.0, 'pop', -13), C(4.4, 'pop', -13), C(6.4, 'pop', -13)]
cues += [C(8.6, 'impact_hard', -9), C(8.65, 'uhoh', -10), C(8.7, 'pop', -11), C(8.9, 'file:clatter', -14)]
# blue: all in one night — frantic typing, pages flying, NO SLEEP / FASTER, yawn, asleep
cues += [C(1.0 + k * .25, 'file:click', -22) for k in range(33)] + [C(1.2 + k * .35, 'whoosh_short', -24, pitch=k % 4) for k in range(23)]
cues += [C(3.0, 'pop', -13), C(5.6, 'pop', -13), C(8.2, 'file:yawn', -12), C(9.3, 'impact_soft', -10), C(9.4, 'uhoh', -12), C(9.8, 'file:snore', -6), C(12.2, 'file:snore', -8)]
# red: rewrite page one — type a line, slam delete, crumple, ball into the bin, UGH / NOT PERFECT / STILL PAGE 1
for k in range(9):
    c = 1.0 + k * 1.0; cues += [C(c + .1, 'file:click', -20), C(c + .3, 'file:click', -20), C(c + .5, 'file:click', -20), C(c + .94, 'file:click', -10), C(c + 1.0, 'file:rustle', -14), C(c + 1.4, 'file:bagthud', -18)]
cues += [C(4.95, 'pop', -13), C(6.95, 'pop', -13), C(10.0, 'pop', -11), C(10.05, 'impact_soft', -9), C(10.1, 'uhoh', -10)]
# purple: a page every day — short typing, page whooshes onto the stack, chime + tick; POWER: the stack becomes a book
for d in [1.0 + k * 1.3 for k in range(9)] + [13.3]:
    cues += [C(d, 'file:click', -18), C(d + .2, 'file:click', -19), C(d + .4, 'file:click', -19), C(d + .55, 'whoosh_short', -20), C(d + 1.0, 'soft_chime', -13)]
cues += [C(13.3, 'swell', -14), C(15.05, 'shimmer', -12)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 7)
