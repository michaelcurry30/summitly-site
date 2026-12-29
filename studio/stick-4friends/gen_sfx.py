# project-only SFX (numpy) — shared set for stick-4coffee / 4posture / 4snack
import numpy as np, soundfile as sf, os
SR = 48000; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sfx'); os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(7)
def env(n, a, r): e = np.ones(n); a = max(1, int(a * SR)); r = max(1, int(r * SR)); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e
def save(name, x): x = x / (np.max(np.abs(x)) + 1e-9) * .89; sf.write(os.path.join(D, name), np.stack([x, x], 1).astype(np.float32), SR)
def tt(d): return np.arange(int(d * SR)) / SR
def sweep(d, f0, f1, exp=True):
    t = tt(d); f = f0 * (f1 / f0) ** (t / d) if exp else f0 + (f1 - f0) * t / d; return t, 2 * np.pi * np.cumsum(f) / SR
t, ph = sweep(.55, 220, 220 * 2 ** 2.5)
save('powerup.wav', (np.sin(ph) + .4 * np.sin(2 * ph) + .08 * np.sign(np.sin(3 * ph))) * env(len(t), .01, .12))
t = tt(1.3); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(60) / 60, 'same')
save('snore.wav', (n * (1 + np.sin(2 * np.pi * 38 * t)) + .5 * np.sin(2 * np.pi * 90 * t)) * np.sin(np.pi * t / 1.3) ** 2)
t = tt(.4)
save('coin.wav', (np.sin(2 * np.pi * 1975 * t) * (t < .08) + np.sin(2 * np.pi * 2637 * t) * (t >= .08)) * np.exp(-t * 9))
# crunch / chomp: three short filtered noise bites
t = tt(.32); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(5) / 5, 'same'); g = np.zeros(len(t))
for a in (0, .1, .2): g += np.exp(-np.clip(t - a, 0, None) * 40) * (t >= a)
save('crunch.wav', n * g)
# charge: short rising blip (battery bar up)
t, ph = sweep(.18, 600, 1500); save('charge.wav', (np.sin(ph) + .3 * np.sin(2 * ph)) * env(len(t), .005, .05))
# drain: long falling tone with wobble
t, ph = sweep(.8, 900, 110); save('drain.wav', (np.sin(ph + 3 * np.sin(2 * np.pi * 9 * t))) * env(len(t), .01, .2))
# alarm beeps (4 beeps)
t = tt(.9); b = ((t % .22) < .12).astype(float); save('alarm.wav', np.sign(np.sin(2 * np.pi * 2000 * t)) * .5 * b * env(len(t), .005, .02))
# car honk
t = tt(.45); save('honk.wav', (np.sign(np.sin(2 * np.pi * 360 * t)) + np.sign(np.sin(2 * np.pi * 450 * t))) * env(len(t), .01, .05) * .5)
# paper rustle
t = tt(.3); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(3) / 3, 'same')
save('rustle.wav', n * (.4 + .6 * np.abs(np.sin(2 * np.pi * 18 * t))) * env(len(t), .02, .1))
# sizzle (pan)
t = tt(.9); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(4) / 4, 'same')
save('sizzle.wav', n * (.6 + .4 * (rng.random(len(t)) > .97)) * env(len(t), .05, .3))
# doorbell ding-dong
t = tt(1.0); save('doorbell.wav', (np.sin(2 * np.pi * 659 * t) * (t < .45) * np.exp(-t * 3) + np.sin(2 * np.pi * 523 * t) * (t >= .45) * np.exp(-(t - .45) * 3)))
# cash register cha-ching
t = tt(.6); bell = np.sin(2 * np.pi * 2637 * t) + .6 * np.sin(2 * np.pi * 3520 * t); n = rng.standard_normal(len(t)) * np.exp(-t * 40)
save('cashreg.wav', n * .6 + bell * np.exp(-np.clip(t - .08, 0, None) * 7) * (t > .08))
# gulp
t, ph = sweep(.25, 300, 175, exp=False); save('gulp.wav', np.sin(ph) * np.sin(np.pi * t / .25) ** 2)
t = tt(1.0); f = 420 - 220 * t; ph = 2 * np.pi * np.cumsum(f) / SR
save('yawn.wav', (np.sin(ph) + .3 * np.sin(2 * ph) + .2 * rng.standard_normal(len(t))) * np.sin(np.pi * t) ** 1.5)
t = tt(.9); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(4) / 4, 'same')
save('steam.wav', n * np.sin(np.pi * t / .9) ** 2)
t = tt(.9); save('ding.wav', (np.sin(2 * np.pi * 1568 * t) + .4 * np.sin(2 * np.pi * 3136 * t)) * np.exp(-t * 5))
t = tt(.9); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(6) / 6, 'same')
save('brush.wav', n * (.4 + .6 * np.abs(np.sin(2 * np.pi * 7 * t))) * env(len(t), .02, .1))
t = tt(.7); f = 140 + 60 * np.sin(2 * np.pi * 3 * t); ph = 2 * np.pi * np.cumsum(f) / SR
save('creak.wav', np.sign(np.sin(ph)) * (np.sin(2 * np.pi * 40 * t) > .2) * np.sin(np.pi * t / .7))
t = tt(.6); x = np.zeros(len(t))
for k in range(14): s0 = int(rng.random() * .45 * SR); L = int(.06 * SR); x[s0:s0 + L] += np.sin(2 * np.pi * (900 + 1600 * rng.random()) * t[:L]) * np.exp(-t[:L] * 60)
save('clatter.wav', x)
# pour: liquid glug (bubbly noise with falling pitch blips)
t = tt(.8); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(12) / 12, 'same'); g = np.sin(2 * np.pi * (500 - 250 * t) * t) * (np.sin(2 * np.pi * 11 * t) > 0)
save('pour.wav', (n * 2 + .6 * g) * env(len(t), .03, .2))
# slurp: rising filtered noise
t = tt(.5); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(3) / 3, 'same'); save('slurp.wav', n * np.sin(np.pi * t / .5) ** 2 * (.3 + .7 * t / .5))
# crack (back crack): two sharp clicks
t = tt(.25); x = np.zeros(len(t))
for a in (0, .07, .13): i0 = int(a * SR); L = int(.03 * SR); x[i0:i0 + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / SR * 200)
save('crack.wav', x)
# stomach growl: low wobbly rumble
t = tt(1.0); f = 70 + 25 * np.sin(2 * np.pi * 3.5 * t); ph = 2 * np.pi * np.cumsum(f) / SR
save('growl.wav', (np.sin(ph) + .5 * np.sign(np.sin(2 * ph)) * .4) * np.sin(np.pi * t) ** 2 * (1 + .5 * np.sin(2 * np.pi * 9 * t)))
# click (light switch)
t = tt(.06); save('click.wav', rng.standard_normal(len(t)) * np.exp(-t * 120))
print('sfx ok')
# gong: low inharmonic partials, long decay
t = tt(2.0); g = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(110, 1, 1.5), (163, .6, 2), (232, .4, 2.5), (347, .25, 3.5)])
save('gong.wav', g * env(len(t), .005, .3))
# tick (clock)
t = tt(.05); save('tick.wav', np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 150))
# breath: soft filtered noise in-out
t = tt(1.0); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(30) / 30, 'same'); save('breath.wav', n * np.sin(np.pi * t) ** 2)
# bubble pop (thought)
t, ph = sweep(.12, 300, 900); save('bloop.wav', np.sin(ph) * env(len(t), .005, .05))
# ---- stick-4dishes extras
# clink: short glassy plate clink
t = tt(.35); save('clink.wav', (np.sin(2 * np.pi * 2350 * t) + .6 * np.sin(2 * np.pi * 3710 * t) + .3 * np.sin(2 * np.pi * 5200 * t)) * np.exp(-t * 18))
# shatter: noisy crash with many high clinks
t = tt(1.0); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(3) / 3, 'same'); x = n * np.exp(-t * 5) * .8
for k in range(24): s0 = int(rng.random() * .6 * SR); L = int(.12 * SR); x[s0:s0 + L] += .5 * np.sin(2 * np.pi * (1800 + 3000 * rng.random()) * t[:L]) * np.exp(-t[:L] * 35)
save('shatter.wav', x)
# splash: bubbly filtered noise burst
t = tt(.6); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(8) / 8, 'same'); save('splash.wav', n * np.exp(-t * 6) * (1 + .5 * np.sin(2 * np.pi * 23 * t)))
# fly buzz
t = tt(1.2); f = 210 + 30 * np.sin(2 * np.pi * 3 * t); ph = 2 * np.pi * np.cumsum(f) / SR
save('fly.wav', np.sign(np.sin(ph)) * .4 * (.6 + .4 * np.sin(2 * np.pi * 1.7 * t)) * env(len(t), .1, .3))
# stink: low wobbly fart-like puff (cartoon "pfff")
t = tt(.8); f = 95 + 30 * np.sin(2 * np.pi * 7 * t); ph = 2 * np.pi * np.cumsum(f) / SR; n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(20) / 20, 'same')
save('stink.wav', (np.sign(np.sin(ph)) * .3 + n * 2) * np.sin(np.pi * t / .8) ** 1.5)
# squeak: clean-plate squeak (fast up-down sweep)
t = tt(.22); f = 1800 + 900 * np.sin(np.pi * t / .22); ph = 2 * np.pi * np.cumsum(f) / SR; save('squeak.wav', np.sin(ph) * env(len(t), .01, .05))
# trash bag thud
t = tt(.3); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(40) / 40, 'same'); save('bagthud.wav', (n * 3 + np.sin(2 * np.pi * 70 * t)) * np.exp(-t * 14))
print('dishes sfx ok')
# ---- stick-4pushups extras
# grunt: short low voiced "hnn"
t = tt(.28); f = 140 - 30 * t / .28; ph = 2 * np.pi * np.cumsum(f) / SR; n = rng.standard_normal(len(t)) * .2
save('grunt.wav', (np.sign(np.sin(ph)) * .4 + np.sin(2 * ph) + n) * np.sin(np.pi * t / .28) ** 1.2)
# thud: body flops on the floor
t = tt(.4); save('thud.wav', (np.sin(2 * np.pi * (90 - 60 * t) * t) + .3 * np.convolve(rng.standard_normal(len(t)), np.ones(30) / 30, 'same') * 4) * np.exp(-t * 10))
# swish: fast short air (speed reps)
t = tt(.12); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(4) / 4, 'same'); save('swish.wav', n * np.sin(np.pi * t / .12) ** 2)
# xmark: low buzz for a missed calendar day
t = tt(.18); save('xmark.wav', np.sign(np.sin(2 * np.pi * 160 * t)) * .5 * env(len(t), .005, .04))
print('pushups sfx ok')
# ---- stick-4makebed extras
# fwump: blanket flap (low airy burst)
t = tt(.35); n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(25) / 25, 'same'); save('fwump.wav', n * np.sin(np.pi * t / .35) ** .7 * (1 + 2 * np.exp(-t * 20)))
# rip: fabric tear
t = tt(.5); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(3) / 3, 'same'); save('rip.wav', n * (np.sin(2 * np.pi * 60 * t) > -.2) * env(len(t), .01, .1))
# boing: sproingy spring
t = tt(.5); f = 300 + 120 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 4); ph = 2 * np.pi * np.cumsum(f) / SR; save('boing.wav', np.sin(ph) * np.exp(-t * 5))
print('makebed sfx ok')
t = np.arange(int(1.3 * SR)) / SR; n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(60) / 60, 'same')
save('snore.wav', (n * (1 + np.sin(2 * np.pi * 38 * t)) + .5 * np.sin(2 * np.pi * 90 * t)) * np.sin(np.pi * t / 1.3) ** 2)
t = np.arange(int(.35 * SR)) / SR; n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(8) / 8, 'same')
save('scribble.wav', n * (.5 + .5 * np.abs(np.sin(2 * np.pi * 14 * t))) * env(len(t), .01, .08))
