// The README's moving picture: the Ringmast4r top hat turns inside a globe of lights. There is one light for every group
// in the list (data/stats.json says how many), and the lights are sorted into bands by where the list places the group:
// from the top, half of the groups with no country named, then China, Russia, Iran, North Korea, all other countries, crime,
// the groups that are neither, and the other half with no country named. A ring of light reads the globe from top to bottom.
// The hat is the one from the Ringmast4r profile page (same proportions, measured from the brand photo of the hat).
//
// Everything repeats after exactly one loop, so the last frame meets the first: the hat turns once, every row of lights moves
// on by a whole number of places, the meridians move on to the place of the next one, the reading ring is back at the top.
//
// The canvas is TRANSPARENT; render_hero.py adds the ground, the reflection, the glow and the type.
// window.renderFrame(phase, layer): 'solid' = hat and the globe's stand; 'mirror' = the same, upside down under the floor;
// 'fx' = the lights, the lines of the globe, rings on the floor and sparks (hidden where something solid is in front).

import * as THREE from 'three';

const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1200), H = +(q.get('h') || 630);
const TAU = Math.PI * 2, ACCENT = 0xD9479F, DEEP = 0x731B52;      // 731B52 is the colour of this repository; D9479F is the same plum, lit
const FLOOR = -1.22;
const canvas = document.getElementById('hero');
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);

const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true, premultipliedAlpha: false });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.setClearColor(0x000000, 0);
renderer.autoClear = false;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.12;
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(24, W / H, 0.1, 100);
camera.position.set(0, 2.25, 9.3);
camera.lookAt(0, -0.15, 0);
camera.updateMatrixWorld();
const world = new THREE.Group(); scene.add(world);            // everything solid; mirrored for the reflection

// ---------- light: a dark room, a warm box above, plum strips left and right, a cold light from behind ----------
function stageEnv() {
  const env = new THREE.Scene();
  env.add(new THREE.Mesh(new THREE.SphereGeometry(20, 32, 16),
    new THREE.MeshBasicMaterial({ color: new THREE.Color(0.016, 0.011, 0.015), side: THREE.BackSide })));
  const card = (w, h, x, y, z, rgb, k) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h),
      new THREE.MeshBasicMaterial({ color: new THREE.Color(...rgb).multiplyScalar(k), side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m);
  };
  card(7, 7, 0, 11, 1, [1, 0.96, 0.90], 3.4);
  card(9, 2.2, 0, 3.2, 12, [1, 0.94, 0.86], 2.0);
  card(3, 6, -8, 2, 7, [1, 0.95, 0.98], 1.9);
  card(1.4, 12, 9, 1, 2, [1, 0.22, 0.66], 4.5);
  card(1.4, 12, -9, 1, -2, [0.85, 0.16, 0.55], 3.6);
  card(4, 8, 3, 3, -10, [1, 0.80, 0.94], 2.0);
  card(20, 6, 0, -9, 0, [0.10, 0.02, 0.07], 1);
  const pm = new THREE.PMREMGenerator(renderer);
  const tex = pm.fromScene(env, 0.02).texture;
  pm.dispose();
  return tex;
}
scene.environment = stageEnv();
const key = new THREE.SpotLight(0xfff1dc, 80, 30, 0.5, 0.6, 1.2); key.position.set(0.5, 9, 3.5); key.target.position.set(0, 0, 0);
const rimB = new THREE.DirectionalLight(0xe0509f, 1.8); rimB.position.set(5, 2, -4);
const rimW = new THREE.DirectionalLight(0xffe4f3, 1.4); rimW.position.set(-4, 4, -5);
scene.add(key, key.target, rimB, rimW);

