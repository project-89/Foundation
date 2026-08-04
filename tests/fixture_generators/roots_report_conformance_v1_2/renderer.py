"""`roots_report_renderer_v1_2` — the only conformant report renderer in v1.2.

Constraint 2 of the frozen v1.2 contract: **generated reports only**. There is no
annotated-prose mode, no hand-authored governed span, and no verdict exemption.
A report is conformant only if it was emitted by a pinned renderer that emits, in
the same pass, (a) the report bytes and (b) a typed slot manifest naming every
governed byte span.

The slot manifest is what makes constraint 6 decidable *and* bounded: exact span
equality proves the report printed the bound value, while the slot manifest proves
it printed it in the slot that claims it. Neither alone is sufficient (see the
`slot_key_swapped_identical_bytes` adversary).
"""

from __future__ import annotations

from typing import Any

from common import render_value, sha256_bytes, value_type_of

RENDERER_ID = "roots_report_renderer_v1_2"
TEMPLATE_ID = "roots_report_md_v1"

SLOT_ROLES = (
    "root_canonical_ref",
    "root_root_commit",
    "root_resolved_commit",
    "root_resolved_tree",
    "component_tracked_entry_count",
    "component_subtree_object",
    "search_matching_file_count",
    "search_matching_line_count",
    "search_exit_status",
    "search_conclusion",
)


class ReportBuilder:
    """Appends literal text and typed slots, recording exact byte spans."""

    def __init__(self) -> None:
        self._chunks: list[bytes] = []
        self._offset = 0
        self.slots: list[dict[str, Any]] = []

    def text(self, value: str) -> None:
        data = value.encode("utf-8")
        self._chunks.append(data)
        self._offset += len(data)

    def slot(self, key: str, role: str, value: Any, renderer: str) -> None:
        if role not in SLOT_ROLES:
            raise ValueError(f"unknown slot role {role!r}")
        data = render_value(value, renderer)
        self.slots.append(
            {
                "slot_key": key,
                "slot_role": role,
                "value_renderer": renderer,
                "value_type": value_type_of(value),
                "byte_offset": self._offset,
                "byte_length": len(data),
                "bytes_sha256": sha256_bytes(data),
            }
        )
        self._chunks.append(data)
        self._offset += len(data)

    @property
    def data(self) -> bytes:
        return b"".join(self._chunks)


def render_report(registry: dict[str, Any], receipts: list[dict[str, Any]]) -> tuple[bytes, dict[str, Any]]:
    """Emit the roots report bytes and its typed slot manifest.

    `registry` is the v1.2 registry document. `receipts` are v1.2 search-receipt
    documents (the `document` member of each control fixture envelope), in the
    order they should appear.
    """
    b = ReportBuilder()
    b.text(
        "# Cross-root scope report\n"
        "\n"
        f"Renderer `{RENDERER_ID}` · template `{TEMPLATE_ID}`.\n"
        "Generated. Do not edit. Every governed value below occupies a typed slot\n"
        "declared in the sibling slot manifest and is bound byte-for-byte by the\n"
        "v1.2 report-binding document.\n"
        "\n"
        "## Sovereign roots\n"
        "\n"
    )
    for root in registry["roots"]:
        rid = root["id"]
        b.text(f"### {rid}\n\n- canonical ref: ")
        b.slot(f"root:{rid}:canonical_ref", "root_canonical_ref", root["canonical_ref"], "raw_string")
        b.text("\n- root commit: ")
        b.slot(f"root:{rid}:root_commit", "root_root_commit", root["root_commit"], "raw_string")
        b.text("\n- resolved commit: ")
        b.slot(
            f"root:{rid}:resolved_commit",
            "root_resolved_commit",
            root["observation"]["resolved_commit"],
            "raw_string",
        )
        b.text("\n- resolved tree: ")
        b.slot(
            f"root:{rid}:resolved_tree",
            "root_resolved_tree",
            root["observation"]["resolved_tree"],
            "raw_string",
        )
        b.text("\n\n")

    b.text("## Components\n\n")
    for component in registry["components"]:
        cid = component["id"]
        b.text(f"### {cid}\n\n- parent root: {component['parent_root_id']}\n")
        b.text(f"- subpath: `{component['subpath']}`\n- tracked entries: ")
        b.slot(
            f"component:{cid}:tracked_entry_count",
            "component_tracked_entry_count",
            component["verified_at"]["tracked_entry_count"],
            "decimal_int",
        )
        b.text("\n- subtree object: ")
        b.slot(
            f"component:{cid}:subtree_object",
            "component_subtree_object",
            component["verified_at"]["subtree_object"],
            "raw_string",
        )
        b.text("\n\n")

    b.text("## Searches\n\n")
    for receipt in receipts:
        rid = receipt["receipt_id"]
        b.text(
            f"### {rid}\n\n"
            f"- query: `{receipt['query']['text']}`\n"
            f"- scope kind: {receipt['scope']['kind']}\n"
        )
        for leg in receipt["roots_searched"]:
            root_id = leg["root_id"]
            b.text(f"- {root_id} matching files: ")
            b.slot(
                f"search:{rid}:{root_id}:matching_file_count",
                "search_matching_file_count",
                leg["derived"]["matching_file_count"],
                "decimal_int",
            )
            b.text(f"\n- {root_id} matching lines: ")
            b.slot(
                f"search:{rid}:{root_id}:matching_line_count",
                "search_matching_line_count",
                leg["derived"]["matching_line_count"],
                "decimal_int",
            )
            b.text(f"\n- {root_id} exit status: ")
            b.slot(
                f"search:{rid}:{root_id}:exit_status",
                "search_exit_status",
                leg["execution"]["exit_status"],
                "decimal_int",
            )
            b.text("\n")
        b.text("- conclusion: ")
        b.slot(
            f"search:{rid}:conclusion",
            "search_conclusion",
            receipt["conclusion"]["claim_type"],
            "raw_string",
        )
        b.text("\n\n")

    data = b.data
    manifest = {
        "schema_version": "1.2.0",
        "renderer_id": RENDERER_ID,
        "template_id": TEMPLATE_ID,
        "report_bytes": len(data),
        "report_sha256": sha256_bytes(data),
        "slots": b.slots,
    }
    return data, manifest
