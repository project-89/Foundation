//! Foundation-owned standalone reference for one projected reciprocal f32 transaction.
//!
//! This is deliberately not linked to `lattice_engine`. It gives the adjacent Python
//! certificate a small, immutable translation target with an explicit protocol,
//! complete preflight, pair-once planning, atomic output, and a narrow write carrier.
//! Successful output can change only the committed `K_fast` words and disposition
//! telemetry; topology, measurements, `K_slow`, and five opaque frozen-block hashes are
//! echoed for independent checking.

use std::collections::HashSet;
use std::env;
use std::fs;
use std::process;

const INPUT_SCHEMA: &str = "FOUNDATION-PRU-F32-V1";
const OUTPUT_SCHEMA: &str = "FOUNDATION-PRU-F32-RECEIPT-V1";
const FROZEN_BLOCK_COUNT: usize = 5;

// Exact single-line mutation sentinels used by the independent certificate.
const GRADIENT_SIGN: f32 = 1.0;
const DENOMINATOR_FACTOR: f32 = 2.0;
const ENABLE_TOTAL_CLAMP: bool = true;
const STORE_FAST_RESIDUAL: bool = true;
const WRITE_REVERSE_HALF: bool = true;
const UPDATE_INACTIVE: bool = false;
const MUTATE_FROZEN_RECEIPT: bool = false;

#[derive(Clone)]
struct Config {
    beta: f32,
    eta: f32,
    lower: f32,
    upper: f32,
}

#[derive(Clone)]
struct EdgeInput {
    src: usize,
    dst: usize,
    reverse: usize,
    active: bool,
    slow_bits: u32,
    fast_bits: u32,
    minus_bits: u32,
    plus_bits: u32,
}

#[derive(Clone)]
struct EdgeReceipt {
    gradient: u32,
    delta: u32,
    raw_fast: u32,
    raw_total: u32,
    projected_total: u32,
    planned_fast: u32,
    committed_fast: u32,
    visible_post_total: u32,
    applied: bool,
    changed: bool,
}

struct Input {
    node_count: usize,
    config: Config,
    frozen: Vec<String>,
    edges: Vec<EdgeInput>,
}

struct Tokens {
    values: Vec<String>,
    position: usize,
}

impl Tokens {
    fn new(text: &str) -> Self {
        Self {
            values: text.split_whitespace().map(str::to_owned).collect(),
            position: 0,
        }
    }

    fn take(&mut self, code: &str) -> Result<String, String> {
        let value = self
            .values
            .get(self.position)
            .cloned()
            .ok_or_else(|| format!("{code}:unexpected-end"))?;
        self.position += 1;
        Ok(value)
    }

    fn finish(&self) -> Result<(), String> {
        if self.position == self.values.len() {
            Ok(())
        } else {
            Err("E_EXTRA_TOKEN".to_owned())
        }
    }
}

fn parse_usize(tokens: &mut Tokens, code: &str) -> Result<usize, String> {
    tokens
        .take(code)?
        .parse::<usize>()
        .map_err(|_| code.to_owned())
}

fn parse_bit(tokens: &mut Tokens, code: &str) -> Result<bool, String> {
    match tokens.take(code)?.as_str() {
        "0" => Ok(false),
        "1" => Ok(true),
        _ => Err(code.to_owned()),
    }
}

fn is_lower_hex(value: &str) -> bool {
    value
        .as_bytes()
        .iter()
        .all(|byte| byte.is_ascii_digit() || (b'a'..=b'f').contains(byte))
}

fn parse_hex32(tokens: &mut Tokens, code: &str) -> Result<u32, String> {
    let token = tokens.take(code)?;
    if token.len() != 8 || !is_lower_hex(&token) {
        return Err(code.to_owned());
    }
    u32::from_str_radix(&token, 16).map_err(|_| code.to_owned())
}

fn parse_hash(tokens: &mut Tokens) -> Result<String, String> {
    let token = tokens.take("E_FROZEN_HASH")?;
    if token.len() != 64 || !is_lower_hex(&token) {
        return Err("E_FROZEN_HASH".to_owned());
    }
    Ok(token)
}

