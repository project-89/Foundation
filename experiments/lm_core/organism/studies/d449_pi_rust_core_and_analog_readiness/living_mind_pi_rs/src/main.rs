//! Standalone zero-dependency CLI for Stage S13 (`d449_pi_rust_core_and_analog_readiness`):
//!   living_mind_pi_rs parity <in.bin> <out.bin> <vault_out.r3>
//!   living_mind_pi_rs bench  --seeds <csv> --out <bench.json>
//!   living_mind_pi_rs soak   --seeds <csv> --out <soak.json>
//!   living_mind_pi_rs analog --seeds <csv> --sweep-out <sweep.json> --conf-out <conf.json>

use living_mind_pi_rs::analog_emu::{
    evaluate_hardware_point, run_analog_on_device_learning, HardwarePoint,
};
use living_mind_pi_rs::baselines::{MatchedSmallRecurrent, NoLearningBaseline, OptimizedCpuEbm};
use living_mind_pi_rs::core::{CoreConfig, LivingMindCore};
use living_mind_pi_rs::learning::{
    enforce_local_gershgorin_cap, DampedSafeBgHbar, EpConfig, ReciprocalEpNetwork, SchedulerFlags,
};
use living_mind_pi_rs::vault::{sha256_hex, PayloadFiberVault, VaultPage};
use living_mind_pi_rs::wire::{GaugeWire, SoOperator};
use living_mind_pi_rs::{cosine_sim, host_peak_rss_bytes, DeterministicRng};
use std::env;
use std::fs;
use std::time::Instant;

// ============================================================================
// Binary reader/writer helpers for exact IEEE-754 parity I/O
// ============================================================================
struct BinReader<'a> {
    data: &'a [u8],
    pos: usize,
}

impl<'a> BinReader<'a> {
    fn new(data: &'a [u8]) -> Self {
        Self { data, pos: 0 }
    }
    fn read_u32(&mut self) -> u32 {
        let v = u32::from_le_bytes(self.data[self.pos..self.pos + 4].try_into().unwrap());
        self.pos += 4;
        v
    }
    fn read_u64(&mut self) -> u64 {
        let v = u64::from_le_bytes(self.data[self.pos..self.pos + 8].try_into().unwrap());
        self.pos += 8;
        v
    }
    fn read_f64(&mut self) -> f64 {
        let v = f64::from_le_bytes(self.data[self.pos..self.pos + 8].try_into().unwrap());
        self.pos += 8;
        v
    }
    fn read_f64_vec(&mut self, n: usize) -> Vec<f64> {
        let mut out = Vec::with_capacity(n);
        for _ in 0..n {
            out.push(self.read_f64());
        }
        out
    }
    fn read_u64_vec(&mut self, n: usize) -> Vec<u64> {
        let mut out = Vec::with_capacity(n);
        for _ in 0..n {
            out.push(self.read_u64());
        }
        out
    }
}

fn push_f64_slice(buf: &mut Vec<u8>, xs: &[f64]) {
    buf.extend_from_slice(&(xs.len() as u32).to_le_bytes());
    for &x in xs {
        buf.extend_from_slice(&x.to_le_bytes());
    }
}

