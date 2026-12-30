# SPDX-License-Identifier: AGPL-3.0-only
"""Independent standard-library replay by direct indexing and integer comparisons."""

from array import array
from fractions import Fraction
import hashlib
import json
import lzma
from pathlib import Path
import struct
import sys


def main():
    here = Path(__file__).parent
    receipt = json.loads((here / "sm120.json").read_bytes())
    archive = (here / "sm120.u32.xz").read_bytes()
    if hashlib.sha256(archive).hexdigest() != receipt["archive_sha256"]:
        raise ValueError("archive digest mismatch")
    # Undo delta coding in place, retaining the stored axis order.
    bits = array("I", lzma.decompress(archive))
    if bits.itemsize != 4 or len(bits) != 4_194_304:
        raise ValueError("expected 4,194,304 32-bit words")
    if sys.byteorder == "big":
        bits.byteswap()
    for base in range(0, len(bits), 256):
        for j in range(base + 1, base + 256):
            bits[j] = (bits[j - 1] + bits[j]) & 0xFFFFFFFF

    def expand(x):
        return 258 * x + (x >= 64) - (x <= -64)

    # Binary32 values nearest nonzero multiples of 1/32767 have exponent
    # at least -15. Thus 2^38 suffices as a common denominator, including zero.
    scale = 2**38
    conversion = ramp = textbook = count = 0
    for by in range(256):
        for bx in range(256):
            a, b = max(-127, bx - 128), max(-127, by - 128)
            p, q, d = expand(a), expand(b), 48 * (b - a)
            for code, weight in enumerate((0, 43, 6, 12, 19, 24, 31, 37)):
                n = (43 - weight) * a + weight * b
                if a > b:
                    x = b if code in (1, 4, 6, 7) else a
                    fixed = 6 * n + expand(x) - 258 * x
                else:
                    fixed = (p, q, p + d, p + 2 * d, q - 2 * d, q - d, -32767, 32767)[code]
                expected = struct.pack("<f", fixed / 32767)
                (word,) = struct.unpack("<I", expected)
                red = code * 65536 + by * 256 + bx
                green = 2**20 + ((code - 3) % 8) * 65536 + (255 - by) * 256 + (255 - bx)
                for offset in (0, 2**19, 2**21, 2**21 + 2**19):
                    if bits[red + offset] != word or bits[green + offset] != word:
                        raise ValueError(f"sample mismatch at {bx - 128}, {by - 128}, code {code}")
                if bx > by > 0:
                    count += 1
                    (z,) = struct.unpack("<f", expected)
                    num, den = z.as_integer_ratio()
                    if scale % den:
                        raise ValueError("common denominator is insufficient")
                    value = num * (scale // den)
                    w = (0, 7, 1, 2, 3, 4, 5, 6)[code]
                    conversion = max(conversion, abs(32767 * value - fixed * scale))
                    ramp = max(ramp, abs(5461 * value - n * scale))
                    textbook = max(textbook, abs(889 * value - ((7 - w) * a + w * b) * scale))

    if count != 259080 or conversion * 2**25 > 32767 * scale or ramp * 10**7 > 408 * 5461 * scale:
        raise ValueError("range or tolerance failed")
    print(f"{len(bits)} samples matched, {count} restricted states checked")
    for name, maximum, divisor in (
        ("conversion", conversion, 32767),
        ("ramp43", ramp, 5461),
        ("ramp7", textbook, 889),
    ):
        error = Fraction(maximum, divisor * scale)
        if float(error) != receipt["results"]["worst_" + name]["absolute_error"]:
            raise ValueError(f"maximum differs for {name}")
        print(name, error)


if __name__ == "__main__":
    main()