const M = o => new THREE.MeshPhysicalMaterial(o);
const gold = M({ color: 0xd9a64e, metalness: 1, roughness: 0.28, envMapIntensity: 1.25 });
function mulberry32(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// ---------- the hat (from the Ringmast4r profile page; crown base radius 1, brim at y = 0) ----------
const HAT_SCALE = 0.56, HAT_Y = -0.36;
const CH = 1.62, TOP = 1.245, BRIM = 1.5;
const rc = y => 1 + (TOP - 1) * Math.pow(Math.max(0, y) / CH, 1.35);
const spin = new THREE.Group(); world.add(spin);
const hat = new THREE.Group(); hat.scale.setScalar(HAT_SCALE); spin.add(hat);
const feltTop = M({ color: 0x070709, roughness: 0.85, sheen: 0.5, sheenColor: 0x24222a, sheenRoughness: 0.6, envMapIntensity: 0.6, side: THREE.DoubleSide });
const felt = M({ color: 0x0b0b0e, roughness: 0.78, sheen: 1, sheenColor: 0x4a4650, sheenRoughness: 0.45, envMapIntensity: 0.9, side: THREE.DoubleSide });
const satin = M({ color: 0xa00c14, roughness: 0.32, sheen: 0.5, sheenColor: 0xd83a3a, sheenRoughness: 0.35, clearcoat: 0.2, clearcoatRoughness: 0.3,
  anisotropy: 0.75, anisotropyRotation: Math.PI / 2, envMapIntensity: 0.75 });
const goldCord = M({ color: 0xc89a4c, metalness: 0.85, roughness: 0.45, envMapIntensity: 1.1 });
const socket = M({ color: 0x050403, roughness: 0.6 });

function crown() {
  const pts = [];
  for (let i = 0; i <= 60; i++) { const y = -0.02 + (CH - 0.05 + 0.02) * i / 60; pts.push(new THREE.Vector2(rc(y), y)); }
  const f = 0.05, cx = rc(CH) - f, cy = CH - f;
  for (let i = 1; i <= 10; i++) { const a = i / 10 * Math.PI / 2; pts.push(new THREE.Vector2(cx + f * Math.cos(a), cy + f * Math.sin(a))); }
  const lid = [new THREE.Vector2(cx, CH)];
  for (let i = 1; i <= 12; i++) { const r = cx * (1 - i / 12); lid.push(new THREE.Vector2(r, CH + 0.012 * Math.sin(i / 12 * Math.PI / 2))); }
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new THREE.LatheGeometry(pts, 192), felt), new THREE.Mesh(new THREE.LatheGeometry(lid, 192), feltTop));
  return g;
}
const brimTop = r => 0.16 * Math.pow((r - 0.96) / (BRIM - 0.96), 2.6);
function brim() {
  const pts = [];
  for (let i = 0; i <= 40; i++) { const r = 0.96 + (BRIM - 0.96) * i / 40; pts.push(new THREE.Vector2(r, brimTop(r))); }
  const lip = 0.024, ly = brimTop(BRIM) - lip;
  for (let i = 1; i < 12; i++) { const a = Math.PI / 2 - i / 12 * Math.PI; pts.push(new THREE.Vector2(BRIM + lip * Math.cos(a), ly + lip * Math.sin(a))); }
  for (let i = 0; i <= 40; i++) { const r = BRIM - (BRIM - 0.96) * i / 40; pts.push(new THREE.Vector2(r, brimTop(r) - 2 * lip)); }
  pts.push(pts[0].clone());
  return new THREE.Mesh(new THREE.LatheGeometry(pts, 192), felt);
}
const PHI = 60 * Math.PI / 180;
function bandShape(y0, y1) {
  const rr = rc((y0 + y1) / 2), Sx = PHI * rr, rcorner = Math.min(0.11, (y1 - y0) / 2);
  const clip = s => {
    const e = Math.abs(s) - (Sx - rcorner);
    if (e <= 0) return [y0, y1];
    const dy = rcorner - Math.sqrt(Math.max(0, rcorner * rcorner - e * e));
    return [y0 + dy, y1 - dy];
  };
  return { rr, Sx, rcorner, clip };
}
function band(y0, y1) {
  const { rr, Sx, clip } = bandShape(y0, y1);
  const NU = 160, NV = 20, P = [], UV = [], I = [];
  for (let i = 0; i <= NU; i++) {
    const s = -Sx + 2 * Sx * i / NU, phi = s / rr;
    const [a, b] = clip(s * 0.999);
    const end = Math.min(1, (Sx - Math.abs(s)) / 0.12);
    for (let j = 0; j <= NV; j++) {
      const v = j / NV, y = a + (b - a) * v;
      const r = rc(y) + 0.008 + 0.022 * Math.sin(Math.PI * v) * Math.sqrt(end);
      P.push(r * Math.sin(phi), y, r * Math.cos(phi)); UV.push(i / NU, v);
    }
  }
  for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) { const a = i * (NV + 1) + j, b = a + NV + 1; I.push(a, b, a + 1, b, b + 1, a + 1); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2));
  g.setIndex(I); g.computeVertexNormals();
  return new THREE.Mesh(g, satin);
}
function rope(y0, y1) {
  const { rr, Sx, rcorner } = bandShape(y0, y1);
  const pad = 0.02, outline = [];
  const X = Sx + pad, Y0 = y0 - pad, Y1 = y1 + pad, R = rcorner + pad;
  const seg = (ax, ay, bx, by, n) => { for (let i = 0; i < n; i++) outline.push([ax + (bx - ax) * i / n, ay + (by - ay) * i / n]); };
  const arc = (cx, cy, a0, n) => { for (let i = 0; i < n; i++) { const a = a0 + i / n * Math.PI / 2; outline.push([cx + R * Math.cos(a), cy + R * Math.sin(a)]); } };
  seg(-X + R, Y0, X - R, Y0, 300); arc(X - R, Y0 + R, -Math.PI / 2, 30);
  seg(X, Y0 + R, X, Y1 - R, 30); arc(X - R, Y1 - R, 0, 30);
  seg(X - R, Y1, -X + R, Y1, 300); arc(-X + R, Y1 - R, Math.PI / 2, 30);
  seg(-X, Y1 - R, -X, Y0 + R, 30); arc(-X + R, Y0 + R, Math.PI, 30);
  const rho = 0.013, lift = 0.02;
  const pos = outline.map(([s, y]) => { const phi = s / rr, r = rc(y) + lift; return V(r * Math.sin(phi), y, r * Math.cos(phi)); });
  const n = pos.length, group = new THREE.Group();
  let len = 0; for (let i = 0; i < n; i++) len += pos[i].distanceTo(pos[(i + 1) % n]);
  const twists = Math.round(len / 0.055);
  for (let k = 0; k < 3; k++) {
    const pts = [];
    for (let i = 0; i < n; i++) {
      const p = pos[i], t = pos[(i + 1) % n].clone().sub(pos[(i - 1 + n) % n]).normalize();
      const out = V(p.x, 0, p.z).normalize();
      const nrm = out.clone().sub(t.clone().multiplyScalar(out.dot(t))).normalize();
      const bin = V().crossVectors(t, nrm);
      const th = i / n * twists * TAU + k * TAU / 3;
      pts.push(p.clone().addScaledVector(nrm, rho * Math.cos(th)).addScaledVector(bin, rho * Math.sin(th)));
    }
    group.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), Math.round(n * 1.6), rho * 0.95, 6, true), gold));
  }
  return group;
}
function skull() {
  const g = new THREE.Group();
  const add = (geo, mat, x, y, z, sx = 1, sy = 1, sz = 1) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.scale.set(sx, sy, sz); g.add(m); };
  const ball = new THREE.SphereGeometry(1, 24, 16), box = new THREE.BoxGeometry(1, 1, 1);
  add(ball, gold, 0, 0.012, 0, 0.05, 0.054, 0.028);
  add(ball, gold, -0.024, -0.012, 0.01, 0.02, 0.018, 0.018); add(ball, gold, 0.024, -0.012, 0.01, 0.02, 0.018, 0.018);
  add(box, gold, 0, -0.034, 0.006, 0.034, 0.02, 0.022);
  add(ball, socket, -0.019, 0.002, 0.024, 0.017, 0.019, 0.01); add(ball, socket, 0.019, 0.002, 0.024, 0.017, 0.019, 0.01);
  add(ball, socket, 0, -0.018, 0.026, 0.007, 0.01, 0.006);
  add(box, socket, 0, -0.033, 0.0175, 0.03, 0.0028, 0.002);
  for (let i = -2; i <= 2; i++) add(box, socket, i * 0.0066, -0.033, 0.0175, 0.0016, 0.015, 0.002);
  return g;
}
function fringe() {
  const rng = mulberry32(5), P = [], N = [], I = [];
  for (let k = 0; k < 300; k++) {
    const phi = rng() * TAU, r = 0.99 + rng() * 0.02, L = 0.2 + rng() * 0.34, dphi = (rng() - 0.5) * 0.6, pts = [];
    for (let i = 0; i <= 6; i++) {
      const t = i / 6, rr = r + L * t, ph = phi + dphi * t * t + (rng() - 0.5) * 0.03;
      pts.push(V(rr * Math.sin(ph), brimTop(Math.min(rr, BRIM)) + 0.012 + 0.03 * Math.sin(t * Math.PI) * rng() + (i === 0 ? 0.03 : 0), rr * Math.cos(ph)));
    }
    const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, 0.0055 + rng() * 0.003, 5, false);
    const base = P.length / 3;
    P.push(...geo.attributes.position.array); N.push(...geo.attributes.normal.array);
    for (const x of geo.index.array) I.push(base + x);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
  g.setIndex(I);
  return new THREE.Mesh(g, goldCord);
}
function buildHat() {
  hat.add(crown(), brim());
  for (const [y0, y1] of [[1.14, 1.4], [0.7, 0.96], [0.26, 0.52]]) {
    hat.add(band(y0, y1), rope(y0, y1));
    const { rr, Sx } = bandShape(y0, y1), ym = (y0 + y1) / 2;
    for (const side of [-1, 1]) {
      const phi = side * (Sx - 0.15) / rr, r = rc(ym) + 0.055;
      const s = skull(); s.position.set(r * Math.sin(phi), ym, r * Math.cos(phi)); s.rotation.y = phi * 0.35; s.scale.setScalar(2.0);
      hat.add(s);
    }
  }
  hat.add(fringe());
}

