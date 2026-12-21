// autotrace.js - finds walls, doors and windows in a house-plan image.
// Works on drawings where walls are solid, thick strokes (most naksha / architect plans).
// Pure functions, no DOM: detectPlan(gray, W, H) -> { ok, angle, t, walls, openings, ... }
// Coordinates returned are pixels of the (deskewed) input grayscale image.

function otsu(g) {
  const h = new Float64Array(256);
  for (let i = 0; i < g.length; i++) h[g[i]]++;
  let sum = 0; for (let i = 0; i < 256; i++) sum += i * h[i];
  let wB = 0, sB = 0, best = 0, thr = 128; const n = g.length;
  for (let i = 0; i < 256; i++) {
    wB += h[i]; if (!wB) continue; const wF = n - wB; if (!wF) break;
    sB += i * h[i]; const mB = sB / wB, mF = (sum - sB) / wF, v = wB * wF * (mB - mF) * (mB - mF);
    if (v > best) { best = v; thr = i; }
  }
  return thr;
}

function integral(src, W, H) {
  const w1 = W + 1, I = new Int32Array(w1 * (H + 1));
  for (let y = 0; y < H; y++) {
    let row = 0;
    for (let x = 0; x < W; x++) { row += src[y * W + x]; I[(y + 1) * w1 + x + 1] = I[y * w1 + x + 1] + row; }
  }
  return I;
}
function boxSum(I, W, x0, y0, x1, y1) { // inclusive, already clamped
  const w1 = W + 1;
  return I[(y1 + 1) * w1 + x1 + 1] - I[y0 * w1 + x1 + 1] - I[(y1 + 1) * w1 + x0] + I[y0 * w1 + x0];
}

function darkMask(gray, W, H) {
  const thr = otsu(gray), I = integral(gray, W, H), r = Math.max(8, Math.round(Math.max(W, H) / 16));
  const m = new Uint8Array(W * H);
  for (let y = 0; y < H; y++) {
    const y0 = Math.max(0, y - r), y1 = Math.min(H - 1, y + r);
    for (let x = 0; x < W; x++) {
      const x0 = Math.max(0, x - r), x1 = Math.min(W - 1, x + r);
      const mean = boxSum(I, W, x0, y0, x1, y1) / ((x1 - x0 + 1) * (y1 - y0 + 1)), g = gray[y * W + x];
      m[y * W + x] = g < thr && g < mean - 12 ? 1 : 0;
    }
  }
  return m;
}

// angle (degrees) to rotate the content by (canvas rotate(-phi)) so that walls become horizontal/vertical
function estimateSkew(mask, W, H) {
  let count = 0; for (let i = 0; i < mask.length; i++) count += mask[i];
  if (count < 200) return 0;
  const stride = Math.max(1, Math.floor(count / 40000)), px = [], py = [];
  let k = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (mask[y * W + x] && (k++ % stride) === 0) { px.push(x); py.push(y); }
  const score = deg => {
    const phi = deg * Math.PI / 180, s = Math.sin(phi), c = Math.cos(phi), off = Math.ceil(W * Math.abs(s)) + 2;
    const bins = new Float64Array(H + 2 * off + 4);
    for (let i = 0; i < px.length; i++) bins[Math.round(py[i] * c - px[i] * s + off)]++;
    let sc = 0; for (let i = 0; i < bins.length; i++) sc += bins[i] * bins[i];
    return sc;
  };
  let best = 0, bs = score(0);
  const s0 = bs;
  for (let d = -4; d <= 4.001; d += 0.25) { const s = score(d); if (s > bs) { bs = s; best = d; } }
  const c0 = best;
  for (let d = c0 - 0.25; d <= c0 + 0.2501; d += 0.05) { const s = score(d); if (s > bs) { bs = s; best = d; } }
  return bs > s0 * 1.02 ? best : 0;
}

function rotateGray(gray, W, H, deg, fill) {
  const phi = deg * Math.PI / 180, c = Math.cos(phi), s = Math.sin(phi), cx = W / 2, cy = H / 2, out = new Uint8Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const dx = x + 0.5 - cx, dy = y + 0.5 - cy;
    const sx = c * dx - s * dy + cx - 0.5, sy = s * dx + c * dy + cy - 0.5;
    const x0 = Math.floor(sx), y0 = Math.floor(sy);
    if (x0 < 0 || y0 < 0 || x0 >= W - 1 || y0 >= H - 1) { out[y * W + x] = fill; continue; }
    const fx = sx - x0, fy = sy - y0, i = y0 * W + x0;
    out[y * W + x] = gray[i] * (1 - fx) * (1 - fy) + gray[i + 1] * fx * (1 - fy) + gray[i + W] * (1 - fx) * fy + gray[i + W + 1] * fx * fy;
  }
  return out;
}

