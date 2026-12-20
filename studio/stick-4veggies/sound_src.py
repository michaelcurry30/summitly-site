# cue sheet mirroring index.html T (stick-4veggies)
import os, sys; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); import fp_sound
C = lambda t, name, gain=-14, **k: dict(t=t, name=name, gain=gain, **k)
cues = []
# yellow: only salad — crunch bites getting faster, refill pops, so full, falls off the stool
cues += [C(1.0 + k * .55, 'file:crunch', -17) for k in range(6)] + [C(4.2 + k * .4, 'file:crunch', -16) for k in range(5)] + [C(6.0 + k * .32, 'file:crunch', -15) for k in range(3)]
cues += [C(2.0 + k * 1.2, 'pop', -14, pitch=k % 3) for k in range(5)] + [C(3.2, 'pop', -12), C(7.1, 'file:gulp', -12), C(7.3, 'uhoh', -13)]
cues += [C(8.8, 'whoosh_long', -11), C(9.1, 'impact_hard', -6), C(9.15, 'uhoh', -11), C(9.3, 'file:clatter', -15)]
# blue: blend it — bloop per veggie, blender whirr, pour, slurp, EW, slump
cues += [C(1.2 + k * .9 + .1, 'file:bloop', -12, pitch=k % 3) for k in range(5)]
cues += [C(5.9, 'ui_tap', -12), C(5.95, 'file:blender', -10), C(6.6, 'file:blender', -12), C(6.0, 'pop', -13), C(7.2, 'file:pour', -12), C(7.6, 'file:slurp', -12)]
cues += [C(8.1, 'impact_soft', -8), C(8.12, 'uhoh', -9), C(8.6, 'whoosh_short', -14), C(8.8, 'impact_soft', -12)]
# red: never eat them — phone taps, LATER pop, flies buzz, doorbell, pizza, happy chomps
cues += [C(1.3 + k * .95, 'soft_tap', -18) for k in range(7)] + [C(2.0, 'pop', -13), C(4.6, 'file:steam', -17)] + [C(5.0 + k * 1.2, 'file:buzzfly', -19) for k in range(8)]
cues += [C(8.3, 'file:doorbell', -10), C(8.4, 'pop', -12), C(8.65, 'impact_soft', -12)] + [C(8.9 + k * .5, 'file:crunch', -18) for k in range(6)]
# purple: one veggie every meal — plate pop, crunch, ding + chime per calendar tick
for k in range(12):
    m = 1.0 + k * 1.0
    cues += [C(m - .05, 'pop', -17, pitch=k % 3), C(m + .4, 'file:crunch', -16), C(m + .85, 'file:ding', -14), C(m + .87, 'soft_chime', -15, pitch=k % 3)]
cues += [C(13.6, 'swell', -14)]
for c in cues:
    if c['name'].startswith('file:'): c['file'] = 'sfx/' + c.pop('name')[5:] + '.wav'
fp_sound.write(here, cues, 6)