// ============================================================================
// Subcommand 1: `parity` (exact Python-vs-Rust <= 1e-12 & 0-byte .r3 vault)
// ============================================================================
fn cmd_parity(in_path: &str, out_path: &str, vault_path: &str) {
    let raw = fs::read(in_path).expect("failed to read parity input binary");
    let mut r = BinReader::new(&raw);

    // 1. Core C0 + RestingGap + I_outer
    let dim = r.read_u32() as usize;
    let d_outer = r.read_u32() as usize;
    let m_outer = r.read_u32() as usize;
    let m_fast = r.read_u32() as usize;
    let m_tot = m_outer + m_fast;

    let mut cfg = CoreConfig::default();
    cfg.dim = dim;
    cfg.d_outer = d_outer;
    cfg.m_outer = m_outer;
    cfg.m_fast = m_fast;
    let mut core = LivingMindCore::new(cfg, 1);

    core.keys = r.read_f64_vec(m_tot * dim);
    core.vals = r.read_f64_vec(m_tot * dim);
    core.in_use = r.read_f64_vec(m_tot);
    core.z_re = r.read_f64_vec(m_tot);
    core.z_im = r.read_f64_vec(m_tot);
    core.omega = r.read_f64_vec(m_tot);
    core.z_ctx = r.read_f64_vec(dim);
    let query = r.read_f64_vec(dim);
    let filler_k = r.read_f64_vec(dim);
    let filler_v = r.read_f64_vec(dim);
    let commit_k = r.read_f64_vec(dim);
    let commit_v = r.read_f64_vec(dim);

    // 2. Wire inputs (exact Givens + Householder + cyclic push/pop)
    let n_givens = r.read_u32() as usize;
    let mut givens = Vec::with_capacity(n_givens);
    for _ in 0..n_givens {
        let i = r.read_u32() as usize;
        let j = r.read_u32() as usize;
        let theta = r.read_f64();
        givens.push((i, j, theta));
    }
    let n_house = r.read_u32() as usize;
    let mut hvecs = Vec::with_capacity(n_house);
    for _ in 0..n_house {
        hvecs.push(r.read_f64_vec(dim));
    }
    let twist_angle = r.read_f64();
    let wire_test_v = r.read_f64_vec(dim);

    let r_a = SoOperator::from_givens_and_householder(dim, d_outer, &givens, &hvecs);
    let r_push = SoOperator::cyclic_depth_push(dim, d_outer, twist_angle);
    let r_pop = r_push.transpose();
    let wire = GaugeWire {
        dim,
        d_outer,
        r_a: r_a.clone(),
        r_b: r_push.clone(),
        r_push: r_push.clone(),
        r_pop: r_pop.clone(),
    };

    // Execute recall tick (RestingGap + C0 RK4 settle + superposition readout)
    let y_recall = core.recall_tick(&query).to_vec();
    let z_re_after_recall = core.z_re.clone();
    let z_im_after_recall = core.z_im.clone();
    let power_after_recall = core.power_out.clone();

    // Execute I_outer commit then neutral filler token (verify exact 0.0 outer drift)
    core.step_context_token(&commit_k, &commit_v, 1.0, &wire, 0, false);
    let outer_snap = core.z_ctx[0..d_outer].to_vec();
    core.step_context_token(&filler_k, &filler_v, 0.0, &wire, 0, true);
    let z_ctx_after_filler = core.z_ctx.clone();
    let max_outer_drift = outer_snap
        .iter()
        .zip(core.z_ctx[0..d_outer].iter())
        .map(|(a, b)| (a - b).abs())
        .fold(0.0_f64, f64::max);

    // Wire transform & push/pop
    let mut wire_ra_v = vec![0.0; dim];
    r_a.apply_vec(&wire_test_v, &mut wire_ra_v);
    let mut wire_pushed = vec![0.0; dim];
    let mut wire_popped = vec![0.0; dim];
    r_push.apply_vec(&wire_test_v, &mut wire_pushed);
    r_pop.apply_vec(&wire_pushed, &mut wire_popped);

    // 3. C1 Centered EP + Local Gershgorin Cap + DampedSafeBgHbar
    let ep_in = r.read_u32() as usize;
    let ep_hid = r.read_u32() as usize;
    let ep_out = r.read_u32() as usize;
    let ep_steps = r.read_u32() as usize;
    let ep_beta = r.read_f64();
    let ep_cfg = EpConfig {
        in_dim: ep_in,
        hid_dim: ep_hid,
        out_dim: ep_out,
        n_settle_steps: ep_steps,
        beta: ep_beta,
        ..EpConfig::default()
    };
    let mut ep_net = ReciprocalEpNetwork::new(ep_cfg, 1);
    ep_net.k_fast = r.read_f64_vec(ep_hid * ep_hid);
    ep_net.w_ear = r.read_f64_vec(ep_hid * ep_in);
    ep_net.j_mouth = r.read_f64_vec(ep_out * ep_hid);
    ep_net.b_h = r.read_f64_vec(ep_hid);
    ep_net.b_y = r.read_f64_vec(ep_out);
    let ep_x = r.read_f64_vec(ep_in);
    let ep_yt = r.read_f64_vec(ep_out);

    let grads = ep_net
        .compute_centered_ep_gradients(&ep_x, &ep_yt, SchedulerFlags::c1_legal(), Some(ep_beta), Some(ep_steps))
        .expect("legal C1 EP failed");

    // Local Gershgorin cap
    let gcap_n = r.read_u32() as usize;
    let gcap_max = r.read_f64();
    let mut gcap_mat = r.read_f64_vec(gcap_n * gcap_n);
    let gcap_l1 = enforce_local_gershgorin_cap(&mut gcap_mat, gcap_n, gcap_max);

    // DampedSafeBgHbar trajectory (10 steps)
    let hb_n = r.read_u32() as usize;
    let hb_steps = r.read_u32() as usize;
    let mut hom = DampedSafeBgHbar::default();
    let mut hb_traj = Vec::with_capacity(hb_steps);
    for _ in 0..hb_steps {
        let dr = r.read_f64_vec(hb_n);
        let in_u: Vec<bool> = (0..hb_n).map(|_| r.read_u32() != 0).collect();
        let lit: Vec<bool> = (0..hb_n).map(|_| r.read_u32() != 0).collect();
        hb_traj.push(hom.update_from_masks(&dr, &in_u, &lit));
    }

    // 4. R3 PayloadFiber Vault + full SO(64) rotation
    let v_pages = r.read_u32() as usize;
    let mut vault = PayloadFiberVault::new(dim as u32);
    for _ in 0..v_pages {
        let page_id = r.read_u32();
        let n_rows = r.read_u32();
        let fiber_tag = r.read_u64();
        let n_fids = r.read_u32() as usize;
        let invariant_fiber = r.read_u64_vec(n_fids);
        let keys_geom = r.read_f64_vec((n_rows as usize) * dim);
        let vals_geom = r.read_f64_vec((n_rows as usize) * dim);
        vault.add_page(VaultPage {
            page_id,
            n_rows,
            fiber_tag,
            invariant_fiber,
            keys_geom,
            vals_geom,
        });
    }
    let q_rot_data = r.read_f64_vec(dim * dim);
    let q_rot = SoOperator::from_raw(dim, q_rot_data);
    let rot_vault = vault.transport_under_so_d(&q_rot);
    let r3_bytes = rot_vault.to_r3_bytes().expect("R3 serialization failed");
    fs::write(vault_path, &r3_bytes).expect("failed to write R3 vault");

    // Pack all float outputs in exact order
    let mut out = Vec::new();
    push_f64_slice(&mut out, &y_recall);
    push_f64_slice(&mut out, &z_re_after_recall);
    push_f64_slice(&mut out, &z_im_after_recall);
    push_f64_slice(&mut out, &power_after_recall);
    push_f64_slice(&mut out, &z_ctx_after_filler);
    push_f64_slice(&mut out, &[max_outer_drift, gcap_l1, hom.h_match_ema]);
    push_f64_slice(&mut out, &r_a.data);
    push_f64_slice(&mut out, &r_push.data);
    push_f64_slice(&mut out, &wire_ra_v);
    push_f64_slice(&mut out, &wire_pushed);
    push_f64_slice(&mut out, &wire_popped);
    push_f64_slice(&mut out, &grads.g_k);
    push_f64_slice(&mut out, &grads.g_w);
    push_f64_slice(&mut out, &grads.g_j);
    push_f64_slice(&mut out, &grads.g_bh);
    push_f64_slice(&mut out, &grads.g_by);
    push_f64_slice(&mut out, &gcap_mat);
    push_f64_slice(&mut out, &hb_traj);

    fs::write(out_path, &out).expect("failed to write parity output binary");
}

