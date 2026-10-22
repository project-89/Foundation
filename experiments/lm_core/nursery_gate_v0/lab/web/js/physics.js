// The organism's per-frame observables in the browser (the same definitions as lab/engine/observables.py).
// State w_k = a_k e^{i theta_k}; couplings C (Hermitian, masked); energy
//   H = sum_k [-(mu_k/2) a^2 - (g_k/4) a^4 + (s_k/6) a^6] - sum_{k<j} Re(C_kj conj(w_k) w_j) + lam sum_{m<m'} A_m A_m'.
// A bond (k, j) is satisfied when theta_k - theta_j = arg C_kj: its alignment c_kj = cos(theta_k - theta_j - arg C_kj),
// its energy -|C_kj| a_k a_j c_kj, and the torque it puts on k is |C_kj| a_k a_j sin(theta_j - theta_k + arg C_kj).
// The CLR's survival line (CLRBondCollapse.lean): a bond keeps its coupling iff its mean alignment exceeds 4/r* = 0.578.

export const CLR_LINE = 4 / 6.92;

export class Organism {
  constructor(meta) {
    this.meta = meta;
    this.N = meta.N || 64;
    this.regs = meta.registers;
    this.nReg = this.regs.length;
    this.codes = meta.codes;
    this.nAct = this.codes.length;
    const b = meta.body;
    this.mu = new Float32Array(this.N); this.g = new Float32Array(this.N); this.s = new Float32Array(this.N);
    for (let k = 0; k < this.N; k++) {
      const hid = k >= 32;
      this.mu[k] = hid ? b.mu_h : b.mu_io;
      this.g[k] = hid ? b.g_h : -1;
      this.s[k] = hid ? b.s6_h : 0;
    }
    this.lam = b.lam;
    this.regOf = new Int16Array(this.N).fill(-1);
    this.regs.forEach((u, r) => u.forEach((k) => (this.regOf[k] = r)));
    this.cIndex = meta.c_index;
    const ed = [];
    this.cIndex.forEach(([i, j], n) => { if (i >= 32 || j >= 32) ed.push(n); });
    this.edgeSlots = Int32Array.from(ed);
    this.nEdges = ed.length;
    this.ei = new Int16Array(this.nEdges); this.ej = new Int16Array(this.nEdges);
    ed.forEach((n, e) => { this.ei[e] = this.cIndex[n][0]; this.ej[e] = this.cIndex[n][1]; });
    this.Cre = new Float32Array(this.N * this.N); this.Cim = new Float32Array(this.N * this.N);
    this.eMag = new Float32Array(this.nEdges); this.eArg = new Float32Array(this.nEdges);
    this.cmax = 1;
    this.snapshot = -1;
    this.codeCos = this.codes.map((c) => Float32Array.from(c, Math.cos));
    this.codeSin = this.codes.map((c) => Float32Array.from(c, Math.sin));
  }

  setC(vals, snapshot) {          // vals: Float32Array interleaved (re, im) on the coupling index
    const N = this.N, Cre = this.Cre, Cim = this.Cim;
    Cre.fill(0); Cim.fill(0);
    this.cIndex.forEach(([i, j], n) => {
      const re = vals[2 * n], im = vals[2 * n + 1];
      Cre[i * N + j] = re; Cim[i * N + j] = im;
      Cre[j * N + i] = re; Cim[j * N + i] = -im;
    });
    let mx = 1e-9;
    for (let e = 0; e < this.nEdges; e++) {
      const n = this.edgeSlots[e], re = vals[2 * n], im = vals[2 * n + 1];
      this.eMag[e] = Math.hypot(re, im); this.eArg[e] = Math.atan2(im, re);
      if (this.eMag[e] > mx) mx = this.eMag[e];
    }
    this.cmax = mx;
    this.snapshot = snapshot;
  }
}

