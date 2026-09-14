"""Compact update-aware Boolean-atom KV control, primitive engineering only.

Unsigned 16-bit atom addresses are supplied, not learned semantic embeddings.
The common address/semantic interface and other baselines are later work.
Capacity includes header and every record. Oldest-write eviction is explicit;
reads are read-only. No fake sampled-endpoint costs are charged to this control.
"""
from experiments.lm_core.substrate_hybrid.sh06.runtime import boolean, integer

MAGIC = b"R3KV1"
HEADER_BYTES = 9
MAX_BYTES = 1024 * 1024


class KeyValue:
    def __init__(self, byte_budget):
        self.byte_budget = integer(byte_budget, HEADER_BYTES + 3, MAX_BYTES)
        self.capacity = min(65536, (self.byte_budget - HEADER_BYTES) // 3)
        self._records = {}

    def read(self, address):
        return self._records.get(integer(address, 0, 65535))

    def write(self, address, value):
        integer(address, 0, 65535)
        boolean(value)
        evicted = None
        if address in self._records:
            del self._records[address]
        elif len(self._records) == self.capacity:
            evicted = next(iter(self._records))
            del self._records[evicted]
        self._records[address] = value
        return evicted

    def checkpoint(self):
        return MAGIC + self.byte_budget.to_bytes(4, "little") + b"".join(
            key.to_bytes(2, "little") + bytes((int(value),))
            for key, value in self._records.items())

    @classmethod
    def restore(cls, data):
        if type(data) is not bytes or len(data) < HEADER_BYTES or data[:5] != MAGIC:
            raise ValueError("KV checkpoint header")
        result = cls(int.from_bytes(data[5:9], "little"))
        if len(data) > result.byte_budget or (len(data) - HEADER_BYTES) % 3:
            raise ValueError("KV checkpoint length or capacity")
        for i in range(HEADER_BYTES, len(data), 3):
            key = int.from_bytes(data[i:i + 2], "little")
            if key in result._records or data[i + 2] not in (0, 1):
                raise ValueError("duplicate key or non-Boolean value")
            result._records[key] = bool(data[i + 2])
        return result