// ---------- the globe: one light for every group, in bands by where the list places it ----------
const R = 1.30, CY = 0.10, TILT = 0.30;                           // radius, height of the centre, lean of the axis
const BANDS = [                                                   // from the top of the globe to the bottom
  ['none', 0x8d6f86], ['China', 0xff5a5f], ['Russia', 0x5aa9ff], ['Iran', 0x46d39a], ['North Korea', 0xffb347],
  ['countries', 0xc9a0ff], ['crime', 0xffffff], ['other', 0xb48aa8], ['none', 0x8d6f86],
];
const stand = new THREE.Group(); stand.position.y = CY; stand.rotation.z = TILT; world.add(stand);      // solid: what holds the globe
const globe = new THREE.Group(); globe.position.y = CY; globe.rotation.z = TILT;                        // lights and lines
const rows = [], merid = new THREE.Group(), tilt = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, TILT));
let scanRing, total = 0;
const lit = {};                                                   // two sets of lights: 'named' (a band with a colour) and 'quiet' (no country named)

function sprite() {
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.30, 'rgba(255,255,255,.85)'); r.addColorStop(0.6, 'rgba(255,255,255,.20)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c);
}
const glowLine = (c, o) => { const m = new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false }); m.toneMapped = false; return m; };

function buildGlobe(stats) {
  const named = ['China', 'Russia', 'Iran', 'North Korea'];
  const count = Object.fromEntries(stats.countries.map(c => [c.name, c.groups]));
  const rest = stats.countries.filter(c => !named.includes(c.name)).reduce((s, c) => s + c.groups, 0);
  const upper = Math.ceil(stats.not_stated / 2);
  const sizes = [upper, ...named.map(n => count[n] || 0), rest, stats.crime, stats.other, stats.not_stated - upper];
  total = sizes.reduce((a, b) => a + b, 0);
  if (total !== stats.groups) throw new Error(`the bands hold ${total} lights, the list has ${stats.groups} groups`);

  // a band's share of the globe's height is its share of the groups (equal heights of a sphere have equal areas)
  const step = Math.sqrt(4 * Math.PI * R * R / total), rng = mulberry32(11);
  let top = 1;
  sizes.forEach((n, b) => {
    const bottom = top - 2 * n / total, latTop = Math.asin(Math.max(-1, Math.min(1, top))), latBottom = Math.asin(Math.max(-1, Math.min(1, bottom)));
    const k = Math.max(1, Math.round((latTop - latBottom) * R / step));
    const lats = Array.from({ length: k }, (_, i) => latTop - (i + 0.5) / k * (latTop - latBottom));
    const share = lats.map(l => Math.cos(l)), sum = share.reduce((a, c) => a + c, 0);
    const exact = share.map(s => n * s / sum), whole = exact.map(Math.floor);
    let left = n - whole.reduce((a, c) => a + c, 0);
    exact.map((e, i) => [e - whole[i], i]).sort((a, c) => c[0] - a[0]).forEach(([, i]) => { if (left-- > 0) whole[i]++; });
    lats.forEach((lat, i) => { if (whole[i]) rows.push({ lat, n: whole[i], move: Math.max(1, Math.round(whole[i] / 12)), start: rng(), band: b, twinkle: Array.from({ length: whole[i] }, () => [rng(), 1 + Math.floor(rng() * 3)]) }); });
    if (b > 0) {                                                  // a thin line where one band ends and the next begins
      const line = new THREE.Mesh(new THREE.TorusGeometry(R * Math.cos(latTop), 0.0028, 5, 200), glowLine(ACCENT, 0.34));
      line.rotation.x = Math.PI / 2; line.position.y = R * Math.sin(latTop); globe.add(line);
    }
    top = bottom;
  });

  const dot = sprite();
  for (const [kind, size] of [['quiet', 0.20], ['named', 0.285]]) {     // three.js counts point sizes as if the lens were 90 degrees wide
    const n = rows.filter(r => (BANDS[r.band][0] === 'none') === (kind === 'quiet')).reduce((a, r) => a + r.n, 0), geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    geo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 4), 4));
    const points = new THREE.Points(geo, new THREE.PointsMaterial({ size, map: dot, transparent: true, depthWrite: false, toneMapped: false, vertexColors: true }));
    points.frustumCulled = false; globe.add(points); lit[kind] = geo;
  }

  for (let i = 0; i < 12; i++) {                                  // twelve meridians; in one loop each moves on to the next one's place
    const m = new THREE.Mesh(new THREE.TorusGeometry(R, 0.0022, 5, 200, Math.PI), glowLine(ACCENT, 0.20));
    m.rotation.set(0, i / 12 * TAU, Math.PI / 2); merid.add(m);
  }
  globe.add(merid);
  scanRing = new THREE.Mesh(new THREE.TorusGeometry(1, 0.007, 6, 240), glowLine(0xffd6ee, 1)); scanRing.rotation.x = Math.PI / 2; globe.add(scanRing);

  // the stand: a steel ring from pole to pole, a pin at each pole, as on a desk globe
  const steel = M({ color: 0x3a2f38, metalness: 0.95, roughness: 0.26, envMapIntensity: 1.8 });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(R + 0.085, 0.017, 10, 240), steel); stand.add(ring);
  for (const s of [-1, 1]) {
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.10, 12), gold); pin.position.y = s * (R + 0.04); stand.add(pin);
    const ball = new THREE.Mesh(new THREE.SphereGeometry(0.036, 20, 14), gold); ball.position.y = s * (R + 0.085); stand.add(ball);
  }
}

