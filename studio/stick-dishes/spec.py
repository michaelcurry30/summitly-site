P = dict(title='Beat the Dish Pile', ec='c', cut='LATER', cutsize=150, kick=.7, ninout=-.2,
 envs=["S.env(stage, 'kitchen')", "S.env(stage, 'kitchen')", "S.env(stage, 'library', { day: true })"],
 heads=['<div data-max="130">DISHES PILED UP. AGAIN.</div><div data-max="150">WHERE DID <i class="pk">THESE</i> <i class="pk">COME</i> <i class="pk">FROM?</i></div>',
        '<div data-max="130">ONE PLATE. TWO. TEN.</div><div data-max="150">I’LL DO THEM <i class="pk">LATER.</i></div>',
        '<div data-max="180"><i class="cy">NOPE.</i></div>',
        '<div data-max="120">TRACK A CLEAN SINK</div><div data-max="130">EVERY NIGHT. <i class="cy">CHECK</i> <i class="cy">IT</i> <i class="cy">OFF.</i></div>',
        '<div data-max="150">CLEAN SINK,</div>', '<div data-max="160"><i class="or">CLEAR</i> <i class="or">HEAD.</i></div>'],
 keys=dict(h1=('hook', 1.6), pk=('prob', 2.2), f1=('fix', .6), f2=('fix', 2.2)),
 h1sfx='uhoh', sfx=[('hook', .4, 'pop', -15), ('hook', .7, 'pop', -15), ('prob', .3, 'pop', -14), ('prob', .9, 'pop', -14), ('prob', 1.5, 'pop', -14), ('fix', 1.2, 'ui_tap', -15), ('fix', 1.6, 'ui_tap', -15)],
 js=r'''
function ell(ctx, cx, cy, rx, ry) { ctx.beginPath(); for (let i = 0; i < 40; i++) { const a = i / 40 * Math.PI * 2; ctx.lineTo(cx + rx * Math.cos(a), cy + ry * Math.sin(a)); } ctx.closePath(); }
function plate(ctx, x, y, s, rot) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot * Math.PI / 180); ctx.scale(s, s);
  ctx.fillStyle = '#e9f1ff'; ctx.strokeStyle = '#7f95c9'; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ell(ctx, 0, 0, 74, 15); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#c4d2ef'; ell(ctx, 0, -2, 44, 7); ctx.fill();
  ctx.fillStyle = 'rgba(181,119,58,.7)'; ell(ctx, 14, -3, 14, 3.5); ctx.fill(); ctx.restore(); }
function stack(ctx, x, y, n, k, t, seed) { for (let i = 0; i < n; i++) { const kk = oBack(clamp(k * n - i), 2); if (kk <= 0) continue;
  plate(ctx, x + 10 * Math.sin(i * 1.7 + seed), y - 18 * i - 60 * (1 - kk), 1, 3 * Math.sin(i * 2.3 + seed + t * 2)); } }
const hookTL = S.ninja.timeline([[0, 'look', {}], [1.0, 'look', {}, .15], [K.h1, 'shrug', {}, .12]]);
function drawHook(ctx, t) { stack(ctx, 700, 1226, 7, seg(t, .3, 1.0), t, 1); S.mug(ctx, 860, 1236, .8 * oBack(seg(t, .8, 1.0), 2));
  S.qmark(ctx, 720, 1000 - 40 * oBack(seg(t, 1.1, 1.5), 2), 1.0, seg(t, 1.1, 1.4));
  D(ctx, nin(t, hookTL(t), { x: 380, y: 1500, s: 1 })); }
const probTL = S.ninja.timeline([[A.prob, 'look'], [A.prob + 1.2, 'shrug', {}, .15], [K.pk, 'facepalm', {}, .12]]);
function drawProb(ctx, t) {
  stack(ctx, 640, 1226, 7, 1, t, 1);
  [.3, .9, 1.5].forEach((o, i) => { const k = seg(t, A.prob + o, A.prob + o + .35); if (k <= 0) return;
    stack(ctx, [770, 885, 645][i], 1226 - (i === 2 ? 126 : 0), [5, 6, 4][i], k, t, 2 + i); });
  D(ctx, nin(t, probTL(t), { x: 330, y: 1500, s: 1 })); }
const fixTL = S.ninja.timeline([[A.fix, 'type', { face: 'f', dx: 130, dy: -236 }], [K.f2, 'cheer', {}, .12]]);
function drawFix(ctx, t) {
  ctx.fillStyle = '#2a2f55'; ctx.fillRect(640, 1262, 380, 20); ctx.fillRect(660, 1282, 20, 218); ctx.fillRect(980, 1282, 20, 218);
  const k = oBack(seg(t, A.fix + .1, K.f1), 2);
  if (k > 0) { ctx.save(); ctx.translate(820, 1250); ctx.scale(k, k); ctx.rotate(-.04); ctx.fillStyle = '#fff6e8'; ctx.beginPath(); ctx.roundRect(-150, -260, 300, 250, 12); ctx.fill();
    ctx.fillStyle = '#3ee6ff'; ctx.fillRect(-150, -260, 300, 34);
    const n = Math.floor(7 * seg(t, K.f1, K.f2) + .001);
    for (let i = 0; i < 7; i++) { const cx = -120 + (i % 4) * 80, cy = -180 + Math.floor(i / 4) * 90;
      ctx.strokeStyle = '#c9bfae'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(cx - 26, cy - 26, 52, 52, 8); ctx.stroke();
      if (i < n) { ctx.strokeStyle = '#1fb46a'; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx - 14, cy + 2); ctx.lineTo(cx - 3, cy + 13); ctx.lineTo(cx + 16, cy - 12); ctx.stroke(); } }
    ctx.restore(); }
  D(ctx, nin(t, fixTL(t), { x: 560, y: 1500, s: 1 }));
  S.check(ctx, 960, 980, .6, seg(t, K.f2, K.f2 + .35));
  S.sparks(ctx, t, K.f2, 960, 980, { n: 12, seed: 14, speed: 500, dir: -Math.PI / 2, spread: 2.4, life: .4, g: 900 }); }
''')