fn parse_input(text: &str) -> Result<Input, String> {
    let mut tokens = Tokens::new(text);
    if tokens.take("E_SCHEMA")? != INPUT_SCHEMA {
        return Err("E_SCHEMA".to_owned());
    }
    let edge_count = parse_usize(&mut tokens, "E_EDGE_COUNT")?;
    let node_count = parse_usize(&mut tokens, "E_NODE_COUNT")?;
    if edge_count < 2 || edge_count > 1_000_000 {
        return Err("E_EDGE_COUNT".to_owned());
    }
    if node_count < 2 || node_count > 1_000_000 {
        return Err("E_NODE_COUNT".to_owned());
    }

    let beta = f32::from_bits(parse_hex32(&mut tokens, "E_BETA_BITS")?);
    let eta = f32::from_bits(parse_hex32(&mut tokens, "E_ETA_BITS")?);
    let lower = f32::from_bits(parse_hex32(&mut tokens, "E_LOWER_BITS")?);
    let upper = f32::from_bits(parse_hex32(&mut tokens, "E_UPPER_BITS")?);

    let mut frozen = Vec::with_capacity(FROZEN_BLOCK_COUNT);
    for _ in 0..FROZEN_BLOCK_COUNT {
        frozen.push(parse_hash(&mut tokens)?);
    }

    let mut edges = Vec::with_capacity(edge_count);
    for _ in 0..edge_count {
        edges.push(EdgeInput {
            src: parse_usize(&mut tokens, "E_SRC")?,
            dst: parse_usize(&mut tokens, "E_DST")?,
            reverse: parse_usize(&mut tokens, "E_REVERSE")?,
            active: parse_bit(&mut tokens, "E_ACTIVE")?,
            slow_bits: parse_hex32(&mut tokens, "E_SLOW_BITS")?,
            fast_bits: parse_hex32(&mut tokens, "E_FAST_BITS")?,
            minus_bits: parse_hex32(&mut tokens, "E_MINUS_BITS")?,
            plus_bits: parse_hex32(&mut tokens, "E_PLUS_BITS")?,
        });
    }
    tokens.finish()?;

    Ok(Input {
        node_count,
        config: Config {
            beta,
            eta,
            lower,
            upper,
        },
        frozen,
        edges,
    })
}

fn require_finite(value: f32, code: &str) -> Result<(), String> {
    if value.is_finite() {
        Ok(())
    } else {
        Err(code.to_owned())
    }
}