const white = new THREE.Color(0xffffff), col = new THREE.Color(), bandCol = BANDS.map(b => new THREE.Color(b[1]));
function setGlobe(p) {
  const scanY = R * (1 - 2 * p), v = V();                         // the reading ring: from the top of the globe to the bottom
  const fade = Math.sin(Math.PI * p) ** 0.6;                      // it fades in at the top and out at the bottom, so the loop has no seam
  const at = { quiet: 0, named: 0 };
  for (const r of rows) {
    const y = R * Math.sin(r.lat), rad = R * Math.cos(r.lat), quiet = BANDS[r.band][0] === 'none', geo = lit[quiet ? 'quiet' : 'named'];
    const read = fade * Math.exp(-(((y - scanY) / 0.11) ** 2));
    for (let j = 0; j < r.n; j++) {
      const k = at[quiet ? 'quiet' : 'named']++;
      const a = (r.start + (j + r.move * p) / r.n) * TAU;
      v.set(rad * Math.cos(a), y, rad * Math.sin(a));
      geo.attributes.position.setXYZ(k, v.x, v.y, v.z);
      const front = (v.applyQuaternion(tilt).z / R + 1) / 2;       // 1 = facing us, 0 = at the back of the globe
      const [phase, beats] = r.twinkle[j], pulse = 0.82 + 0.18 * Math.sin(TAU * (p * beats + phase));
      const base = (quiet ? 0.62 : 1.0) * (0.26 + 0.74 * front ** 1.3) * pulse;
      col.copy(bandCol[r.band]).lerp(white, Math.min(1, read * 0.85));
      geo.attributes.color.setXYZW(k, col.r, col.g, col.b, Math.min(1, base + read * 0.75));
    }
  }
  for (const geo of Object.values(lit)) { geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true; }
  merid.rotation.y = p * TAU / 12;
  const rr = Math.sqrt(Math.max(1e-6, R * R - scanY * scanY));
  scanRing.scale.set(rr, rr, 1); scanRing.position.y = scanY; scanRing.material.opacity = 0.9 * fade;
}

