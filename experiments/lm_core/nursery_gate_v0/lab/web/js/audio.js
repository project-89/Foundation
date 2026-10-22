// Hearing the substrate: the worklet voices the state (audio-worklet.js); short event sounds mark what the organism
// does (a reward, a failed read, an EP write, a new memory, a restart). Sound starts only on a click (browser rule).

import { $, clamp } from "./util.js";

class Sound {
  constructor() {
    this.ctx = null; this.node = null; this.on = false; this.mode = "piano"; this.volume = 0.7;
    this.level = 0;
  }
  async start() {
    if (!this.ctx) {
      this.ctx = new AudioContext({ latencyHint: "interactive" });
      await this.ctx.audioWorklet.addModule("/js/audio-worklet.js");
      this.node = new AudioWorkletNode(this.ctx, "substrate-synth", { outputChannelCount: [2] });
      this.node.port.onmessage = (e) => { this.level = e.data.level || 0; };
      this.master = this.ctx.createGain(); this.master.gain.value = this.volume;
      const comp = this.ctx.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 4;
      this.verb = this.ctx.createConvolver(); this.verb.buffer = this.impulse(2.8);
      const wet = this.ctx.createGain(); wet.gain.value = 0.32;
      this.bus = this.ctx.createGain();
      this.node.connect(this.bus);
      this.bus.connect(comp); this.bus.connect(this.verb); this.verb.connect(wet); wet.connect(comp);
      comp.connect(this.master); this.master.connect(this.ctx.destination);
      this.node.port.postMessage({ mode: this.mode });
    }
    await this.ctx.resume();
    this.on = true;
  }
  stop() { this.on = false; if (this.ctx) this.ctx.suspend(); }
  setMode(m) { this.mode = m; if (this.node) this.node.port.postMessage({ mode: m }); }
  setVolume(v) { this.volume = v; if (this.master) this.master.gain.setTargetAtTime(v, this.ctx.currentTime, 0.05); }
  impulse(sec) {
    const sr = this.ctx.sampleRate, n = Math.floor(sr * sec), b = this.ctx.createBuffer(2, n, sr);
    for (let c = 0; c < 2; c++) {
      const d = b.getChannelData(c);
      for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 2.6);
    }
    return b;
  }
  // the organism's state -> the synth (called once per animation frame)
  feed(org, d) {
    if (!this.on || !this.node || !d) return;
    const regAmp = new Float32Array(16), regPh = new Float32Array(16);
    for (let r = 0; r < org.nReg; r++) {
      regAmp[r] = Math.pow(clamp((d.regAmp[r] - 0.22) / 1.25, 0, 1), 1.6);
      let x = 0, y = 0;
      for (const k of org.regs[r]) { x += Math.cos(d.rel[k]); y += Math.sin(d.rel[k]); }
      regPh[r] = Math.atan2(y, x);
    }
    const mods = new Float32Array(6);
    [[0, 16], [32, 64], [16, 32]].forEach(([a, b], m) => {
      let zr = 0, zi = 0;
      for (let k = a; k < b; k++) { zr += d.amp[k] * Math.cos(d.ph[k]); zi += d.amp[k] * Math.sin(d.ph[k]); }
      mods[2 * m] = zr / (b - a); mods[2 * m + 1] = zi / (b - a);
    });
    this.node.port.postMessage({ state: { amp: d.amp, ph: d.rel, mouth: d.mouth, regAmp, regPh, mods, gain: 1 } });
  }
  // event sounds
  tone(freq, dur = 1.2, type = "sine", gain = 0.18, attack = 0.005, detune = 0) {
    if (!this.on) return;
    const t = this.ctx.currentTime, o = this.ctx.createOscillator(), g = this.ctx.createGain();
    o.type = type; o.frequency.value = freq; o.detune.value = detune;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(gain, t + attack); g.gain.exponentialRampToValueAtTime(1e-4, t + dur);
    o.connect(g); g.connect(this.bus); o.start(t); o.stop(t + dur + 0.05);
  }
  noise(dur = 0.6, f = 2400, q = 3, gain = 0.12) {
    if (!this.on) return;
    const t = this.ctx.currentTime, n = Math.floor(this.ctx.sampleRate * dur), b = this.ctx.createBuffer(1, n, this.ctx.sampleRate);
    const d = b.getChannelData(0);
    for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 2);
    const s = this.ctx.createBufferSource(); s.buffer = b;
    const bp = this.ctx.createBiquadFilter(); bp.type = "bandpass"; bp.frequency.setValueAtTime(f, t); bp.frequency.exponentialRampToValueAtTime(f * 2.2, t + dur); bp.Q.value = q;
    const g = this.ctx.createGain(); g.gain.value = gain;
    s.connect(bp); bp.connect(g); g.connect(this.bus); s.start(t);
  }
  reward() { this.tone(880, 1.6, "sine", 0.12); this.tone(1318.5, 1.3, "sine", 0.08, 0.01); this.tone(1760, 0.9, "sine", 0.04, 0.02); }
  failure() { this.tone(98, 0.5, "triangle", 0.18); this.tone(92.5, 0.55, "sine", 0.12); }
  write() { this.noise(0.45, 2600, 4, 0.06); }
  carve(r = 0) { const f = 220 * Math.pow(2, (r % 12) / 12); this.tone(f, 0.25, "triangle", 0.12); setTimeout(() => this.tone(f * 1.5, 0.5, "sine", 0.08), 90); }
  restart() { this.noise(1.2, 300, 1.2, 0.18); this.tone(55, 1.4, "sine", 0.18, 0.2); }
  note(r) { const SC = [146.83, 174.61, 196.0, 220.0, 261.63, 293.66, 349.23, 392.0, 440.0, 523.25, 587.33, 698.46, 783.99, 880.0, 1046.5, 1174.66]; this.tone(SC[r % 16], 1.8, "sine", 0.16, 0.004); this.tone(SC[r % 16] * 2.003, 1.0, "sine", 0.05, 0.004); }
}

export const sound = new Sound();

export function wireSoundButton() {
  const btn = $("#sound-btn"), meter = $("#sound-btn .meter i"), ctl = $("#sound-ctl"), mode = $("#sound-mode"), vol = $("#sound-vol");
  btn.addEventListener("click", async () => {
    if (sound.on) { sound.stop(); btn.setAttribute("aria-pressed", "false"); ctl.hidden = true; }
    else { await sound.start(); btn.setAttribute("aria-pressed", "true"); ctl.hidden = false; }
  });
  mode.addEventListener("click", () => { sound.setMode(sound.mode === "piano" ? "field" : "piano"); mode.textContent = sound.mode; });
  vol.addEventListener("input", () => sound.setVolume(+vol.value));
  const loop = () => { meter.style.width = `${clamp(sound.on ? sound.level * 70 : 0, 0, 100)}%`; requestAnimationFrame(loop); };
  loop();
}