// ============================================================================
// Subcommand 2: `bench` (Fair Compiled-Rust vs Compiled-Rust Edge Benchmark)
// ============================================================================
fn percentile(sorted: &[f64], pct: f64) -> f64 {
    if sorted.is_empty() {
        return 0.0;
    }
    let idx = ((sorted.len() as f64 - 1.0) * pct).round() as usize;
    sorted[idx.min(sorted.len() - 1)]
}

struct BenchScaleRow {
    m_total: usize,
    lm_median_us: f64,
    lm_p95_us: f64,
    lm_mean_us: f64,
    lm_ticks_per_sec: f64,
    lm_recall_acc: f64,
    lm_recall_cos: f64,
    lm_resident_bytes: usize,
    ebm_median_us: f64,
    ebm_p95_us: f64,
    ebm_mean_us: f64,
    ebm_ticks_per_sec: f64,
    ebm_recall_acc: f64,
    ebm_recall_cos: f64,
    ebm_avg_steps: f64,
    ebm_resident_bytes: usize,
    rec_median_us: f64,
    rec_ticks_per_sec: f64,
    rec_recall_acc: f64,
    rec_resident_bytes: usize,
    speedup_vs_ebm: f64,
    edp_ratio_ebm_over_lm: f64,
    lm_uj_tick_2p5w: f64,
    lm_uj_tick_5p0w: f64,
    lm_uj_tick_8p0w: f64,
    ebm_uj_tick_5p0w: f64,
}

fn bench_one_scale(seed: u64, m_total: usize, n_queries: usize, n_timing_rounds: usize) -> BenchScaleRow {
    let dim = 64usize;
    let m_outer = 16usize;
    let m_fast = m_total - m_outer;
    let mut rng = DeterministicRng::from_seed_pair(seed, 1000 + (m_total as u64));

    let mut cfg = CoreConfig::default();
    cfg.dim = dim;
    cfg.m_outer = m_outer;
    cfg.m_fast = m_fast;
    let mut lm = LivingMindCore::new(cfg, seed);
    let mut ebm = OptimizedCpuEbm::new(dim, m_total);
    let mut rec = MatchedSmallRecurrent::new(dim, 64, seed);

    let mut keys = Vec::with_capacity(m_total);
    let mut vals = Vec::with_capacity(m_total);
    for i in 0..m_total {
        let k = rng.unit_vec(dim);
        let v = rng.unit_vec(dim);
        lm.write_slot(i, &k, &v);
        ebm.write_prototype(i, &k, &v);
        keys.push(k);
        vals.push(v);
    }
    ebm.rebuild_symmetric_coupling();

    // Train MatchedSmallRecurrent cleanly over the bank so it is a genuine trained comparator
    rec.lr = 0.14;
    rec.weight_decay = 0.0;
    for _ in 0..30 {
        for i in 0..m_total {
            rec.reset_hidden();
            rec.train_step(&keys[i], &vals[i]);
        }
    }

    // Generate fixed noisy query set (sphere noise L2 norm = 0.45 -> cos ~= 0.91)
    let mut queries = Vec::with_capacity(n_queries);
    let mut targets = Vec::with_capacity(n_queries);
    for q_idx in 0..n_queries {
        let slot = q_idx % m_total;
        let q = rng.noisy_unit_query(&keys[slot], 0.45);
        queries.push(q);
        targets.push(slot);
    }

    // Warm-up both engines to stabilize caches and CPU frequency
    for i in 0..64 {
        let q = &queries[i % n_queries];
        std::hint::black_box(lm.recall_tick(q));
        std::hint::black_box(ebm.recall_tick(q));
        rec.reset_hidden();
        std::hint::black_box(rec.forward_tick(q));
    }

    // Interleaved ABBA timing rounds (cancels thermal/frequency drift!)
    let mut lm_lat_us = Vec::with_capacity(n_timing_rounds * 2);
    let mut ebm_lat_us = Vec::with_capacity(n_timing_rounds * 2);
    let mut rec_lat_us = Vec::with_capacity(n_timing_rounds);
    let batch_len = n_queries;

    for round in 0..n_timing_rounds {
        let lm_first = (round % 2) == 0;
        if lm_first {
            let t0 = Instant::now();
            for q in &queries {
                std::hint::black_box(lm.recall_tick(q));
            }
            let dt_lm = t0.elapsed().as_secs_f64() * 1e6 / (batch_len as f64);
            lm_lat_us.push(dt_lm);

            let t1 = Instant::now();
            for q in &queries {
                std::hint::black_box(ebm.recall_tick(q));
            }
            let dt_ebm = t1.elapsed().as_secs_f64() * 1e6 / (batch_len as f64);
            ebm_lat_us.push(dt_ebm);
        } else {
            let t1 = Instant::now();
            for q in &queries {
                std::hint::black_box(ebm.recall_tick(q));
            }
            let dt_ebm = t1.elapsed().as_secs_f64() * 1e6 / (batch_len as f64);
            ebm_lat_us.push(dt_ebm);

            let t0 = Instant::now();
            for q in &queries {
                std::hint::black_box(lm.recall_tick(q));
            }
            let dt_lm = t0.elapsed().as_secs_f64() * 1e6 / (batch_len as f64);
            lm_lat_us.push(dt_lm);
        }

        let t2 = Instant::now();
        for q in &queries {
            rec.reset_hidden();
            std::hint::black_box(rec.forward_tick(q));
        }
        rec_lat_us.push(t2.elapsed().as_secs_f64() * 1e6 / (batch_len as f64));
    }

    // Accuracy & cosine evaluation on exact same queries
    let mut lm_hits = 0usize;
    let mut lm_cos_sum = 0.0;
    let mut ebm_hits = 0usize;
    let mut ebm_cos_sum = 0.0;
    let mut ebm_steps_sum = 0usize;
    let mut rec_hits = 0usize;

    for (q, &tgt_slot) in queries.iter().zip(targets.iter()) {
        let y_lm = lm.recall_tick(q);
        let c_lm = cosine_sim(y_lm, &vals[tgt_slot]);
        lm_cos_sum += c_lm;
        if c_lm > 0.85 {
            lm_hits += 1;
        }

        let (y_ebm, steps) = ebm.recall_tick(q);
        ebm_steps_sum += steps;
        let c_ebm = cosine_sim(y_ebm, &vals[tgt_slot]);
        ebm_cos_sum += c_ebm;
        if c_ebm > 0.85 {
            ebm_hits += 1;
        }

        rec.reset_hidden();
        let y_rec = rec.forward_tick(q);
        if cosine_sim(y_rec, &vals[tgt_slot]) > 0.85 {
            rec_hits += 1;
        }
    }

    lm_lat_us.sort_by(|a, b| a.total_cmp(b));
    ebm_lat_us.sort_by(|a, b| a.total_cmp(b));
    rec_lat_us.sort_by(|a, b| a.total_cmp(b));

    let lm_med = percentile(&lm_lat_us, 0.50);
    let lm_p95 = percentile(&lm_lat_us, 0.95);
    let lm_mean = lm_lat_us.iter().sum::<f64>() / (lm_lat_us.len() as f64);
    let ebm_med = percentile(&ebm_lat_us, 0.50);
    let ebm_p95 = percentile(&ebm_lat_us, 0.95);
    let ebm_mean = ebm_lat_us.iter().sum::<f64>() / (ebm_lat_us.len() as f64);
    let rec_med = percentile(&rec_lat_us, 0.50);

    // TDP-bracket projections (uJ/tick = Power_W * us_per_tick)
    // Explicitly projected at 2.5W (Pi 4 idle/light), 5.0W (Pi 4 full), 8.0W (Pi 5 full).
    let lm_uj_2p5 = 2.5 * lm_med;
    let lm_uj_5p0 = 5.0 * lm_med;
    let lm_uj_8p0 = 8.0 * lm_med;
    let ebm_uj_5p0 = 5.0 * ebm_med;
    let speedup = ebm_med / lm_med.max(1e-9);
    // Energy-Delay Product ratio at identical constant TDP = (ebm_med^2) / (lm_med^2)
    let edp_ratio = (ebm_uj_5p0 * ebm_med) / (lm_uj_5p0 * lm_med).max(1e-12);

    BenchScaleRow {
        m_total,
        lm_median_us: lm_med,
        lm_p95_us: lm_p95,
        lm_mean_us: lm_mean,
        lm_ticks_per_sec: 1e6 / lm_med.max(1e-9),
        lm_recall_acc: (lm_hits as f64) / (n_queries as f64),
        lm_recall_cos: lm_cos_sum / (n_queries as f64),
        lm_resident_bytes: lm.resident_bytes(),
        ebm_median_us: ebm_med,
        ebm_p95_us: ebm_p95,
        ebm_mean_us: ebm_mean,
        ebm_ticks_per_sec: 1e6 / ebm_med.max(1e-9),
        ebm_recall_acc: (ebm_hits as f64) / (n_queries as f64),
        ebm_recall_cos: ebm_cos_sum / (n_queries as f64),
        ebm_avg_steps: (ebm_steps_sum as f64) / (n_queries as f64),
        ebm_resident_bytes: ebm.resident_bytes(),
        rec_median_us: rec_med,
        rec_ticks_per_sec: 1e6 / rec_med.max(1e-9),
        rec_recall_acc: (rec_hits as f64) / (n_queries as f64),
        rec_resident_bytes: rec.resident_bytes(),
        speedup_vs_ebm: speedup,
        edp_ratio_ebm_over_lm: edp_ratio,
        lm_uj_tick_2p5w: lm_uj_2p5,
        lm_uj_tick_5p0w: lm_uj_5p0,
        lm_uj_tick_8p0w: lm_uj_8p0,
        ebm_uj_tick_5p0w: ebm_uj_5p0,
    }
}

