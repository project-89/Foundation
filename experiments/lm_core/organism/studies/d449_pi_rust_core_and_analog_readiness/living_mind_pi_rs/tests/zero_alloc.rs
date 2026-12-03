//! Hardware-level zero-allocation hot-loop verification via counting `GlobalAlloc`.
//!
//! Proves that `LivingMindCore::recall_tick`, `integrate_c0_ode`, `resting_gap_ode`,
//! `step_context_token`, `GaugeWire::apply_op`, `OptimizedCpuEbm::recall_tick`, and
//! `MatchedSmallRecurrent::forward_tick` execute with literally ZERO heap allocations!

use living_mind_pi_rs::baselines::{MatchedSmallRecurrent, OptimizedCpuEbm};
use living_mind_pi_rs::core::{CoreConfig, LivingMindCore};
use living_mind_pi_rs::wire::GaugeWire;
use living_mind_pi_rs::DeterministicRng;
use std::alloc::{GlobalAlloc, Layout, System};
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};

struct CountingAlloc;

static TRACKING: AtomicBool = AtomicBool::new(false);
static ALLOC_COUNT: AtomicUsize = AtomicUsize::new(0);

unsafe impl GlobalAlloc for CountingAlloc {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        if TRACKING.load(Ordering::Relaxed) {
            ALLOC_COUNT.fetch_add(1, Ordering::Relaxed);
        }
        System.alloc(layout)
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        System.dealloc(ptr, layout)
    }
}

#[global_allocator]
static GLOBAL: CountingAlloc = CountingAlloc;

#[test]
fn test_zero_heap_allocations_in_all_hot_loops() {
    let mut rng = DeterministicRng::from_seed(44901);
    let cfg = CoreConfig::default();
    let mut core = LivingMindCore::new(cfg.clone(), 44901);
    let wire = GaugeWire::new(64, 16, 44901);
    let mut ebm = OptimizedCpuEbm::new(64, 64);
    let mut rec = MatchedSmallRecurrent::new(64, 64, 44901);

    for i in 0..64 {
        let k = rng.unit_vec(64);
        let v = rng.unit_vec(64);
        core.write_slot(i, &k, &v);
        ebm.write_prototype(i, &k, &v);
    }
    ebm.rebuild_symmetric_coupling();

    let query = rng.unit_vec(64);
    let filler_k = rng.unit_vec(64);
    let filler_v = rng.unit_vec(64);
    let mut wire_out = vec![0.0; 64];

    // Activate strict allocation counter for the hot loops
    ALLOC_COUNT.store(0, Ordering::SeqCst);
    TRACKING.store(true, Ordering::SeqCst);

    for step in 0..50 {
        std::hint::black_box(core.recall_tick(&query));
        core.step_context_token(&filler_k, &filler_v, 0.0, &wire, step % 4, true);
        wire.apply_op(step % 4, &query, &mut wire_out);
        std::hint::black_box(&wire_out);
        std::hint::black_box(ebm.recall_tick(&query));
        rec.reset_hidden();
        std::hint::black_box(rec.forward_tick(&query));
    }

    TRACKING.store(false, Ordering::SeqCst);
    let allocs = ALLOC_COUNT.load(Ordering::SeqCst);
    assert_eq!(
        allocs, 0,
        "Hot loop performed {allocs} heap allocations (expected exact 0!)"
    );

    // Also verify resident memory footprint stays strictly < 600 KB even at M = 192, D = 64!
    let mut cfg192 = CoreConfig::default();
    cfg192.m_fast = 176; // m_total = 192
    let core192 = LivingMindCore::new(cfg192, 44901);
    let res192 = core192.resident_bytes();
    assert!(
        res192 < 600_000,
        "M=192 resident state exceeded 600 KB budget: {res192} bytes"
    );
}
