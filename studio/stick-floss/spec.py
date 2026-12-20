P = dict(title='Floss Every Night', ec='d', cut='TOMORROW', cutsize=120, kick=.7, ninout=-.2,
 envs=["S.env(stage, 'bath')", "S.env(stage, 'bath')", "S.env(stage, 'library', { day: true })"],
 heads=['<div data-max="130">BRUSHED MY TEETH.</div><div data-max="150">SKIPPED THE <i class="pk">FLOSS.</i> <i class="pk">AGAIN.</i></div>',
        '<div data-max="130">TOO TIRED. TOO LATE.</div><div data-max="150">I’LL FLOSS <i class="pk">TOMORROW.</i></div>',
        '<div data-max="180"><i class="cy">ENOUGH.</i></div>',
        '<div data-max="120">FLOSS JUST ONE TOOTH.</div><div data-max="130">EVERY NIGHT, <i class="cy">CHECK</i> <i class="cy">IT</i> <i class="cy">OFF.</i></div>',
        '<div data-max="150">ONE TOOTH TODAY,</div>', '<div data-max="160"><i class="or">ALL</i> <i class="or">OF</i> <i class="or">THEM</i> <i class="or">SOON.</i></div>'],
 keys=dict(h1=('hook', 1.6), pk=('prob', 2.2), f1=('fix', .6), f2=('fix', 2.2)),
 h1sfx='uhoh', sfx=[('hook', .9, 'pop', -15), ('prob', .3, 'pop', -14), ('prob', .9, 'pop', -14), ('prob', 1.5, 'pop', -14), ('fix', 1.2, 'ui_tap', -15), ('fix', 1.6, 'ui_tap', -15)],
 js=r'''
function flossBox(ctx, x, y, s) { if (s <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = '#e9f1ff'; ctx.beginPath(); ctx.roundRect(-34, -84, 68, 84, 14); ctx.fill();
  ctx.fillStyle = '#3ee6ff'; ctx.beginPath(); ctx.roundRect(-34, -84, 68, 26, [14, 14, 0, 0]); ctx.fill();
  ctx.fillStyle = '#f4f8ff'; for (let i = 0; i < 12; i++) { const u = i / 12, w = (i + 1) / 12, P = q => [2 * (1 - q) * q * 26 + q * q * 10, (1 - q) * (1 - q) * -84 + 2 * (1 - q) * q * -118 + q * q * -136], p0 = P(u), p1 = P(w); bar(ctx, p0[0], p0[1], p1[0], p1[1], 3.5); } ctx.restore(); }
function bar(ctx, x1, y1, x2, y2, w) { const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1e-6, a = Math.atan2(dy, dx), r = w / 2; ctx.beginPath();
  for (let i = 0; i <= 8; i++) { const q = a + Math.PI / 2 + i / 8 * Math.PI; ctx.lineTo(x1 + r * Math.cos(q), y1 + r * Math.sin(q)); }
  for (let i = 0; i <= 8; i++) { const q = a - Math.PI / 2 + i / 8 * Math.PI; ctx.lineTo(x2 + r * Math.cos(q), y2 + r * Math.sin(q)); } ctx.closePath(); ctx.fill(); }
function redX(ctx, x, y, s, k) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#ff4d6d';
  const a = Math.min(1, k * 2), b = Math.max(0, k * 2 - 1); bar(ctx, -40, -40, -40 + 80 * a, -40 + 80 * a, 16);
  if (b > 0) bar(ctx, 40, -40, 40 - 80 * b, -40 + 80 * b, 16); ctx.restore(); }
const hookTL = S.ninja.timeline([[0, 'eat', { face: 'f' }], [K.h1, 'shrug', {}, .12]]);
function drawHook(ctx, t) { const n = nin(t, hookTL(t), { x: 400, y: 1500, s: 1 });
  flossBox(ctx, 660, 1232, oBack(seg(t, .9, 1.2), 2)); redX(ctx, 660, 1180, .9, seg(t, K.h1, K.h1 + .35));
  D(ctx, n); if (t < K.h1) { const h = hand(n); S.brush(ctx, h[0] + 4, h[1] - 6, .55, -70); } }
const probTL = S.ninja.timeline([[A.prob, 'slump'], [K.pk, 'facepalm', {}, .12]]);
function drawProb(ctx, t) {
  flossBox(ctx, 960, 1232, 1);
  ['MON', 'TUE', 'WED'].forEach((d, i) => { const o = [.3, .9, 1.5][i], k = oBack(seg(t, A.prob + o, A.prob + o + .25), 2); if (k <= 0) return;
    const x = 600 + i * 150, y = 1010; S.calPage(ctx, x, y, .5 * k, d, { rot: (i - 1) * 4 }); redX(ctx, x + 58, y + 66, .42, seg(t, A.prob + o + .2, A.prob + o + .45)); });
  D(ctx, nin(t, probTL(t), { x: 330, y: 1500, s: 1 })); }
const fixTL = S.ninja.timeline([[A.fix, 'type', { face: 'f', dx: 130, dy: -236 }], [K.f2, 'cheer', {}, .12]]);
function drawFix(ctx, t) {
  ctx.fillStyle = '#2a2f55'; ctx.fillRect(640, 1262, 380, 20); ctx.fillRect(660, 1282, 20, 218); ctx.fillRect(980, 1282, 20, 218);
  const k = oBack(seg(t, A.fix + .1, K.f1), 2);
  if (k > 0) { ctx.save(); ctx.translate(820, 1250); ctx.scale(k, k); ctx.rotate(-.04); ctx.fillStyle = '#fff6e8'; ctx.beginPath(); ctx.roundRect(-150, -260, 300, 250, 12); ctx.fill();
    ctx.fillStyle = '#ff9ec7'; ctx.fillRect(-150, -260, 300, 34);
    const n = Math.floor(7 * seg(t, K.f1, K.f2) + .001);
    for (let i = 0; i < 7; i++) { const cx = -120 + (i % 4) * 80, cy = -180 + Math.floor(i / 4) * 90;
      ctx.strokeStyle = '#c9bfae'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(cx - 26, cy - 26, 52, 52, 8); ctx.stroke();
      if (i < n) { ctx.strokeStyle = '#1fb46a'; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx - 14, cy + 2); ctx.lineTo(cx - 3, cy + 13); ctx.lineTo(cx + 16, cy - 12); ctx.stroke(); } }
    ctx.restore(); }
  D(ctx, nin(t, fixTL(t), { x: 560, y: 1500, s: 1 }));
  S.check(ctx, 960, 980, .6, seg(t, K.f2, K.f2 + .35));
  S.sparks(ctx, t, K.f2, 960, 980, { n: 12, seed: 14, speed: 500, dir: -Math.PI / 2, spread: 2.4, life: .4, g: 900 }); }
''')