export function makeDerived(org) {
  const N = org.N;
  return {
    amp: new Float32Array(N), ph: new Float32Array(N), rel: new Float32Array(N),
    regAmp: new Float32Array(org.nReg), regCoh: new Float32Array(org.nReg), drive: new Float32Array(org.nReg),
    mouth: new Float32Array(org.nAct), align: new Float32Array(org.nEdges), torque: new Float32Array(org.nEdges),
    coh: { P: 0, L: 0, H: 0 }, energy: 0, ePot: 0, eBond: 0, eInh: 0, ampMean: { P: 0, L: 0, H: 0 },
    winner: -1, action: -1, psi: 0, bondsAbove: 0,
  };
}

function coh(ph, a, b) {
  let x = 0, y = 0;
  for (let k = a; k < b; k++) { x += Math.cos(ph[k]); y += Math.sin(ph[k]); }
  return Math.hypot(x, y) / (b - a);
}

export function derive(org, re, im, d) {
  const N = org.N, { amp, ph, rel } = d;
  let zx = 0, zy = 0;
  for (let k = 0; k < N; k++) {
    amp[k] = Math.hypot(re[k], im[k]);
    ph[k] = Math.atan2(im[k], re[k]);
    if (k < 16) { zx += re[k]; zy += im[k]; }
  }
  const psi = Math.atan2(zy, zx);
  d.psi = psi;
  for (let k = 0; k < N; k++) { let x = ph[k] - psi; x -= Math.round(x / (2 * Math.PI)) * 2 * Math.PI; rel[k] = x; }
  d.coh.P = coh(ph, 0, 16); d.coh.L = coh(ph, 16, 32); d.coh.H = coh(ph, 32, N);
  let sP = 0, sL = 0, sH = 0;
  for (let k = 0; k < 16; k++) sP += amp[k];
  for (let k = 16; k < 32; k++) sL += amp[k];
  for (let k = 32; k < N; k++) sH += amp[k];
  d.ampMean.P = sP / 16; d.ampMean.L = sL / 16; d.ampMean.H = sH / (N - 32);
  let best = -1, bestA = -1;
  for (let r = 0; r < org.nReg; r++) {
    const u = org.regs[r];
    let a = 0, x = 0, y = 0;
    for (const k of u) { a += amp[k]; x += Math.cos(ph[k]); y += Math.sin(ph[k]); }
    d.regAmp[r] = a / u.length;
    d.regCoh[r] = Math.hypot(x, y) / u.length;
    if (d.regAmp[r] > bestA) { bestA = d.regAmp[r]; best = r; }
    let dr = 0;
    for (const k of u) {
      let hx = 0, hy = 0;
      for (let j = 0; j < 16; j++) {
        const cr = org.Cre[k * N + j], ci = org.Cim[k * N + j];
        hx += cr * re[j] - ci * im[j]; hy += cr * im[j] + ci * re[j];
      }
      dr += Math.hypot(hx, hy);
    }
    d.drive[r] = dr / u.length;
  }
  d.winner = best;
  let bestM = -1;
  for (let a = 0; a < org.nAct; a++) {
    let x = 0, y = 0;
    const cc = org.codeCos[a], cs = org.codeSin[a];
    for (let j = 0; j < 16; j++) {
      const c = Math.cos(ph[16 + j]), s = Math.sin(ph[16 + j]);
      x += c * cc[j] + s * cs[j]; y += s * cc[j] - c * cs[j];
    }
    d.mouth[a] = Math.hypot(x, y) / 16;
    if (d.mouth[a] > bestM) { bestM = d.mouth[a]; d.action = a; }
  }
  let ePot = 0;
  for (let k = 0; k < N; k++) {
    const a2 = amp[k] * amp[k];
    ePot += -(org.mu[k] / 2) * a2 - (org.g[k] / 4) * a2 * a2 + (org.s[k] / 6) * a2 * a2 * a2;
  }
  let eBond = 0, above = 0;
  for (let e = 0; e < org.nEdges; e++) {
    const i = org.ei[e], j = org.ej[e], m = org.eMag[e];
    const dphi = ph[i] - ph[j] - org.eArg[e];
    const c = Math.cos(dphi);
    d.align[e] = c;
    d.torque[e] = -m * amp[i] * amp[j] * Math.sin(dphi);
    eBond -= m * amp[i] * amp[j] * c;
    if (m > 0.05 * org.cmax && c > CLR_LINE) above++;
  }
  d.bondsAbove = above;
  let eInh = 0;
  if (org.lam) {
    let sum = 0, sq = 0;
    for (let r = 0; r < org.nReg; r++) {
      let A = 0;
      for (const k of org.regs[r]) A += amp[k] * amp[k];
      sum += A; sq += A * A;
    }
    eInh = org.lam * 0.5 * (sum * sum - sq);
  }
  d.ePot = ePot; d.eBond = eBond; d.eInh = eInh;
  d.energy = ePot + eBond + eInh;
  return d;
}

