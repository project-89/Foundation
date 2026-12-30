# Testing a decoded row bound

Can a pruning rule assume that a decoded key still has norm at most 1.10?
Even a tile of unit rows can violate that cap after decoding. Consider
endpoints 32 and −16 with selector 3. Repeat the decoded component 64 times.
Its dot product with the unit query whose entries are all 1/8 is about
1.172 using the recorded scalar. The proof below bounds decoded rows.

## PROVEN (Lean 4)

[SignedRampEnvelope](../../Foundation/Rung0_Substrate/SignedRampEnvelope.lean)
uses the signed integer model based on Fabian Giesen’s
[GPU BCn decoding](https://fgiesen.wordpress.com/2021/10/04/gpu-bcn-decoding/).
In eight-value mode, choose anchor `x`, other endpoint `y` and step `r`
from the selector. Anchor indices refer to the two stored endpoints.

| Selector | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Anchor index | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| Step r | 0 | 0 | 6 | 12 | 24 | 24 | 12 | 6 |
| Weight of endpoint 1, in 43rds | 0 | 43 | 6 | 12 | 19 | 24 | 31 | 37 |

Let `N = (43−r)x + ry` and `c = sign(x)·[|x| ≥ 64]`. The model expands
the anchor to `258x + c`, so the fixed-point numerator is `6N + c`.
Since `6·5461 = 32766`, the error against `N/5461` before conversion is

```text
|5461c − N| / (32767·5461) ≤ 7293 / (32767·5461).
```

The bound holds for integer endpoints in [−127,127] and all integer
steps from 0 through 24. Equality holds at `(64, −127, 24)`.
An additional absolute conversion error of at most 2⁻²⁵ gives a total
bound of 0.0000408. For components in [−1,1], `signed_row_norm_le`
squares and sums the coordinate bounds `min(1, |N/5461| + 0.0000408)`
and takes the square root.

[PostDecodeAttention](../../Foundation/Rung0_Substrate/PostDecodeAttention.lean)
uses bounds on the actual decoded keys and values. It compares a pruned
read with the existing dense ring-buffer read on the same rows. With
positive retained mass lower bound `Z`, discarded mass upper bound `W`
and value norm bound `V`, accept only if `2VW ≤ ε(Z+W)`. The alternative
is the dense read. The proof derives the bounds from a nonempty retained
seed and a covering family of skipped blocks. The basic omitted-mass
estimate is standard, see [Lemma 9](https://web.stanford.edu/class/msande319/lectures/lecture-5-notes.pdf#page=7).

The input can arise from **unit-norm source rows**. In `unit_source_tile`,
concatenate 16 copies of this tile horizontally. Each of the four resulting
64-component rows has squared norm one.

```text
 1/8   1/8   1/8   1/8
−1/8  −1/8  −1/8  −1/8
 1/4    0     0     0
 1/8   1/8   1/8   1/8
```

Round 127 times the tile maximum and minimum to the nearest integer,
obtaining 32 and −16. For component `u`, round `7(32 − 127u)/48` and
clamp to steps 0 through 7. Steps 0 and 7 use selectors 0 and 1.
Interior step `j` uses selector `j+1`. This rational reference rule yields
selector 3 throughout the first and last rows.

In `cutoff_counterexample`, the score scale is 300 and the decay gap is
349. The 1.10 cap predicts −19, below a −18 cutoff. The modeled score is
positive even allowing for conversion error. With a retained row of
score and value zero and a skipped value of one, the error exceeds 1/2.
At tolerance 1/2 valid mass bounds force the guard to return the dense read.

## PRELIMINARY / EXPLORATORY

These measurements cover one device and have no preregistration or
independent audit. [The receipt](sm120.json) records an NVIDIA GeForce RTX
5050 Laptop GPU, SM 12.0, CUDA driver API 13050 (Linux driver 620.85.02).
The probe uploads one BC5_SNORM block per ordered pair of signed bytes.
Each selector occurs in two positions. Green reverses the endpoint grid
and rotates the selector by three. Sampling the 1024 × 1024 texture once
with each of point and linear filtering at texel centres yields 2,097,152
texture reads and 4,194,304 scalar channel values.

- Across 524,288 endpoint/selector states the representative values
  matched the integer reference rounded to binary32 bit for bit. There
  were zero disagreements between the two positions, filters or channels
  after aligning their layouts.
- For the 259,080 states with `−127 ≤ e₁ < e₀ ≤ 127`, there were no
  violations of either fixed tolerance above. The largest absolute error
  was 0.00004077082675 against the /43 surrogate and 0.02661214 against
  the usual /7 interpolation. The exact maxima and witnesses are in the receipt.
- At `(e₀,e₁) = (−127,−128)`, selector 7 returned +1. Comparing the
  raw bytes as signed values before aliasing −128 to −127 would select
  the wrong mode and predict −1. Exclude −128 or canonicalize before
  selecting a mode when applying this model.

## Reproduce

Run the [math track](../../CONTRIBUTING.md#verify-the-mathematics) from
the repository root to check the proofs. No GPU or Python packages are
needed for the proofs or for this independent replay from the root.

```sh
cd Tools/SignedRamp
sha256sum -c SHA256SUMS
python3 -I -S crosscheck.py
```

The standard-library check indexes the stored words directly. It checks
every sample against a second implementation of the model, compares the
tolerances by integer arithmetic and prints the three exact error maxima
as fractions. The /43 maximum in this recording is 7470877/183240753152.

For a second replay and negative controls in the same directory, use
Python 3.12 and NumPy 2.2.6. The optional `uv` commands isolate the
dependencies. With NumPy installed, ordinary `python` works for both.

```sh
uv run --no-project --python 3.12 --with numpy==2.2.6 python check_ramp.py
uv run --no-project --python 3.12 --with numpy==2.2.6 python -B -m unittest -v test_check_ramp
```

The default probe verifies the recorded bytes and reproduces the JSON
on stdout. The environment field describes the original capture. Controls
check a one-bit corruption, an all-zero substitute and a nonfinite sample.

For a fresh measurement from this directory, use a CUDA driver with
BC5_SNORM texture support. The script pins NumPy and CUDA bindings and
loads the embedded PTX through the driver. The capture path must be new.

```sh
out=$(mktemp -d)
uv run --python 3.12 check_ramp.py --capture "$out/device.u32.xz" > "$out/device.json"
diff -u sm120.json "$out/device.json"
```

A differing environment or compressor may change the JSON. Compare
`results.raw_sha256` for identity of the actual samples. Any failed check
returns nonzero. A conversion error above 2⁻²⁵ in the restricted domain would invalidate
that premise for the tested device. A different bit pattern alone need
not violate the error bound.

[The archive](sm120.u32.xz) retains **every returned bit**, independent of
the model. The raw digest is over little-endian binary32 in filter, pixel
y, pixel x, channel order. To compress, permute to filter, channel, slot,
selector position, block y, block x. Store adjacent differences of the
unsigned 32-bit patterns modulo 2³² along block x, starting from zero,
then apply XZ. Capture checks the round trip byte for byte.

## HARD BOUNDARY (do not round up)

The /43 ramp is an approximation to an explicit model. This test cannot
identify the internal arithmetic of a GPU. Coverage is exhaustive only
over endpoint pairs and selectors in the stated layouts. It does not
cover all block contents, channel pairings, positions, off-centre filtering,
other drivers or other devices. No device result is an axiom in Lean.

The unit-row construction concerns one rational rounding rule. It gives
no frequency estimate and makes no claim about any production encoder.
The probe tests individual components. The 64-dimensional dot product
is calculated from the recorded scalar. The certificate concerns one read
in real arithmetic.
It does not certify a floating-point kernel, propagation through later
layers, agreement with an uncompressed model, quality or speed.
