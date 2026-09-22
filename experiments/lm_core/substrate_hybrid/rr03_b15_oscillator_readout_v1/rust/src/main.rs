#![allow(dead_code)]
mod fields;
mod graph;
mod kuramoto;

use rand::{rngs::StdRng, RngCore, SeedableRng};
use serde::Deserialize;
use serde_json::{json, Value};
use std::io::{self, BufRead, Write};

const S: i64 = 1 << 24;
const CAP: usize = 16384;

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Request {
    weights: Vec<Vec<i64>>,
    signs: Vec<i64>,
    mode: String,
    steps: usize,
}

struct CountRng { inner: StdRng, u32s: u64, u64s: u64, fill_bytes: u64 }
impl RngCore for CountRng {
    fn next_u32(&mut self) -> u32 { self.u32s += 1; self.inner.next_u32() }
    fn next_u64(&mut self) -> u64 { self.u64s += 1; self.inner.next_u64() }
    fn fill_bytes(&mut self, dest: &mut [u8]) {
        self.fill_bytes += dest.len() as u64; self.inner.fill_bytes(dest)
    }
    fn try_fill_bytes(&mut self, dest: &mut [u8]) -> Result<(), rand::Error> {
        self.fill_bytes += dest.len() as u64; self.inner.try_fill_bytes(dest)
    }
}