// the pattern a register's couplings answer best: the phases of the top right singular vector of its key rows
// (2 x 16 complex) approximated by the power method on K^H K
export function keyPattern(org, r, rows = "key") {
  const N = org.N, u = org.regs[r];
  const cols = rows === "key" ? [0, 16] : [16, 32];
  const n = 16;
  const Kr = [], Ki = [];
  for (const k of u) {
    const xr = new Float32Array(n), xi = new Float32Array(n);
    for (let j = 0; j < n; j++) { xr[j] = org.Cre[k * N + cols[0] + j]; xi[j] = org.Cim[k * N + cols[0] + j]; }
    Kr.push(xr); Ki.push(xi);
  }
  let vr = new Float32Array(n).fill(1 / 4), vi = new Float32Array(n);
  for (let it = 0; it < 30; it++) {
    const yr = [], yi = [];
    for (let a = 0; a < Kr.length; a++) {
      let sr = 0, si = 0;
      for (let j = 0; j < n; j++) { sr += Kr[a][j] * vr[j] - Ki[a][j] * vi[j]; si += Kr[a][j] * vi[j] + Ki[a][j] * vr[j]; }
      yr.push(sr); yi.push(si);
    }
    const nr = new Float32Array(n), ni = new Float32Array(n);
    for (let j = 0; j < n; j++) {
      let sr = 0, si = 0;
      for (let a = 0; a < Kr.length; a++) { sr += Kr[a][j] * yr[a] + Ki[a][j] * yi[a]; si += Kr[a][j] * yi[a] - Ki[a][j] * yr[a]; }
      nr[j] = sr; ni[j] = si;
    }
    let norm = 0;
    for (let j = 0; j < n; j++) norm += nr[j] * nr[j] + ni[j] * ni[j];
    norm = Math.sqrt(norm) || 1;
    for (let j = 0; j < n; j++) { vr[j] = nr[j] / norm; vi[j] = ni[j] / norm; }
  }
  const ph = new Float32Array(n), mag = new Float32Array(n);
  let s = 0;
  for (let j = 0; j < n; j++) { ph[j] = Math.atan2(vi[j], vr[j]); mag[j] = Math.hypot(vr[j], vi[j]); s += mag[j]; }
  return { ph, mag, strength: s };
}

// the action a register's answer couplings would produce on L: the code best matching the phases of C[L, u]
export function registerAnswer(org, r) {
  const N = org.N, u = org.regs[r];
  const zr = new Float32Array(16), zi = new Float32Array(16);
  let tot = 0;
  for (const k of u) for (let j = 0; j < 16; j++) {
    zr[j] += org.Cre[(16 + j) * N + k]; zi[j] += org.Cim[(16 + j) * N + k];
  }
  for (let j = 0; j < 16; j++) tot += Math.hypot(zr[j], zi[j]);
  let best = -1, bm = -1;
  const ov = [];
  for (let a = 0; a < org.nAct; a++) {
    let x = 0, y = 0;
    for (let j = 0; j < 16; j++) {
      const p = Math.atan2(zi[j], zr[j]) - org.codes[a][j];
      x += Math.cos(p); y += Math.sin(p);
    }
    const m = Math.hypot(x, y) / 16;
    ov.push(m);
    if (m > bm) { bm = m; best = a; }
  }
  return { action: tot > 1e-6 ? best : -1, overlap: bm, strength: tot / 16, overlaps: ov };
}