fn format_bench_scale_json(r: &BenchScaleRow) -> String {
    format!(
        "{{\"m_total\":{},\"lm_median_us\":{:.6},\"lm_p95_us\":{:.6},\"lm_mean_us\":{:.6},\"lm_ticks_per_sec\":{:.2},\"lm_recall_acc\":{:.6},\"lm_recall_cos\":{:.6},\"lm_resident_bytes\":{},\"ebm_median_us\":{:.6},\"ebm_p95_us\":{:.6},\"ebm_mean_us\":{:.6},\"ebm_ticks_per_sec\":{:.2},\"ebm_recall_acc\":{:.6},\"ebm_recall_cos\":{:.6},\"ebm_avg_steps\":{:.4},\"ebm_resident_bytes\":{},\"rec_median_us\":{:.6},\"rec_ticks_per_sec\":{:.2},\"rec_recall_acc\":{:.6},\"rec_resident_bytes\":{},\"speedup_vs_ebm\":{:.6},\"edp_ratio_ebm_over_lm\":{:.6},\"tdp_proj_lm_uj_2p5w\":{:.6},\"tdp_proj_lm_uj_5p0w\":{:.6},\"tdp_proj_lm_uj_8p0w\":{:.6},\"tdp_proj_ebm_uj_5p0w\":{:.6}}}",
        r.m_total,
        r.lm_median_us,
        r.lm_p95_us,
        r.lm_mean_us,
        r.lm_ticks_per_sec,
        r.lm_recall_acc,
        r.lm_recall_cos,
        r.lm_resident_bytes,
        r.ebm_median_us,
        r.ebm_p95_us,
        r.ebm_mean_us,
        r.ebm_ticks_per_sec,
        r.ebm_recall_acc,
        r.ebm_recall_cos,
        r.ebm_avg_steps,
        r.ebm_resident_bytes,
        r.rec_median_us,
        r.rec_ticks_per_sec,
        r.rec_recall_acc,
        r.rec_resident_bytes,
        r.speedup_vs_ebm,
        r.edp_ratio_ebm_over_lm,
        r.lm_uj_tick_2p5w,
        r.lm_uj_tick_5p0w,
        r.lm_uj_tick_8p0w,
        r.ebm_uj_tick_5p0w,
    )
}

