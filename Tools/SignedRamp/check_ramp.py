# SPDX-License-Identifier: AGPL-3.0-only
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy==2.2.6", "cuda-bindings==13.1.1"]
# ///
"""Check the device premises of SignedRampEnvelope. See README.md for scope."""

import argparse
import hashlib
import json
import lzma
from importlib.metadata import version
from pathlib import Path
import platform
import sys

import numpy as np


# One 4x4 block per ordered signed endpoint pair. Each selector occurs twice.
# Green covers the same states in a different block and selector order.
def blocks():
    y, x = np.indices((256, 256), dtype=np.int64)

    def plane(a, b, shift):
        indices = sum(((t + shift) % 8) << (16 + 3 * t) for t in range(16))
        return ((a & 255) | ((b & 255) << 8)).astype("<u8") | np.uint64(indices)

    return np.stack((plane(x - 128, y - 128, 0), plane(127 - x, 127 - y, 3)), axis=-1)


# Exactly 1024 x 1024 threads. Use unnormalized texel centres, and store
# both channels of a texture fetch together. No CUDA toolkit or compiler.
PTX = b"""
.version 7.0
.target sm_70
.address_size 64
.visible .entry sample(.param .u64 texobj, .param .u64 outptr) {
    .reg .b32 x, y, i, t, b;
    .reg .b64 texh, ptr, off;
    .reg .f32 u, v, red, green, z, w;
    ld.param.u64 texh, [texobj];
    ld.param.u64 ptr, [outptr];
    mov.u32 t, %tid.x;
    mov.u32 b, %ctaid.x;
    mad.lo.u32 x, b, 256, t;
    mov.u32 y, %ctaid.y;
    mad.lo.u32 i, y, 1024, x;
    cvt.rn.f32.u32 u, x;
    cvt.rn.f32.u32 v, y;
    add.f32 u, u, 0.5;
    add.f32 v, v, 0.5;
    tex.2d.v4.f32.f32 {red, green, z, w}, [texh, {u, v}];
    mul.wide.u32 off, i, 8;
    add.u64 ptr, ptr, off;
    st.global.v2.f32 [ptr], {red, green};
    ret;
}
\0"""


def capture(device):
    from cuda.bindings import driver as cu

    def call(fn, *args):
        status, *values = fn(*args)
        if status != cu.CUresult.CUDA_SUCCESS:
            raise RuntimeError(f"{fn.__name__} failed with {status.name}")
        if values:
            return values[0]

    call(cu.cuInit, 0)
    dev = call(cu.cuDeviceGet, device)
    ctx = call(cu.cuCtxCreate, None, 0, dev)
    try:
        name = call(cu.cuDeviceGetName, 256, dev).split(b"\0")[0].decode()
        attr = cu.CUdevice_attribute
        major = call(
            cu.cuDeviceGetAttribute, attr.CU_DEVICE_ATTRIBUTE_COMPUTE_CAPABILITY_MAJOR, dev
        )
        minor = call(
            cu.cuDeviceGetAttribute, attr.CU_DEVICE_ATTRIBUTE_COMPUTE_CAPABILITY_MINOR, dev
        )
        meta = dict(gpu=name, sm=f"{major}.{minor}", driver_api=call(cu.cuDriverGetVersion))
        data = blocks()
        desc = cu.CUDA_ARRAY3D_DESCRIPTOR()
        desc.Width = desc.Height = 1024
        desc.Format = cu.CUarray_format.CU_AD_FORMAT_BC5_SNORM
        desc.NumChannels = 2
        array = call(cu.cuArray3DCreate, desc)
        cp = cu.CUDA_MEMCPY2D()
        cp.srcMemoryType = cu.CUmemorytype.CU_MEMORYTYPE_HOST
        cp.srcHost = data.ctypes.data
        cp.srcPitch = cp.WidthInBytes = data.strides[0]
        cp.dstMemoryType = cu.CUmemorytype.CU_MEMORYTYPE_ARRAY
        cp.dstArray = array
        cp.Height = data.shape[0]
        call(cu.cuMemcpy2D, cp)

        resource = cu.CUDA_RESOURCE_DESC()
        resource.resType = cu.CUresourcetype.CU_RESOURCE_TYPE_ARRAY
        resource.res.array.hArray = array
        module = call(cu.cuModuleLoadData, PTX)
        sample = call(cu.cuModuleGetFunction, module, b"sample")
        result = np.empty((2, 1024, 1024, 2), dtype="<f4")
        dst = call(cu.cuMemAlloc, result[0].nbytes)
        modes = (
            cu.CUfilter_mode.CU_TR_FILTER_MODE_POINT,
            cu.CUfilter_mode.CU_TR_FILTER_MODE_LINEAR,
        )
        for mode, view in zip(modes, result, strict=True):
            td = cu.CUDA_TEXTURE_DESC()
            td.addressMode = [cu.CUaddress_mode.CU_TR_ADDRESS_MODE_CLAMP] * 3
            td.filterMode = mode
            texture = call(cu.cuTexObjectCreate, resource, td, None)
            params = np.array([int(texture), int(dst)], dtype=np.uint64)
            args = np.array([params.ctypes.data, params.ctypes.data + 8], dtype=np.uintp)
            call(cu.cuLaunchKernel, sample, 4, 1024, 1, 256, 1, 1, 0, 0, args.ctypes.data, 0)
            call(cu.cuMemcpyDtoH, view.ctypes.data, dst, view.nbytes)
            call(cu.cuTexObjectDestroy, texture)
        return result, meta
    finally:
        call(cu.cuCtxDestroy, ctx)