fn validate(input: &Input) -> Result<f32, String> {
    let cfg = &input.config;
    require_finite(cfg.beta, "E_BETA_NONFINITE")?;
    if cfg.beta <= 0.0 {
        return Err("E_BETA_NONPOSITIVE".to_owned());
    }
    require_finite(cfg.eta, "E_ETA_NONFINITE")?;
    if cfg.eta <= 0.0 {
        return Err("E_ETA_NONPOSITIVE".to_owned());
    }
    require_finite(cfg.lower, "E_LOWER_NONFINITE")?;
    require_finite(cfg.upper, "E_UPPER_NONFINITE")?;
    if cfg.lower >= cfg.upper {
        return Err("E_BOUNDS_ORDER".to_owned());
    }

    let denominator = DENOMINATOR_FACTOR * cfg.beta;
    require_finite(denominator, "E_DENOMINATOR_NONFINITE")?;
    if denominator <= 0.0 {
        return Err("E_DENOMINATOR_NONPOSITIVE".to_owned());
    }

    let mut ordered_edges = HashSet::with_capacity(input.edges.len());
    for (index, edge) in input.edges.iter().enumerate() {
        if edge.src >= input.node_count || edge.dst >= input.node_count {
            return Err(format!("E_ENDPOINT_RANGE:{index}"));
        }
        if edge.src == edge.dst {
            return Err(format!("E_SELF_EDGE:{index}"));
        }
        if !ordered_edges.insert((edge.src, edge.dst)) {
            return Err(format!("E_DUPLICATE_ORDERED_EDGE:{index}"));
        }
        if edge.reverse >= input.edges.len() {
            return Err(format!("E_REVERSE_RANGE:{index}"));
        }
        if edge.reverse == index {
            return Err(format!("E_REVERSE_FIXED_POINT:{index}"));
        }

        let slow = f32::from_bits(edge.slow_bits);
        let fast = f32::from_bits(edge.fast_bits);
        let minus = f32::from_bits(edge.minus_bits);
        let plus = f32::from_bits(edge.plus_bits);
        require_finite(slow, &format!("E_SLOW_NONFINITE:{index}"))?;
        require_finite(fast, &format!("E_FAST_NONFINITE:{index}"))?;
        require_finite(minus, &format!("E_MINUS_NONFINITE:{index}"))?;
        require_finite(plus, &format!("E_PLUS_NONFINITE:{index}"))?;
        if !(-1.0..=1.0).contains(&minus) {
            return Err(format!("E_MINUS_RANGE:{index}"));
        }
        if !(-1.0..=1.0).contains(&plus) {
            return Err(format!("E_PLUS_RANGE:{index}"));
        }
    }

    for (index, edge) in input.edges.iter().enumerate() {
        let reverse = &input.edges[edge.reverse];
        if reverse.reverse != index {
            return Err(format!("E_REVERSE_INVOLUTION:{index}"));
        }
        if reverse.src != edge.dst || reverse.dst != edge.src {
            return Err(format!("E_REVERSE_ENDPOINTS:{index}"));
        }
        if reverse.active != edge.active {
            return Err(format!("E_ACTIVE_RECIPROCITY:{index}"));
        }
        if reverse.slow_bits != edge.slow_bits {
            return Err(format!("E_SLOW_RECIPROCITY:{index}"));
        }
        if reverse.fast_bits != edge.fast_bits {
            return Err(format!("E_FAST_RECIPROCITY:{index}"));
        }
        if reverse.minus_bits != edge.minus_bits {
            return Err(format!("E_MINUS_RECIPROCITY:{index}"));
        }
        if reverse.plus_bits != edge.plus_bits {
            return Err(format!("E_PLUS_RECIPROCITY:{index}"));
        }
    }

    Ok(denominator)
}

fn plan(input: &Input, denominator: f32) -> Result<Vec<EdgeReceipt>, String> {
    let placeholder = EdgeReceipt {
        gradient: 0,
        delta: 0,
        raw_fast: 0,
        raw_total: 0,
        projected_total: 0,
        planned_fast: 0,
        committed_fast: 0,
        visible_post_total: 0,
        applied: false,
        changed: false,
    };
    let mut receipts = vec![placeholder; input.edges.len()];
    let mut planned = vec![false; input.edges.len()];

    for leader in 0..input.edges.len() {
        if planned[leader] {
            continue;
        }
        let edge = &input.edges[leader];
        let reverse_index = edge.reverse;
        let reverse = &input.edges[reverse_index];

        let slow = f32::from_bits(edge.slow_bits);
        let fast = f32::from_bits(edge.fast_bits);
        let minus = f32::from_bits(edge.minus_bits);
        let plus = f32::from_bits(edge.plus_bits);
        let numerator = minus - plus;
        require_finite(numerator, &format!("E_NUMERATOR_NONFINITE:{leader}"))?;
        let gradient = (numerator / denominator) * GRADIENT_SIGN;
        require_finite(gradient, &format!("E_GRADIENT_NONFINITE:{leader}"))?;
        let delta = (-input.config.eta) * gradient;
        require_finite(delta, &format!("E_DELTA_NONFINITE:{leader}"))?;
        let raw_fast = fast + delta;
        require_finite(raw_fast, &format!("E_RAW_FAST_NONFINITE:{leader}"))?;
        let raw_total = slow + raw_fast;
        require_finite(raw_total, &format!("E_RAW_TOTAL_NONFINITE:{leader}"))?;
        let projected_total = if ENABLE_TOTAL_CLAMP {
            raw_total.clamp(input.config.lower, input.config.upper)
        } else {
            raw_total
        };
        require_finite(
            projected_total,
            &format!("E_PROJECTED_TOTAL_NONFINITE:{leader}"),
        )?;
        let planned_fast = if STORE_FAST_RESIDUAL {
            projected_total - slow
        } else {
            projected_total
        };
        require_finite(planned_fast, &format!("E_PLANNED_FAST_NONFINITE:{leader}"))?;

        let apply_pair = edge.active || UPDATE_INACTIVE;
        let leader_fast = if apply_pair { planned_fast } else { fast };
        let reverse_fast = if apply_pair && WRITE_REVERSE_HALF {
            planned_fast
        } else {
            f32::from_bits(reverse.fast_bits)
        };
        let leader_post = (slow + leader_fast).clamp(input.config.lower, input.config.upper);
        let reverse_slow = f32::from_bits(reverse.slow_bits);
        let reverse_post =
            (reverse_slow + reverse_fast).clamp(input.config.lower, input.config.upper);
        require_finite(leader_post, &format!("E_POST_TOTAL_NONFINITE:{leader}"))?;
        require_finite(
            reverse_post,
            &format!("E_POST_TOTAL_NONFINITE:{reverse_index}"),
        )?;

        let common = EdgeReceipt {
            gradient: gradient.to_bits(),
            delta: delta.to_bits(),
            raw_fast: raw_fast.to_bits(),
            raw_total: raw_total.to_bits(),
            projected_total: projected_total.to_bits(),
            planned_fast: planned_fast.to_bits(),
            committed_fast: leader_fast.to_bits(),
            visible_post_total: leader_post.to_bits(),
            applied: apply_pair,
            changed: leader_fast.to_bits() != edge.fast_bits,
        };
        receipts[leader] = common.clone();
        receipts[reverse_index] = EdgeReceipt {
            committed_fast: reverse_fast.to_bits(),
            visible_post_total: reverse_post.to_bits(),
            changed: reverse_fast.to_bits() != reverse.fast_bits,
            ..common
        };
        planned[leader] = true;
        planned[reverse_index] = true;
    }

    Ok(receipts)
}