fn run(q: Request, input_bytes: usize) -> Result<Value, String> {
    if q.weights.len()!=3 || q.weights.iter().any(|r| r.len()!=16 || r.iter().any(|x| *x < -32*S || *x > 32*S)) {
        return Err("weight_shape_or_bound".into());
    }
    if q.signs.len()!=16 || q.signs.iter().any(|x| *x!=1 && *x != -1) {return Err("signs".into());}
    if q.steps!=1 && q.steps!=512 {return Err("steps".into());}
    if !["evolved", "frozen", "severed"].contains(&q.mode.as_str()) {return Err("mode".into());}
    let mut edges=Vec::new();
    for o in 33..36 { for i in 0..33 { edges.push((o,i)); } }
    let g=graph::SparseGraph::from_edges(36,&edges);
    if g.n_edges!=198 {return Err("graph_census".into());}
    let mut k=fields::CouplingField::uniform(198,0.0);
    for e in 0..198 {
        let (a,b)=(g.src[e] as usize,g.dst[e] as usize);
        let (o,i)=if a>=33 {(a,b)} else {(b,a)};
        let value=if i==32 {1.0} else if q.mode=="severed" {0.0} else {
            let w=q.weights[o-33][i%16];
            let magnitude=if i<16 {w.max(0)} else {(-w).max(0)};
            (magnitude as f32)/8589934592.0_f32
        };
        k.k_fast[e]=value;
        if !value.is_finite() || k.k_total(e)!=value {return Err("coupling_encoding".into());}
    }
    let rev=g.build_reverse_edge_map();
    for e in 0..198 { if rev[e]==u32::MAX || k.k_fast[e].to_bits()!=k.k_fast[rev[e] as usize].to_bits() {return Err("reciprocity".into());} }
    let mut p=fields::PhaseField::zeros(36);
    let mut clamps=[0.0_f32;33];
    let pos=std::f32::consts::FRAC_PI_2;
    let neg=3.0_f32*pos;
    for i in 0..16 {
        clamps[i]=if q.signs[i]==1 {pos} else {neg};
        clamps[16+i]=if q.signs[i]==1 {neg} else {pos};
    }
    p.theta[..33].copy_from_slice(&clamps);
    let cfg=kuramoto::KuramotoConfig {dt:0.0625,substeps:1,noise_d:0.0,per_node_noise:None,drive_scale:0.0};
    let mut solver=kuramoto::KuramotoSolver::new(36);
    let mut rng=CountRng {inner:StdRng::seed_from_u64(0),u32s:0,u64s:0,fill_bytes:0};
    let calls=if q.mode=="frozen" {0} else {q.steps};
    let mut executed=0;
    let mut failure:Option<&str>=None;
    let mut trace=vec![json!({"step":0,"bits":[0,0,0]})];
    for step in 1..=calls {
        p.theta[..33].copy_from_slice(&clamps);
        solver.step(&mut p,&k,&g,&cfg,None,&mut rng);
        executed+=1;
        p.theta[..33].copy_from_slice(&clamps);
        if step.is_power_of_two() {trace.push(json!({"step":step,"bits":p.theta[33..].iter().map(|x|x.to_bits()).collect::<Vec<_>>() }));}
        if p.theta.iter().any(|x| !x.is_finite()) {failure=Some("nonfinite_phase");break;}
    }
    let mut scores=Vec::new();
    let mut signed=Vec::new();
    let mut decoded=Some(0_u8);
    for (bit,t) in p.theta[33..].iter().enumerate() {
        if failure.is_some() {break;}
        let mut a=*t as f64;
        if a>std::f32::consts::PI as f64 {a-=std::f32::consts::TAU as f64;}
        if !a.is_finite() || !(-1.0..=1.0).contains(&a) {failure=Some("output_branch");break;}
        let z=128.0*a.tan();
        if !z.is_finite() {failure=Some("nonfinite_score");break;}
        signed.push(a); scores.push(z);
        if z>0.5 {decoded=decoded.map(|x|x|(1<<bit));}
        else if z>=-0.5 {decoded=None;}
    }
    if failure.is_some() {decoded=None;}
    let phase_bits=p.theta.iter().map(|x|x.to_bits()).collect::<Vec<_>>();
    let trace_bytes=serde_json::to_vec(&trace).map_err(|e|e.to_string())?.len();
    // Serialized state bytes are NOT resident memory or the scratch inventory.
    let state=json!({"weights":q.weights,"signs":q.signs,"graph":g,"coupling":k,
        "phase":p,"config":cfg,"rng_policy":"StdRng_seed0_per_request","mode":q.mode});
    let state_bytes=serde_json::to_vec(&state).map_err(|e|e.to_string())?.len();
    Ok(json!({"status":if failure.is_some() {"execution_failed"} else {"ok"},"reason":failure,
        "scores":scores,"signed_angles":signed,"answer":decoded,
        "trace":trace,"trace_bytes":trace_bytes,"phase_bits":phase_bits,"state":state,"state_bytes":state_bytes,
        "scratch":{"solver_drift_f32":36,"clamps_f32":33,"input_edge_pairs_u32":99,
            "reverse_map_u32":198,"graph_construction_degree_u32":36,"graph_construction_offset_u32":36,
            "rng_std_bytes":std::mem::size_of::<StdRng>(),"normal_distribution_bytes":std::mem::size_of::<rand_distr::Normal<f32>>(),
            "input_buffer_limit_bytes":CAP,"scope":"logical arrays; excludes allocator overhead and JSON objects, covered only by observed RSS"},
        "cost":{"signed_coordinates":48,"rail_coefficients":96,"anchors":3,"directed_edges":198,
            "solver_calls":executed,"node_updates":36*executed,"edge_sines":198*executed,
            "normal_samples":36*executed,"phase_remainders":72*executed,
            "clamp_assignments":33+66*executed,"weight_conversions":if q.mode=="severed" {0} else {192},
            "decoder_tans":scores.len(),"rng_u32":rng.u32s,"rng_u64":rng.u64s,"rng_fill_bytes":rng.fill_bytes,
            "input_bytes":input_bytes}}))
}

fn main() -> io::Result<()> {
    let stdin=io::stdin(); let mut input=stdin.lock(); let stdout=io::stdout(); let mut output=stdout.lock();
    loop {
        let mut line=Vec::with_capacity(CAP); let mut oversized=false; let mut seen=false;
        loop {
            let available=input.fill_buf()?;
            if available.is_empty() {break;}
            seen=true;
            let end=available.iter().position(|x|*x==b'\n');
            let count=end.unwrap_or(available.len());
            if line.len()+count>CAP {oversized=true;} else if !oversized {line.extend_from_slice(&available[..count]);}
            input.consume(count+usize::from(end.is_some()));
            if end.is_some() {break;}
        }
        if !seen {break;}
        let result=if oversized {Err("line_limit".into())} else {
            serde_json::from_slice::<Request>(&line).map_err(|e|format!("request:{e}")).and_then(|q|run(q,line.len()))
        };
        let value=match result {Ok(v)=>v,Err(e)=>json!({"status":"rejected","reason":e})};
        serde_json::to_writer(&mut output,&value)?; output.write_all(b"\n")?;output.flush()?;
    }
    Ok(())
}