# Reorder by filter, channel, duplicate slot, selector position, block y, block x.
# The file stores differences of the *bit patterns* modulo 2^32. It does not
# store predictions from the decoder model or require that any checks passed.
def planes(raw):
    return (
        raw.reshape(2, 256, 4, 256, 4, 2).transpose(0, 5, 2, 4, 1, 3).reshape(2, 2, 2, 8, 256, 256)
    )


def pack(raw):
    delta = np.diff(planes(raw).view("<u4"), axis=-1, prepend=np.uint32(0))
    return lzma.compress(delta.astype("<u4").tobytes(), preset=3)


def unpack(data):
    delta = np.frombuffer(lzma.decompress(data), dtype="<u4").reshape(2, 2, 4, 4, 256, 256)
    bits = delta.cumsum(axis=-1, dtype=np.uint32).astype("<u4")
    return bits.transpose(0, 4, 2, 5, 3, 1).reshape(2, 1024, 1024, 2).view("<f4").copy()


def check(raw):
    if not np.isfinite(raw).all() or (np.abs(raw) > 1).any():
        raise ValueError("non-finite or out-of-range texture result")

    p = planes(raw).view("<u4")
    mismatches = {
        "filter": int(np.count_nonzero(p[0] != p[1])),
        "slot": int(np.count_nonzero(p[:, :, 0] != p[:, :, 1])),
        "channel": int(np.count_nonzero(p[:, 1] != np.roll(p[:, 0, :, :, ::-1, ::-1], -3, axis=2))),
    }
    # One representative per state. The three comparisons above check all
    # redundant samples against it, including green under the linear filter.
    actual = p[0, 0, 0].view("<f4")
    c, y, x = np.indices(actual.shape)
    a, b = np.maximum(x - 128, -127), np.maximum(y - 128, -127)
    eight = a > b
    # Integer reference after aliasing -128 to -127, including the separate
    # four-interpolant mode. See Giesen (2021), linked in the Lean module.
    flip = np.where(eight, np.isin(c, [1, 4, 6, 7]), np.isin(c, [1, 4, 5]))
    anchor, other = np.where(flip, b, a), np.where(flip, a, b)
    increment = np.where(
        eight,
        np.array([0, 0, 36, 72, 144, 144, 72, 36])[c],
        np.array([0, 0, 48, 96, 96, 48, 0, 0])[c],
    )
    fixed = np.sign(anchor) * (16513 * np.abs(anchor) // 64) + increment * (other - anchor)
    fixed = np.where(~eight & (c >= 6), np.where(c == 6, -32767, 32767), fixed)
    expected = (fixed / 32767).astype("<f4")
    mismatches["fixed_model"] = int(np.count_nonzero(actual.view("<u4") != expected.view("<u4")))

    # Use the fixed thresholds in converted_ramp_bound. Do not learn a
    # tolerance from the largest observed error. Compare before division.
    domain = (x > y) & (y > 0)
    z = actual.astype(np.float64)
    conversion = np.abs(32767 * z - fixed)
    w = np.array([0, 43, 6, 12, 19, 24, 31, 37])[c]
    residual = np.abs(5461 * z - ((43 - w) * a + w * b))
    mismatches["conversion"] = int(np.count_nonzero(domain & (conversion * 2**25 > 32767)))
    mismatches["ramp43"] = int(np.count_nonzero(domain & (residual * 10_000_000 > 408 * 5461)))
    w7 = np.array([0, 7, 1, 2, 3, 4, 5, 6])[c]
    textbook = np.abs(889 * z - ((7 - w7) * a + w7 * b))

    def worst(errors, denominator):
        i = np.unravel_index(np.where(domain, errors, -1).argmax(), errors.shape)
        return dict(
            e0=int(a[i]),
            e1=int(b[i]),
            code=int(c[i]),
            absolute_error=float(errors[i] / denominator),
        )

    return dict(
        raw_sha256=hashlib.sha256(raw.tobytes()).hexdigest(),
        input_sha256=hashlib.sha256(blocks().tobytes()).hexdigest(),
        states=actual.size,
        texture_reads=raw.size // 2,
        scalar_samples=raw.size,
        eight_value_states=int(domain.sum()),
        mismatches=mismatches,
        worst_conversion=worst(conversion, 32767),
        worst_ramp43=worst(residual, 5461),
        worst_ramp7=worst(textbook, 889),
        endpoint_pair_minus127_minus128=z[:, 0, 1].tolist(),
        dot_64_times_one_eighth_at_32_minus16_code3=float(8 * z[3, 112, 160]),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--capture", type=Path, metavar="NEW_FILE", help="measure using the CUDA driver"
    )
    parser.add_argument("--device", type=int, default=0)
    args = parser.parse_args()
    here = Path(__file__).parent
    if args.capture:
        raw, meta = capture(args.device)
        payload = pack(raw)
        if raw.tobytes() != unpack(payload).tobytes():
            raise ValueError("capture round trip failed")
        with args.capture.open("xb") as out:
            out.write(payload)
        meta.update(
            python=platform.python_version(),
            numpy=np.__version__,
            cuda_bindings=version("cuda-bindings"),
        )
    else:
        print("CPU replay of the recorded device output", file=sys.stderr)
        payload = (here / "sm120.u32.xz").read_bytes()
        raw = unpack(payload)
        saved = json.loads((here / "sm120.json").read_text())
        meta = saved["environment"]

    report = dict(
        environment=meta, archive_sha256=hashlib.sha256(payload).hexdigest(), results=check(raw)
    )
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False))
    if any(report["results"]["mismatches"].values()):
        raise SystemExit("device or recording differs from the reference")
    if not args.capture and saved != report:
        raise SystemExit("recording differs from the saved receipt")


if __name__ == "__main__":
    main()