// ---------- fx: rings on the floor, sparks rising from it ----------
const fx = new THREE.Group(); scene.add(fx); fx.add(globe);
const ringMat = (c, o) => { const m = new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false, side: THREE.DoubleSide }); m.toneMapped = false; return m; };
const flat = (r0, r1, mat, y) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 200), mat); m.rotation.x = -Math.PI / 2; m.position.y = FLOOR + y; fx.add(m); return m; };
flat(2.96, 3.005, ringMat(ACCENT, 0.85), 0.002); flat(3.12, 3.133, ringMat(0xffffff, 0.22), 0.002);
const rings = [0, 1 / 3, 2 / 3].map(off => ({ m: flat(0.986, 1, ringMat(ACCENT, 0), 0.003), off }));
const SPARKS = 260, hot = new THREE.Color(0xffeaf6), mid = new THREE.Color(ACCENT), cold = new THREE.Color(0x4a1038), tint = new THREE.Color();
const sparkGeo = new THREE.BufferGeometry();
sparkGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(SPARKS * 3), 3)); sparkGeo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(SPARKS * 4), 4));
const sparks = new THREE.Points(sparkGeo, new THREE.PointsMaterial({ size: 0.15, map: sprite(), transparent: true, depthWrite: false, toneMapped: false, vertexColors: true }));   // three.js counts point sizes as if the lens were 90 degrees wide
sparks.frustumCulled = false; fx.add(sparks);
const rnd = mulberry32(41), seeds = Array.from({ length: SPARKS }, () => [rnd(), rnd(), rnd(), rnd(), rnd()]);
function setSparks(p) {
  const v = V();
  seeds.forEach((s, i) => {                                      // born and gone within the loop, once or twice; they rise outside the globe
    const t = (p * (1 + Math.floor(s[4] * 2)) + s[0]) % 1, a = s[1] * TAU, r = 1.9 + 1.9 * s[2];
    v.set(Math.sin(a) * r + 0.10 * Math.sin(TAU * (t * 2 + s[0])), FLOOR + t * (0.7 + 1.9 * s[3]), Math.cos(a) * r * 0.8);
    const age = 0.2 + 0.8 * t, alpha = 0.85 * Math.min(1, t * 8) * (1 - t) ** 1.1;
    tint.copy(hot).lerp(mid, Math.min(1, age * 2.2)).lerp(cold, Math.max(0, age * 1.6 - 0.6));
    sparkGeo.attributes.position.setXYZ(i, v.x, v.y, v.z); sparkGeo.attributes.color.setXYZW(i, tint.r, tint.g, tint.b, alpha);
  });
  sparkGeo.attributes.position.needsUpdate = true; sparkGeo.attributes.color.needsUpdate = true;
}

