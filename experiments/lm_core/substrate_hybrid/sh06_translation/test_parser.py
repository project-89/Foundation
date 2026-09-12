"""Closed wire-grammar vectors only, no adapter/model import or inference."""
import json
import unittest

from experiments.lm_core.substrate_hybrid.sh06 import port
from experiments.lm_core.substrate_hybrid.sh06 import runtime as R


class ParserTests(unittest.TestCase):
    def test_all_five_allowed_requests(self):
        read = bytes((1, 0, 0)) * 6
        training = read * (2 * 16384)
        for request in (
            {"kind": "acquire", "sample": 0, "observed": True, "words": training.hex()},
            {"kind": "query", "sample": 131072, "words": read.hex()},
            {"kind": "observe", "observed": False},
            {"kind": "advance", "words": training.hex()},
            {"kind": "read", "sample": 65536, "words": read.hex()},
        ):
            result = port.parse_request(json.dumps(request).encode("ascii"))
            expected = dict(request)
            if "words" in expected:
                expected["words"] = bytes.fromhex(expected["words"])
            self.assertEqual(result, expected)

    def test_malformed_and_authority_fields_rejected(self):
        invalid = [b'[]', b'{}', b'{"kind":"observe","observed":false,"observed":true}',
                   b'{"kind":"observe","observed":1}', b'{"kind":"restore","wire":0}',
                   b'{"kind":"query","sample":true,"words":""}', b'\xff',
                   b'x' * (2 * R.TRAIN_BYTES + 257)]
        for field in ("target", "prediction", "control", "remaining", "memory", "path", "task_id"):
            invalid.append(json.dumps({"kind": "observe", "observed": True, field: 0}).encode())
        for words in ("", "010000" * 5, "020000" * 6, "00FFFF" * 6, "000000" * 6 + "00"):
            invalid.append(json.dumps({"kind": "query", "sample": 0, "words": words}).encode())
        for raw in invalid:
            with self.assertRaises((ValueError, UnicodeError)):
                port.parse_request(raw)

    def test_byte_codec_invalid_domain_rejections(self):
        for wire in (2**34, 65537, 65537 * 131072):
            with self.assertRaises(ValueError):
                R.restore(wire.to_bytes(5, "little"))
        for raw in (b"", bytes(4), bytes(6), bytearray(5)):
            with self.assertRaises(ValueError):
                R.restore(raw)