fn cmd_bench(seeds: &[u64], out_path: &str) {
    let mut rows_json = Vec::with_capacity(seeds.len());
    for &seed in seeds {
        let r64 = bench_one_scale(seed, 64, 256, 12);
        let r192 = bench_one_scale(seed, 192, 256, 8);
        rows_json.push(format!(
            "{{\"seed\":{},\"m64\":{},\"m192\":{}}}",
            seed,
            format_bench_scale_json(&r64),
            format_bench_scale_json(&r192)
        ));
    }
    let rss = host_peak_rss_bytes();
    let doc = format!(
        "{{\"host_peak_rss_bytes\":{},\"tdp_projection_note\":\"uJ/tick values are conservative Raspberry Pi 4/5 TDP-bracket projections (2.5W, 5.0W, 8.0W) derived from host ARM64 latency, NOT physical inline watt-meter measurements.\",\"per_seed\":[{}]}}\n",
        rss,
        rows_json.join(",")
    );
    fs::write(out_path, doc).expect("failed to write bench json");
}

// ============================================================================
// Subcommand 3: `soak` (10,000-Tick 5-Stage Continual-Learning Ear-Body-Mouth Soak)
// ============================================================================
fn run_soak_seed(seed: u64) -> String {
    let dim = 64usize;
    let n_stages = 5usize;
    let ticks_per_stage = 2000usize;
    let total_ticks = n_stages * ticks_per_stage;
    let anchors_per_stage = 3usize; // 5 * 3 = 15 <= M_outer = 16!

    let mut rng = DeterministicRng::from_seed_pair(seed, 6001);
    let cfg = CoreConfig::default();
    let mut core = LivingMindCore::new(cfg.clone(), seed);
    let wire = GaugeWire::new(dim, 16, seed);
    let mut hom = DampedSafeBgHbar::default();
    let mut ep_net = ReciprocalEpNetwork::new(EpConfig::default(), seed);

    let mut rec = MatchedSmallRecurrent::new(dim, 64, seed);
    let mut no_learn = NoLearningBaseline::new(dim, seed);

    // Pre-generate 5 non-stationary stages of distinct unit key-value pairs
    let mut stage_keys: Vec<Vec<Vec<f64>>> = Vec::with_capacity(n_stages);
    let mut stage_vals: Vec<Vec<Vec<f64>>> = Vec::with_capacity(n_stages);
    for _ in 0..n_stages {
        let mut sk = Vec::with_capacity(anchors_per_stage);
        let mut sv = Vec::with_capacity(anchors_per_stage);
        for _ in 0..anchors_per_stage {
            sk.push(rng.unit_vec(dim));
            sv.push(rng.unit_vec(dim));
        }
        stage_keys.push(sk);
        stage_vals.push(sv);
    }

    let resident_start = core.resident_bytes() + wire.resident_bytes() + ep_net.resident_bytes();
    let mut max_outer_filler_drift = 0.0_f64;
    let mut max_osc_amp = 0.0_f64;
    let mut max_gershgorin_l1 = 0.0_f64;
    let mut max_hbar = hom.h_bar;
    let mut nan_inf_count = 0usize;
    let mut vault_roundtrips_ok = 0usize;
    let mut last_vault_sha = String::new();
    let mut ep_steps_executed = 0usize;

    let t0 = Instant::now();
    for stage in 0..n_stages {
        // Stage onset: commit stage's 3 anchors to I_outer commit slots (exact 3*5 = 15 <= 16)
        for a in 0..anchors_per_stage {
            core.step_context_token(
                &stage_keys[stage][a],
                &stage_vals[stage][a],
                1.0,
                &wire,
                a % 4,
                false,
            );
        }
        let outer_keys_snap = core.keys[0..(cfg.m_outer * dim)].to_vec();
        let outer_vals_snap = core.vals[0..(cfg.m_outer * dim)].to_vec();
        let outer_ctx_snap = core.z_ctx[0..cfg.d_outer].to_vec();

        // Stream 2,000 ticks in this stage: mix of task rehearsal events + neutral filler stream
        for tick in 0..ticks_per_stage {
            let is_task_event = (tick % 8) == 0;
            if is_task_event {
                let a = (tick / 8) % anchors_per_stage;
                let q = rng.noisy_unit_query(&stage_keys[stage][a], 0.35);
                // LivingMind recall + C4 DampedSafeBgHbar homeostat update
                let _ = core.recall_tick(&q);
                let in_u: Vec<bool> = core.in_use.iter().map(|&v| v > 0.5).collect();
                let lit: Vec<bool> = core.power_out.iter().map(|&p| p >= cfg.theta_lit).collect();
                let raw_drives: Vec<f64> = core.last_drives().iter().map(|&d| d + core.h_bar).collect();
                let new_hb = hom.update_from_masks(&raw_drives, &in_u, &lit);
                core.h_bar = new_hb;
                if new_hb > max_hbar {
                    max_hbar = new_hb;
                }

                // Periodic C1 centered EP update (every 50 task ticks) with hard-off scheduler + Gershgorin cap
                if (tick % 400) == 0 {
                    let x_ep = &q[0..ep_net.cfg.in_dim];
                    let y_ep = &stage_vals[stage][a][0..ep_net.cfg.out_dim];
                    let grads = ep_net
                        .compute_centered_ep_gradients(x_ep, y_ep, SchedulerFlags::c1_legal(), None, Some(25))
                        .expect("C1 scheduler must pass when C2/C4 are hard-off");
                    let l1 = ep_net
                        .apply_c1_step(&grads, 0.04, 0.005, SchedulerFlags::c1_legal())
                        .expect("C1 step failed");
                    if l1 > max_gershgorin_l1 {
                        max_gershgorin_l1 = l1;
                    }
                    ep_steps_executed += 1;
                }

                // Fair comparator: MatchedSmallRecurrent trains ONLY on clean task events (zero filler corruption!)
                rec.reset_hidden();
                rec.train_step(&q, &stage_vals[stage][a]);
            } else {
                // Neutral/filler streaming token (commit_broadcast == 0.0): writes fast slots & rotates Q_in
                let fk = rng.unit_vec(dim);
                let fv = rng.unit_vec(dim);
                let write_fast = (tick % 5) == 0;
                core.step_context_token(&fk, &fv, 0.0, &wire, tick % 4, write_fast);
            }

            if !core.is_finite_and_bounded(10.0) {
                nan_inf_count += 1;
            }
            for &p in &core.power_out {
                let amp = p.sqrt();
                if amp > max_osc_amp {
                    max_osc_amp = amp;
                }
            }
        }

        // Verify exact 0.0 I_outer drift across all ~1,750 filler ticks in this stage!
        for j in 0..cfg.d_outer {
            let d = (core.z_ctx[j] - outer_ctx_snap[j]).abs();
            if d > max_outer_filler_drift {
                max_outer_filler_drift = d;
            }
        }
        for j in 0..(cfg.m_outer * dim) {
            let dk = (core.keys[j] - outer_keys_snap[j]).abs();
            let dv = (core.vals[j] - outer_vals_snap[j]).abs();
            if dk > max_outer_filler_drift {
                max_outer_filler_drift = dk;
            }
            if dv > max_outer_filler_drift {
                max_outer_filler_drift = dv;
            }
        }

        // Periodic C3 R3 PayloadFiber Vault checkpoint & SHA-256-verified reload at stage boundary
        let mut vault = PayloadFiberVault::new(dim as u32);
        let n_committed = ((stage + 1) * anchors_per_stage).min(cfg.m_outer);
        let ids: Vec<u64> = (0..n_committed).map(|k| 1000 + (k as u64)).collect();
        vault.add_page(VaultPage {
            page_id: stage as u32,
            n_rows: n_committed as u32,
            fiber_tag: 0x50A4_0000 + (stage as u64),
            invariant_fiber: ids.clone(),
            keys_geom: core.keys[0..(n_committed * dim)].to_vec(),
            vals_geom: core.vals[0..(n_committed * dim)].to_vec(),
        });
        let raw_r3 = vault.to_r3_bytes().expect("soak R3 export failed");
        last_vault_sha = sha256_hex(&raw_r3);
        let reloaded = PayloadFiberVault::from_r3_bytes(&raw_r3).expect("soak R3 reload failed");
        if reloaded.pages[0].invariant_fiber == ids
            && reloaded.pages[0].keys_geom == core.keys[0..(n_committed * dim)]
        {
            vault_roundtrips_ok += 1;
            // Restore committed outer slots directly from reloaded vault
            core.keys[0..(n_committed * dim)].copy_from_slice(&reloaded.pages[0].keys_geom);
            core.vals[0..(n_committed * dim)].copy_from_slice(&reloaded.pages[0].vals_geom);
        }
    }
    let soak_elapsed_s = t0.elapsed().as_secs_f64();
    let resident_end = core.resident_bytes() + wire.resident_bytes() + ep_net.resident_bytes();

    // Final held-out continual evaluation across ALL 5 stages (20 noisy queries per anchor = 60/stage)
    let mut lm_stage_accs = Vec::with_capacity(n_stages);
    let mut rec_stage_accs = Vec::with_capacity(n_stages);
    let mut nl_stage_accs = Vec::with_capacity(n_stages);
    let eval_per_anchor = 20usize;

    for stage in 0..n_stages {
        let mut lm_ok = 0usize;
        let mut rec_ok = 0usize;
        let mut nl_ok = 0usize;
        let tot = anchors_per_stage * eval_per_anchor;
        for a in 0..anchors_per_stage {
            for _ in 0..eval_per_anchor {
                let q = rng.noisy_unit_query(&stage_keys[stage][a], 0.45);
                let y_lm = core.recall_tick(&q);
                if cosine_sim(y_lm, &stage_vals[stage][a]) > 0.80 {
                    lm_ok += 1;
                }
                rec.reset_hidden();
                let y_rec = rec.forward_tick(&q);
                if cosine_sim(y_rec, &stage_vals[stage][a]) > 0.80 {
                    rec_ok += 1;
                }
                let y_nl = no_learn.forward_tick(&q);
                if cosine_sim(y_nl, &stage_vals[stage][a]) > 0.80 {
                    nl_ok += 1;
                }
            }
        }
        lm_stage_accs.push((lm_ok as f64) / (tot as f64));
        rec_stage_accs.push((rec_ok as f64) / (tot as f64));
        nl_stage_accs.push((nl_ok as f64) / (tot as f64));
    }

    let mean_of = |xs: &[f64]| xs.iter().sum::<f64>() / (xs.len() as f64);
    let hmean_of = |xs: &[f64]| -> f64 {
        if xs.iter().any(|&v| v <= 1e-12) {
            0.0
        } else {
            (xs.len() as f64) / xs.iter().map(|&v| 1.0 / v).sum::<f64>()
        }
    };

    let lm_mean = mean_of(&lm_stage_accs);
    let rec_mean = mean_of(&rec_stage_accs);
    let nl_mean = mean_of(&nl_stage_accs);
    let lm_hmean = hmean_of(&lm_stage_accs);
    let rec_hmean = hmean_of(&rec_stage_accs);
    let nl_hmean = hmean_of(&nl_stage_accs);

    let fmt_vec = |xs: &[f64]| -> String {
        let parts: Vec<String> = xs.iter().map(|v| format!("{v:.6}")).collect();
        format!("[{}]", parts.join(","))
    };

    format!(
        "{{\"seed\":{},\"total_ticks\":{},\"soak_elapsed_s\":{:.6},\"soak_ticks_per_sec\":{:.2},\"lm_stage_accs\":{},\"rec_stage_accs\":{},\"nolearn_stage_accs\":{},\"lm_mean_acc\":{:.6},\"rec_mean_acc\":{:.6},\"nolearn_mean_acc\":{:.6},\"lm_hmean_acc\":{:.6},\"rec_hmean_acc\":{:.6},\"nolearn_hmean_acc\":{:.6},\"max_outer_filler_drift\":{:.15},\"max_osc_amp\":{:.6},\"max_gershgorin_l1\":{:.6},\"max_hbar\":{:.6},\"nan_inf_count\":{},\"vault_roundtrips_ok\":{},\"ep_steps_executed\":{},\"last_vault_sha256\":\"{}\",\"resident_bytes_start\":{},\"resident_bytes_end\":{},\"memory_leak_bytes\":{}}}",
        seed,
        total_ticks,
        soak_elapsed_s,
        (total_ticks as f64) / soak_elapsed_s.max(1e-9),
        fmt_vec(&lm_stage_accs),
        fmt_vec(&rec_stage_accs),
        fmt_vec(&nl_stage_accs),
        lm_mean,
        rec_mean,
        nl_mean,
        lm_hmean,
        rec_hmean,
        nl_hmean,
        max_outer_filler_drift,
        max_osc_amp,
        max_gershgorin_l1,
        max_hbar,
        nan_inf_count,
        vault_roundtrips_ok,
        ep_steps_executed,
        last_vault_sha,
        resident_start,
        resident_end,
        resident_end.saturating_sub(resident_start),
    )
}