fn mutate_frozen_receipt(mut hashes: Vec<String>) -> Vec<String> {
    if MUTATE_FROZEN_RECEIPT {
        let replacement = if hashes[0].starts_with('0') { '1' } else { '0' };
        hashes[0].replace_range(0..1, &replacement.to_string());
    }
    hashes
}

fn render_receipt(input: &Input, receipts: &[EdgeReceipt]) -> String {
    let frozen = mutate_frozen_receipt(input.frozen.clone());
    let mut output = format!(
        "{OUTPUT_SCHEMA} APPLIED {} {}",
        input.edges.len(),
        input.node_count
    );
    for hash in frozen {
        output.push(' ');
        output.push_str(&hash);
    }
    output.push('\n');

    for (index, (edge, receipt)) in input.edges.iter().zip(receipts).enumerate() {
        output.push_str(&format!(
            "ROW {index} {} {} {} {} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {:08x} {} {}\n",
            edge.src,
            edge.dst,
            edge.reverse,
            u8::from(edge.active),
            edge.slow_bits,
            edge.fast_bits,
            edge.minus_bits,
            edge.plus_bits,
            receipt.gradient,
            receipt.delta,
            receipt.raw_fast,
            receipt.raw_total,
            receipt.projected_total,
            receipt.planned_fast,
            receipt.committed_fast,
            receipt.visible_post_total,
            u8::from(receipt.applied),
            u8::from(receipt.changed),
        ));
    }
    output
}

fn execute(path: &str) -> Result<String, String> {
    let text = fs::read_to_string(path).map_err(|_| "E_INPUT_IO".to_owned())?;
    let input = parse_input(&text)?;
    let denominator = validate(&input)?;
    let receipts = plan(&input, denominator)?;
    Ok(render_receipt(&input, &receipts))
}

fn main() {
    let mut args = env::args();
    let _program = args.next();
    let path = match (args.next(), args.next()) {
        (Some(path), None) => path,
        _ => {
            eprintln!("{OUTPUT_SCHEMA} REJECTED E_USAGE");
            process::exit(2);
        }
    };
    match execute(&path) {
        Ok(receipt) => print!("{receipt}"),
        Err(code) => {
            eprintln!("{OUTPUT_SCHEMA} REJECTED {code}");
            process::exit(2);
        }
    }
}