function setPhase(p) {
  spin.position.set(0, HAT_Y + 0.022 * Math.sin(p * TAU * 2), 0);
  spin.rotation.set(0, TAU * p - 0.62 * Math.sin(TAU * p), 0);      // one turn, slow while face-on
  setGlobe(p);
  for (const r of rings) { const t = (p + r.off) % 1; r.m.scale.setScalar(1.9 + t * 1.6); r.m.material.opacity = Math.pow(1 - t, 1.5) * 0.7 * Math.min(1, t * 8); }
  setSparks(p);
}

const depthOnly = new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide });
window.renderFrame = (p, layer = 'solid') => {
  setPhase(p); renderer.clear();
  if (layer === 'fx') {
    fx.visible = false; world.visible = true; scene.overrideMaterial = depthOnly; renderer.render(scene, camera); scene.overrideMaterial = null;
    fx.visible = true; world.visible = false; renderer.render(scene, camera); world.visible = true;
  } else {
    const upside = layer === 'mirror'; fx.visible = false;
    world.scale.y = upside ? -1 : 1; world.position.y = upside ? 2 * FLOOR : 0; world.updateMatrixWorld(true);
    renderer.render(scene, camera);
    world.scale.y = 1; world.position.y = 0; world.updateMatrixWorld(true);
  }
  return canvas.toDataURL('image/png');
};
window.floorY = () => { const v = V(0, FLOOR, 0).project(camera); return (1 - v.y) / 2 * H; };
window.glInfo = () => { const gl = renderer.getContext(), e = gl.getExtension('WEBGL_debug_renderer_info'); return e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER); };
window.lightCount = () => total;

try {
  const stats = await (await fetch('../../data/stats.json')).json();
  buildHat(); buildGlobe(stats); setPhase(0); document.body.dataset.ready = '1';
}
catch (e) { document.body.dataset.error = String(e && e.stack || e); }