fn cmd_soak(seeds: &[u64], out_path: &str) {
    let rows: Vec<String> = seeds.iter().map(|&s| run_soak_seed(s)).collect();
    let rss = host_peak_rss_bytes();
    let doc = format!(
        "{{\"host_peak_rss_bytes\":{},\"per_seed\":[{}]}}\n",
        rss,
        rows.join(",")
    );
    fs::write(out_path, doc).expect("failed to write soak json");
}

// ============================================================================
// Subcommand 4: `analog` (Full Mixed-Signal Sweep + Confirmatory Seeds)
// ============================================================================
fn cmd_analog(seeds: &[u64], sweep_path: &str, conf_path: &str) {
    // 1. Full 1D & joint hardware sweep for N in {16, 32, 100}
    let sweep_seed = seeds[0];
    let mut sweep_rows = Vec::new();
    let ns = [16usize, 32, 100];
    let dac_bits = [4u32, 6, 8, 10, 12, 16];
    let adc_bits = [4u32, 6, 8, 10, 12, 16];
    let sigmas = [0.0, 1e-3, 5e-3, 1e-2, 3e-2, 1e-1];
    let mismatches = [0.0, 0.01, 0.03, 0.05, 0.10];

    let fmt_row = |axis: &str, res: &living_mind_pi_rs::analog_emu::AnalogEvalResult| -> String {
        format!(
            "{{\"axis\":\"{}\",\"n_osc\":{},\"b_dac\":{},\"b_adc\":{},\"sigma_th\":{:.6},\"mismatch\":{:.4},\"contrast_cosine\":{:.6},\"contrast_rel_err\":{:.6},\"root_identity_agreement\":{:.6},\"drift_only_cosine\":{:.6},\"k_lean_factor2_max_err\":{:.3e}}}",
            axis,
            res.point.n_osc,
            res.point.b_dac,
            res.point.b_adc,
            res.point.sigma_th,
            res.point.mismatch,
            res.contrast_cosine,
            res.contrast_rel_err,
            res.root_identity_agreement,
            res.drift_only_cosine,
            res.k_lean_factor2_max_err,
        )
    };

    for &n in &ns {
        let n_trials = if n == 100 { 4 } else { 8 };
        // DAC bit-depth slice (clean ADC=16, sigma=0, mismatch=0)
        for &b in &dac_bits {
            let r = evaluate_hardware_point(
                HardwarePoint { n_osc: n, b_dac: b, b_adc: 16, sigma_th: 0.0, mismatch: 0.0 },
                sweep_seed,
                n_trials,
            );
            sweep_rows.push(fmt_row("dac_bits", &r));
        }
        // ADC bit-depth slice (clean DAC=16, sigma=0, mismatch=0)
        for &b in &adc_bits {
            let r = evaluate_hardware_point(
                HardwarePoint { n_osc: n, b_dac: 16, b_adc: b, sigma_th: 0.0, mismatch: 0.0 },
                sweep_seed,
                n_trials,
            );
            sweep_rows.push(fmt_row("adc_bits", &r));
        }
        // Thermal noise slice (DAC=12, ADC=12, mismatch=0)
        for &sig in &sigmas {
            let r = evaluate_hardware_point(
                HardwarePoint { n_osc: n, b_dac: 12, b_adc: 12, sigma_th: sig, mismatch: 0.0 },
                sweep_seed,
                n_trials,
            );
            sweep_rows.push(fmt_row("thermal_sigma", &r));
        }
        // Static mismatch slice (DAC=12, ADC=12, sigma=0)
        for &mis in &mismatches {
            let r = evaluate_hardware_point(
                HardwarePoint { n_osc: n, b_dac: 12, b_adc: 12, sigma_th: 0.0, mismatch: mis },
                sweep_seed,
                n_trials,
            );
            sweep_rows.push(fmt_row("static_mismatch", &r));
        }
        // Joint Operating Envelope vs Joint Honest Cliff
        let r_env = evaluate_hardware_point(
            HardwarePoint { n_osc: n, b_dac: 10, b_adc: 10, sigma_th: 0.005, mismatch: 0.02 },
            sweep_seed,
            n_trials,
        );
        sweep_rows.push(fmt_row("joint_envelope_10bit", &r_env));

        let r_cliff = evaluate_hardware_point(
            HardwarePoint { n_osc: n, b_dac: 4, b_adc: 4, sigma_th: 0.10, mismatch: 0.10 },
            sweep_seed,
            n_trials,
        );
        sweep_rows.push(fmt_row("joint_cliff_4bit_noisy", &r_cliff));
    }

    let sweep_doc = format!(
        "{{\"sweep_seed\":{},\"grid\":[{}]}}\n",
        sweep_seed,
        sweep_rows.join(",")
    );
    fs::write(sweep_path, sweep_doc).expect("failed to write analog sweep json");

    // 2. Multi-seed confirmatory ANALOG-A evaluation (N = 32 & N = 100 + N = 100 on-device learning)
    let mut conf_rows = Vec::with_capacity(seeds.len());
    for &seed in seeds {
        let env32 = evaluate_hardware_point(
            HardwarePoint { n_osc: 32, b_dac: 10, b_adc: 10, sigma_th: 0.005, mismatch: 0.02 },
            seed,
            6,
        );
        let cliff32 = evaluate_hardware_point(
            HardwarePoint { n_osc: 32, b_dac: 4, b_adc: 4, sigma_th: 0.10, mismatch: 0.10 },
            seed,
            6,
        );
        let env100 = evaluate_hardware_point(
            HardwarePoint { n_osc: 100, b_dac: 10, b_adc: 10, sigma_th: 0.005, mismatch: 0.02 },
            seed,
            4,
        );
        let cliff100 = evaluate_hardware_point(
            HardwarePoint { n_osc: 100, b_dac: 4, b_adc: 4, sigma_th: 0.10, mismatch: 0.10 },
            seed,
            4,
        );
        let learn100 = run_analog_on_device_learning(seed);

        let env_mean_cos = 0.5 * (env32.contrast_cosine + env100.contrast_cosine);
        let drift_mean_cos = 0.5 * (env32.drift_only_cosine + env100.drift_only_cosine);
        let cliff_mean_cos = 0.5 * (cliff32.contrast_cosine + cliff100.contrast_cosine);

        conf_rows.push(format!(
            "{{\"seed\":{},\"n32_env_cos\":{:.6},\"n32_env_rel_err\":{:.6},\"n32_env_root_id\":{:.6},\"n32_drift_cos\":{:.6},\"n32_cliff_cos\":{:.6},\"n100_env_cos\":{:.6},\"n100_env_rel_err\":{:.6},\"n100_env_root_id\":{:.6},\"n100_drift_cos\":{:.6},\"n100_cliff_cos\":{:.6},\"env_mean_cos\":{:.6},\"drift_mean_cos\":{:.6},\"cliff_mean_cos\":{:.6},\"k_lean_max_err\":{:.3e},\"learn100_init_loss\":{:.6},\"learn100_ep_loss\":{:.6},\"learn100_fixed_loss\":{:.6},\"learn100_beats_fixed\":{}}}",
            seed,
            env32.contrast_cosine,
            env32.contrast_rel_err,
            env32.root_identity_agreement,
            env32.drift_only_cosine,
            cliff32.contrast_cosine,
            env100.contrast_cosine,
            env100.contrast_rel_err,
            env100.root_identity_agreement,
            env100.drift_only_cosine,
            cliff100.contrast_cosine,
            env_mean_cos,
            drift_mean_cos,
            cliff_mean_cos,
            env32.k_lean_factor2_max_err.max(env100.k_lean_factor2_max_err),
            learn100.init_loss,
            learn100.analog_ep_final_loss,
            learn100.fixed_coupling_final_loss,
            learn100.beats_fixed_null,
        ));
    }
    let conf_doc = format!("{{\"per_seed\":[{}]}}\n", conf_rows.join(","));
    fs::write(conf_path, conf_doc).expect("failed to write analog confirmatory json");
}