// dominant wall thickness (pixels): mode of min(horizontal run, vertical run) over dark pixels
function estimateThickness(mask, W, H) {
  const h = new Uint16Array(W * H), v = new Uint16Array(W * H);
  for (let y = 0; y < H; y++) { let x = 0; while (x < W) { if (!mask[y * W + x]) { x++; continue; } const x0 = x; while (x < W && mask[y * W + x]) x++; for (let q = x0; q < x; q++) h[y * W + q] = x - x0; } }
  for (let x = 0; x < W; x++) { let y = 0; while (y < H) { if (!mask[y * W + x]) { y++; continue; } const y0 = y; while (y < H && mask[y * W + x]) y++; for (let q = y0; q < y; q++) v[q * W + x] = y - y0; } }
  const maxT = Math.max(12, Math.round(Math.max(W, H) / 8)), hist = new Float64Array(maxT + 2);
  let tot = 0;
  for (let i = 0; i < mask.length; i++) if (mask[i]) { const m = Math.min(h[i], v[i]); if (m >= 3 && m <= maxT) { hist[m]++; tot++; } }
  if (tot < 300) return 0;
  let best = 0, bv = 0;
  for (let m = 3; m <= maxT; m++) { const s = hist[m - 1] + hist[m] + hist[m + 1]; if (s > bv) { bv = s; best = m; } }
  return best;
}

function morph(mask, W, H, k, erode) {
  const I = integral(mask, W, H), out = new Uint8Array(W * H), full = (2 * k + 1) * (2 * k + 1);
  for (let y = 0; y < H; y++) {
    const y0 = Math.max(0, y - k), y1 = Math.min(H - 1, y + k);
    for (let x = 0; x < W; x++) {
      const x0 = Math.max(0, x - k), x1 = Math.min(W - 1, x + k), s = boxSum(I, W, x0, y0, x1, y1);
      out[y * W + x] = erode ? (s === full ? 1 : 0) : (s > 0 ? 1 : 0);
    }
  }
  return out;
}

function transpose(m, W, H) { const o = new Uint8Array(W * H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) o[x * H + y] = m[y * W + x]; return o; }

// stack of horizontal runs with the same start/end on consecutive rows = one wall band
function bands(M, W, H, minLen, tol) {
  const out = []; let active = [];
  for (let y = 0; y <= H; y++) {
    const runs = [];
    if (y < H) { let x = 0; while (x < W) { if (!M[y * W + x]) { x++; continue; } const x0 = x; while (x < W && M[y * W + x]) x++; if (x - x0 >= minLen) runs.push([x0, x]); } }
    const next = [];
    for (const r of runs) {
      let b = null;
      for (const a of active) if (!a.used && Math.abs(a.a0 - r[0]) <= tol && Math.abs(a.a1 - r[1]) <= tol) { b = a; break; }
      if (b) { b.used = true; b.p1 = y; b.n++; b.sa0 += r[0]; b.sa1 += r[1]; next.push(b); }
      else next.push({ p0: y, p1: y, a0: r[0], a1: r[1], n: 1, sa0: r[0], sa1: r[1], used: true });
    }
    for (const a of active) if (!a.used) out.push(a);
    active = next; active.forEach(a => a.used = false);
  }
  return out.map(b => ({ h: b.p1 - b.p0 + 1, c: (b.p0 + b.p1 + 1) / 2, a0: b.sa0 / b.n, a1: b.sa1 / b.n }));
}

function toSegs(bs, t) {
  return bs.filter(b => b.h >= 0.4 * t && b.h <= 2.4 * t)
    .map(b => ({ c: b.c, s: b.a0 + b.h / 2, e: b.a1 - b.h / 2, h: b.h }))
    .filter(s => s.e - s.s >= 1.2 * t);
}

// group parallel segments on the same line, join pieces across small gaps (openings)
function mergeAxis(segs, t, gmin, gmax) {
  segs.sort((p, q) => p.c - q.c);
  const clusters = [];
  for (const s of segs) {
    const cl = clusters[clusters.length - 1];
    if (cl && Math.abs(s.c - cl.mean) <= 0.6 * t) { cl.items.push(s); cl.mean = cl.items.reduce((a, b) => a + b.c, 0) / cl.items.length; }
    else clusters.push({ items: [s], mean: s.c });
  }
  const walls = [], gaps = [];
  for (const cl of clusters) {
    const it = cl.items.sort((p, q) => p.s - q.s), hmean = it.reduce((a, b) => a + b.h, 0) / it.length;
    let cur = { ...it[0] };
    for (let i = 1; i < it.length; i++) {
      const n = it[i], gap = (n.s - n.h / 2) - (cur.e + cur.h / 2);
      if (gap <= 0.5 * t) { cur.e = Math.max(cur.e, n.e); }
      else if (gap >= gmin && gap <= gmax) { gaps.push({ c: cl.mean, h: hmean, pos: ((cur.e + cur.h / 2) + (n.s - n.h / 2)) / 2, w: gap }); cur.e = n.e; }
      else { walls.push({ c: cl.mean, s: cur.s, e: cur.e, h: hmean }); cur = { ...n }; }
    }
    walls.push({ c: cl.mean, s: cur.s, e: cur.e, h: hmean });
  }
  return { walls, gaps };
}

