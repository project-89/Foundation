#!/bin/bash
# Builds the lattice kernel. usage: build.sh [OUTDIR]   (default: beside this file). Prints the binary's path.
HERE=$(cd "$(dirname "$0")" && pwd); OUT=${1:-$HERE}; mkdir -p "$OUT"
nice -n 10 rustc --edition 2021 -C opt-level=3 -C target-cpu=native -o "$OUT/lattice_kernel" "$HERE/lattice_kernel.rs" || exit 1
echo "$OUT/lattice_kernel"