fn parse_seeds(csv: &str) -> Vec<u64> {
    csv.split(',')
        .filter(|s| !s.trim().is_empty())
        .map(|s| s.trim().parse::<u64>().expect("invalid seed integer"))
        .collect()
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 2 {
        eprintln!("Usage: living_mind_pi_rs <parity|bench|soak|analog> ...");
        std::process::exit(2);
    }
    match args[1].as_str() {
        "parity" => {
            if args.len() != 5 {
                eprintln!("Usage: living_mind_pi_rs parity <in.bin> <out.bin> <vault_out.r3>");
                std::process::exit(2);
            }
            cmd_parity(&args[2], &args[3], &args[4]);
        }
        "bench" => {
            let mut seeds_csv = String::new();
            let mut out_path = String::new();
            let mut i = 2;
            while i < args.len() {
                match args[i].as_str() {
                    "--seeds" => {
                        seeds_csv = args[i + 1].clone();
                        i += 2;
                    }
                    "--out" => {
                        out_path = args[i + 1].clone();
                        i += 2;
                    }
                    other => panic!("Unknown bench arg: {other}"),
                }
            }
            let seeds = parse_seeds(&seeds_csv);
            cmd_bench(&seeds, &out_path);
        }
        "soak" => {
            let mut seeds_csv = String::new();
            let mut out_path = String::new();
            let mut i = 2;
            while i < args.len() {
                match args[i].as_str() {
                    "--seeds" => {
                        seeds_csv = args[i + 1].clone();
                        i += 2;
                    }
                    "--out" => {
                        out_path = args[i + 1].clone();
                        i += 2;
                    }
                    other => panic!("Unknown soak arg: {other}"),
                }
            }
            let seeds = parse_seeds(&seeds_csv);
            cmd_soak(&seeds, &out_path);
        }
        "analog" => {
            let mut seeds_csv = String::new();
            let mut sweep_path = String::new();
            let mut conf_path = String::new();
            let mut i = 2;
            while i < args.len() {
                match args[i].as_str() {
                    "--seeds" => {
                        seeds_csv = args[i + 1].clone();
                        i += 2;
                    }
                    "--sweep-out" => {
                        sweep_path = args[i + 1].clone();
                        i += 2;
                    }
                    "--conf-out" => {
                        conf_path = args[i + 1].clone();
                        i += 2;
                    }
                    other => panic!("Unknown analog arg: {other}"),
                }
            }
            let seeds = parse_seeds(&seeds_csv);
            cmd_analog(&seeds, &sweep_path, &conf_path);
        }
        other => {
            eprintln!("Unknown subcommand: {other}");
            std::process::exit(2);
        }
    }
}