export function detectPlan(gray0, W, H) {
  let mask = darkMask(gray0, W, H), gray = gray0;
  let angle = estimateSkew(mask, W, H);
  if (Math.abs(angle) >= 0.2) {
    // background value for the corners we uncover
    const hs = new Uint32Array(256); for (let i = 0; i < gray0.length; i += 7) hs[gray0[i]]++;
    let acc = 0, bg = 255; const tot = Math.ceil(gray0.length / 7);
    for (let i = 0; i < 256; i++) { acc += hs[i]; if (acc >= tot * 0.9) { bg = i; break; } }
    gray = rotateGray(gray0, W, H, angle, bg); mask = darkMask(gray, W, H);
  } else angle = 0;
  const t = estimateThickness(mask, W, H);
  if (!t) return { ok: false, reason: 'No solid walls found.' };

  const k = Math.max(1, Math.round(t * 0.22));
  const M = morph(morph(mask, W, H, k, true), W, H, k, false);
  const minLen = 1.8 * t, tol = Math.max(2, 0.35 * t), pxFt = t / 0.75;  // guess: dominant wall = 9 in
  const gmin = 1.2 * pxFt, gmax = 9 * pxFt;

  const hSegs = toSegs(bands(M, W, H, minLen, tol), t);
  const vSegs = toSegs(bands(transpose(M, W, H), H, W, minLen, tol), t);
  const hm = mergeAxis(hSegs, t, gmin, gmax), vm = mergeAxis(vSegs, t, gmin, gmax);
  if (hm.walls.length + vm.walls.length < 4) return { ok: false, reason: 'Too few walls found.' };

  // snap wall ends onto the walls they meet
  const snap = 0.8 * t;
  for (const w of hm.walls) for (const key of ['s', 'e']) {
    for (const v of vm.walls) if (Math.abs(v.c - w[key]) <= snap && w.c >= v.s - snap && w.c <= v.e + snap) { w[key] = v.c; break; }
  }
  for (const v of vm.walls) for (const key of ['s', 'e']) {
    for (const w of hm.walls) if (Math.abs(w.c - v[key]) <= snap && v.c >= w.s - snap && v.c <= w.e + snap) { v[key] = w.c; break; }
  }

  const walls = [], openings = [];
  const addAxis = (list, gaps, horiz) => {
    const base = walls.length;
    list.forEach(w => walls.push(horiz ? { a: [w.s, w.c], b: [w.e, w.c] } : { a: [w.c, w.s], b: [w.c, w.e] }));
    for (const g of gaps) {
      const wi = list.findIndex(w => Math.abs(w.c - g.c) < 0.7 * t && g.pos >= w.s - snap && g.pos <= w.e + snap);
      if (wi < 0) continue;
      const w = list[wi];
      // density of dark pixels inside the gap band: thin window lines vs empty door opening
      let dark = 0, area = 0;
      const a0 = Math.round(g.pos - g.w / 2), a1 = Math.round(g.pos + g.w / 2), p0 = Math.round(g.c - g.h / 2), p1 = Math.round(g.c + g.h / 2);
      for (let p = p0; p < p1; p++) for (let a = a0; a < a1; a++) {
        const x = horiz ? a : p, y = horiz ? p : a;
        if (x >= 0 && y >= 0 && x < W && y < H) { area++; dark += mask[y * W + x]; }
      }
      const type = area && dark / area > 0.1 ? 'window' : 'door';
      openings.push({ wall: base + wi, t: Math.max(0.02, Math.min(0.98, (g.pos - w.s) / (w.e - w.s))), type, w: g.w });
    }
  };
  addAxis(hm.walls, hm.gaps, true); addAxis(vm.walls, vm.gaps, false);
  return {
    ok: true, angle, t, walls, openings,
    guessFtPerPx: 0.75 / t,
    counts: { walls: walls.length, doors: openings.filter(o => o.type === 'door').length, windows: openings.filter(o => o.type === 'window').length }
  };
}
