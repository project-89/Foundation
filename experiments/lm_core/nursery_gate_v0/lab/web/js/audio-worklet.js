// The substrate synthesizer (an AudioWorklet). It receives the organism's state about 60 times a second and sounds it.
//
// FIELD (physical): the organism's dynamics are written in a rotating frame, w_k(t) = a_k e^{i theta_k}. Back in a lab
// frame every oscillator of a module rides one carrier, s_k(t) = a_k cos(w_m t + theta_k), and a module's sound is
// Re(e^{i w_m t} sum_k w_k): one tone whose loudness is the module's order parameter |sum w_k| and whose pitch bends with
// the mean phase's motion. Synchrony is heard as a full tone, disorder as near silence and beating.
// PIANO (Michael's picture: memories are tuned strings that a cue plays): each register is a string tuned to a
// pentatonic scale, sounding with its engagement (its amplitude above the quiet state), its phase riding on the carrier;
// the senses are a pad whose partials follow the sensory amplitudes; the mouth's four actions are bells whose loudness is
// MOUTH's agreement with each code (sharpened, so only a decided answer rings).

const TAU = Math.PI * 2;
const SCALE = [146.83, 174.61, 196.0, 220.0, 261.63, 293.66, 349.23, 392.0, 440.0, 523.25, 587.33, 698.46, 783.99, 880.0, 1046.5, 1174.66];
const BELLS = [293.66, 349.23, 440.0, 523.25];
const PARTIALS = [1, 2.003, 3.01, 4.03];
const PWEIGHT = [1, 0.42, 0.2, 0.09];

class SubstrateSynth extends AudioWorkletProcessor {
  constructor() {
    super();
    this.mode = "piano";
    this.t = 0;
    this.tgt = { amp: new Float32Array(64), ph: new Float32Array(64), mouth: new Float32Array(4), mods: new Float32Array(6), regAmp: new Float32Array(16), regPh: new Float32Array(16), gain: 0 };
    this.cur = { amp: new Float32Array(64), mouth: new Float32Array(4), regAmp: new Float32Array(16), mods: new Float32Array(6), gain: 0 };
    this.ph = new Float64Array(16 * 4 + 16 + 4 * 2 + 3);
    this.thPrev = new Float32Array(16);
    this.thRegCur = new Float32Array(16);
    this.modPh = new Float32Array(3);
    this.level = 0;
    this.port.onmessage = (e) => {
      const m = e.data;
      if (m.mode) this.mode = m.mode;
      if (m.state) {
        const s = m.state, T = this.tgt;
        T.amp.set(s.amp); T.ph.set(s.ph); T.mouth.set(s.mouth); T.regAmp.set(s.regAmp); T.regPh.set(s.regPh); T.mods.set(s.mods);
        T.gain = s.gain;
      }
    };
  }

  process(_in, outputs) {
    const out = outputs[0];
    const L = out[0], R = out[1] || out[0];
    const n = L.length, sr = sampleRate;
    const T = this.tgt, C = this.cur;
    const k = 1 - Math.exp(-n / (sr * 0.045));          // ~45 ms parameter smoothing
    for (let r = 0; r < 16; r++) {
      C.regAmp[r] += (T.regAmp[r] - C.regAmp[r]) * k;
      let d = T.regPh[r] - this.thRegCur[r];
      d -= Math.round(d / TAU) * TAU;
      this.thRegCur[r] += d * k;
    }
    for (let a = 0; a < 4; a++) C.mouth[a] += (T.mouth[a] - C.mouth[a]) * k;
    for (let i = 0; i < 64; i++) C.amp[i] += (T.amp[i] - C.amp[i]) * k;
    for (let i = 0; i < 6; i++) C.mods[i] += (T.mods[i] - C.mods[i]) * k;
    C.gain += (T.gain - C.gain) * k;
    const P = this.ph;
    let peak = 0;
    for (let s = 0; s < n; s++) {
      let l = 0, rr = 0;
      if (this.mode === "piano") {
        for (let r = 0; r < 16; r++) {
          const e = C.regAmp[r];
          if (e < 1e-4) continue;
          const f0 = SCALE[r], pan = (r / 15) * 0.8 - 0.4;
          let v = 0;
          for (let q = 0; q < 4; q++) {
            const idx = r * 4 + q;
            P[idx] += (TAU * f0 * PARTIALS[q]) / sr;
            if (P[idx] > TAU) P[idx] -= TAU;
            v += PWEIGHT[q] * Math.sin(P[idx] + this.thRegCur[r] * (q + 1));
          }
          v *= e * 0.16;
          l += v * (0.5 - pan); rr += v * (0.5 + pan);
        }
        for (let j = 0; j < 16; j++) {                       // the senses: a pad on D2's harmonics
          const idx = 64 + j;
          P[idx] += (TAU * 73.42 * (j + 1)) / sr;
          if (P[idx] > TAU) P[idx] -= TAU;
          const v = Math.sin(P[idx]) * C.amp[j] * 0.006 / (1 + j * 0.35);
          l += v; rr += v;
        }
        for (let a = 0; a < 4; a++) {                       // the mouth: bells for the four actions
          const g = Math.pow(C.mouth[a], 6) * 0.22;
          if (g < 1e-5) continue;
          const i1 = 80 + 2 * a, i2 = i1 + 1;
          P[i1] += (TAU * BELLS[a]) / sr; P[i2] += (TAU * BELLS[a] * 2.76) / sr;
          if (P[i1] > TAU) P[i1] -= TAU; if (P[i2] > TAU) P[i2] -= TAU;
          const v = g * (Math.sin(P[i1]) + 0.25 * Math.sin(P[i2]));
          l += v * 0.6; rr += v * 0.6;
        }
      } else {
        // the field: each module's order parameter on one carrier (P 110 Hz, H 164.8 Hz, L 220 Hz)
        const F = [110, 164.81, 220];
        for (let m = 0; m < 3; m++) {
          const idx = 88 + m;
          P[idx] += (TAU * F[m]) / sr;
          if (P[idx] > TAU) P[idx] -= TAU;
          const zr = C.mods[2 * m], zi = C.mods[2 * m + 1];
          const v = (zr * Math.cos(P[idx]) - zi * Math.sin(P[idx])) * (m === 1 ? 0.2 : 0.07);
          const pan = (m - 1) * 0.5;
          l += v * (0.5 - pan * 0.6); rr += v * (0.5 + pan * 0.6);
        }
      }
      l *= C.gain; rr *= C.gain;
      L[s] = Math.tanh(l * 1.4); if (R !== L) R[s] = Math.tanh(rr * 1.4);
      const a = Math.abs(l) + Math.abs(rr);
      if (a > peak) peak = a;
    }
    this.level = Math.max(peak, this.level * 0.92);
    if ((this.t++ & 7) === 0) this.port.postMessage({ level: this.level });
    return true;
  }
}

registerProcessor("substrate-synth", SubstrateSynth);
