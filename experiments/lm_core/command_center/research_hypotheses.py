"""Small, read-only scientific hypothesis index for the research coordinator.

Hypotheses are synthesis records, not execution authority. Experiments and
formal jobs may point at them, but command success never mutates their state.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from experiments.lm_core.command_center import work_objects


HYPOTHESIS_SCHEMA = Path("experiments/lm_core/hypothesis.schema.json")
DOMAIN_REGISTRY = Path("experiments/lm_core/hypothesis_domains.json")
HYPOTHESIS_ROOT = Path("experiments/lm_core/hypotheses")
MANIFEST_ROOT = Path("experiments/lm_core/research_manifests")


class HypothesisError(RuntimeError):
    """The hypothesis spine is malformed or a manifest points outside it."""


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise HypothesisError(f"cannot read hypothesis record {path}: {exc}") from exc


def load_registry(repo_root: Path) -> dict[str, dict[str, Any]]:
    schema = _load_json(repo_root / HYPOTHESIS_SCHEMA)
    domains_record = _load_json(repo_root / DOMAIN_REGISTRY)
    domains: dict[str, set[str]] = {}
    for row in domains_record.get("domains", []):
        domain_id = row.get("domain_id")
        if not isinstance(domain_id, str) or domain_id in domains:
            raise HypothesisError(f"duplicate or invalid domain_id {domain_id!r}")
        raw_subdomains = row.get("subdomains", [])
        subdomains = {item.get("subdomain_id") for item in raw_subdomains}
        if None in subdomains or len(subdomains) != len(raw_subdomains):
            raise HypothesisError(f"duplicate or invalid subdomain in {domain_id}")
        domains[domain_id] = set(subdomains)

    records: dict[str, dict[str, Any]] = {}
    for path in sorted((repo_root / HYPOTHESIS_ROOT).glob("LMHYP-*.json")):
        value = _load_json(path)
        errors = work_objects.schema_errors(value, schema)
        if errors:
            raise HypothesisError(f"invalid hypothesis {path}: {'; '.join(errors)}")
        hypothesis_id = value["hypothesis_id"]
        if path.name != f"{hypothesis_id}.json":
            raise HypothesisError(f"hypothesis filename/id mismatch: {path}")
        if hypothesis_id in records:
            raise HypothesisError(f"duplicate hypothesis_id {hypothesis_id}")
        if value["domain_id"] not in domains:
            raise HypothesisError(f"unknown domain {value['domain_id']} in {hypothesis_id}")
        if value["subdomain_id"] not in domains[value["domain_id"]]:
            raise HypothesisError(
                f"unknown subdomain {value['domain_id']}/{value['subdomain_id']} in {hypothesis_id}"
            )
        records[hypothesis_id] = value

    for hypothesis_id, value in records.items():
        for relation in ("parent_hypothesis_ids", "competing_hypothesis_ids"):
            missing = sorted(set(value[relation]) - records.keys())
            if missing:
                raise HypothesisError(
                    f"{hypothesis_id} has unknown {relation}: {', '.join(missing)}"
                )
    return records


def validate_manifest_links(manifest: dict[str, Any], repo_root: Path) -> None:
    """Require one primary hypothesis for every v2 research manifest."""
    if manifest.get("schema_version") != 2:
        return
    records = load_registry(repo_root)
    links = manifest.get("hypothesis_links", [])
    primary = [row for row in links if row.get("role") == "primary"]
    if len(primary) != 1:
        raise HypothesisError("research manifest v2 requires exactly one primary hypothesis")
    unknown = sorted({row["hypothesis_id"] for row in links} - records.keys())
    if unknown:
        raise HypothesisError("unknown hypothesis_ids: " + ", ".join(unknown))


def snapshot(
    repo_root: Path,
    *,
    hypothesis_id: str | None = None,
    domain: str | None = None,
    subdomain: str | None = None,
    state: str | None = None,
) -> dict[str, Any]:
    records = load_registry(repo_root)
    linked_manifests: dict[str, list[dict[str, str]]] = {key: [] for key in records}
    for path in sorted((repo_root / MANIFEST_ROOT).glob("*.json")):
        value = _load_json(path)
        for link in value.get("hypothesis_links", []):
            target = link.get("hypothesis_id")
            if target in linked_manifests:
                linked_manifests[target].append(
                    {
                        "manifest_path": str(path.relative_to(repo_root)),
                        "relation": link["relation"],
                        "role": link["role"],
                        "work_id": path.stem,
                    }
                )
    selected = []
    for key, value in sorted(records.items()):
        if hypothesis_id and key != hypothesis_id:
            continue
        if domain and value["domain_id"] != domain:
            continue
        if subdomain and value["subdomain_id"] != subdomain:
            continue
        if state and value["state"] != state:
            continue
        selected.append({**value, "research_manifests": linked_manifests[key]})
    if hypothesis_id and not selected:
        raise HypothesisError(f"unknown hypothesis_id {hypothesis_id}")
    return {
        "count": len(selected),
        "hypotheses": selected,
        "state_semantics": (
            "Hypothesis state changes only through an explicit reviewed synthesis edit; "
            "experiment exit status never promotes it automatically."
        ),
    }
