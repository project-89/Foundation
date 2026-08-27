"""Small, read-only scientific hypothesis index for the research coordinator.

Hypotheses are synthesis records, not execution authority. Experiments and
formal jobs may point at them, but command success never mutates their state.
"""

from __future__ import annotations

import json
import hashlib
from pathlib import Path
from typing import Any

from experiments.lm_core.command_center import work_objects


HYPOTHESIS_SCHEMA = Path("experiments/lm_core/hypothesis.schema.json")
DOMAIN_REGISTRY = Path("experiments/lm_core/hypothesis_domains.json")
DOMAIN_SCHEMA = Path("experiments/lm_core/hypothesis_domains.schema.json")
HYPOTHESIS_ROOT = Path("experiments/lm_core/hypotheses")
MANIFEST_ROOT = Path("experiments/lm_core/research_manifests")
MANIFEST_SCHEMA = Path("experiments/lm_core/research_manifest.schema.json")


class HypothesisError(RuntimeError):
    """The hypothesis spine is malformed or a manifest points outside it."""


DEFINITION_FIELDS = (
    "hypothesis_id", "domain_id", "subdomain_id", "kind", "statement",
    "claim_ceiling", "strongest_falsifier", "parent_hypothesis_ids",
    "competing_hypothesis_ids",
)


def definition_sha256(record: dict[str, Any]) -> str:
    preimage = {key: record[key] for key in DEFINITION_FIELDS}
    raw = (json.dumps(preimage, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
    return hashlib.sha256(raw).hexdigest()


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise HypothesisError(f"cannot read hypothesis record {path}: {exc}") from exc


def _validate_manifest_work_spec_binding(
    work_id: str,
    manifest_sha256: str,
    work_records: list[dict[str, Any]],
) -> dict[str, Any]:
    """Validate one local authority lineage and return its active WorkSpec.

    A research manifest binds the founding generation.  Later WorkSpecs are
    selected only through the validated correction/supersession lineage, so a
    legitimate successor neither duplicates nor rewrites that frozen binding.
    """
    foreign_records = [
        record for record in work_records
        if record.get("work_id") != work_id
    ]
    if foreign_records:
        raise HypothesisError(f"research manifest/WorkSpec work_id mismatch: {work_id}")
    if not work_records:
        raise HypothesisError(
            f"research manifest {work_id} requires an affected Work closure"
        )
    try:
        closure = work_objects.validate_closure(work_records, work_id)
    except work_objects.WorkObjectError as exc:
        raise HypothesisError(
            f"invalid affected Work closure for research manifest {work_id}: {exc}"
        ) from exc
    founding_work_spec = next(
        record
        for record in closure["all_records"]
        if record.get("object_type") == "work_spec" and record.get("generation") == 0
    )
    active_work_spec = closure["work_spec"]
    if founding_work_spec.get("author", {}).get("context_sha256") != manifest_sha256:
        raise HypothesisError(f"research manifest/WorkSpec context mismatch: {work_id}")
    return active_work_spec


def _load_affected_work_records(
    repo_root: Path, work_id: str
) -> list[dict[str, Any]]:
    """Load one manifest-indexed authority shard without a global-store walk."""
    try:
        return work_objects.load_objects(
            repo_root,
            work_id=work_id,
            verify_git=False,
            require_active=False,
            authority_only=True,
        )
    except work_objects.WorkObjectError as exc:
        raise HypothesisError(
            f"invalid affected Work closure for research manifest {work_id}: {exc}"
        ) from exc


def load_registry(repo_root: Path) -> dict[str, dict[str, Any]]:
    schema = _load_json(repo_root / HYPOTHESIS_SCHEMA)
    domain_schema = _load_json(repo_root / DOMAIN_SCHEMA)
    domains_record = _load_json(repo_root / DOMAIN_REGISTRY)
    domain_errors = work_objects.schema_errors(domains_record, domain_schema)
    if domain_errors:
        raise HypothesisError("invalid hypothesis domain registry: " + "; ".join(domain_errors))
    legacy_registry = _load_json(repo_root / "program/living_mind/work_registry.json")
    legacy_work_ids = {row["id"] for row in legacy_registry["work_items"]}
    architecture = _load_json(repo_root / "program/architecture/living_mind.json")

    def all_strings(value: Any) -> set[str]:
        if isinstance(value, str):
            return {value}
        if isinstance(value, list):
            return set().union(*(all_strings(item) for item in value)) if value else set()
        if isinstance(value, dict):
            result = set(value.keys())
            for item in value.values():
                result.update(all_strings(item))
            return result
        return set()

    architecture_ids = all_strings(architecture)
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
        if value["definition_sha256"] != definition_sha256(value):
            raise HypothesisError(f"hypothesis definition digest mismatch: {hypothesis_id}")
        if value["domain_id"] not in domains:
            raise HypothesisError(f"unknown domain {value['domain_id']} in {hypothesis_id}")
        if value["subdomain_id"] not in domains[value["domain_id"]]:
            raise HypothesisError(
                f"unknown subdomain {value['domain_id']}/{value['subdomain_id']} in {hypothesis_id}"
            )
        records[hypothesis_id] = value

        registry_text = (repo_root / "generated/registry.yaml").read_text(encoding="utf-8")
        for work_id in value["links"]["work_ids"]:
            if work_id.startswith("lmw2-"):
                if not (repo_root / "program/living_mind/work_objects" / work_id / "work_spec").is_dir():
                    raise HypothesisError(f"{hypothesis_id} references unknown v2 work {work_id}")
            elif work_id not in legacy_work_ids:
                raise HypothesisError(f"{hypothesis_id} references unknown legacy work {work_id}")
        for claim_id in value["links"]["claim_ids"]:
            if not (repo_root / "program/claims" / f"{claim_id}.json").is_file():
                raise HypothesisError(f"{hypothesis_id} references unknown claim {claim_id}")
        for declaration in value["links"]["lean_declarations"]:
            if f"- decl: {declaration}\n" not in registry_text:
                raise HypothesisError(
                    f"{hypothesis_id} references unknown Lean declaration {declaration}"
                )
        for architecture_id in value["links"]["architecture_ids"]:
            if architecture_id not in architecture_ids:
                raise HypothesisError(
                    f"{hypothesis_id} references unknown architecture id {architecture_id}"
                )
        for evidence in value["links"]["evidence"]:
            reference_type = evidence["reference_type"]
            relation = evidence["relation"]
            if reference_type == "work" and relation != "instrument_only":
                raise HypothesisError(
                    f"{hypothesis_id} cannot derive epistemic outcome {relation} from bare work"
                )
            if reference_type == "path":
                evidence_path = repo_root / evidence["reference"]
                try:
                    raw = evidence_path.read_bytes()
                except OSError as exc:
                    raise HypothesisError(
                        f"{hypothesis_id} evidence path is unavailable: {evidence_path}"
                    ) from exc
                if evidence["bytes"] != len(raw) or evidence["sha256"] != hashlib.sha256(raw).hexdigest():
                    raise HypothesisError(
                        f"{hypothesis_id} evidence identity mismatch: {evidence_path}"
                    )
            elif reference_type == "lean_declaration":
                if f"- decl: {evidence['reference']}\n" not in registry_text:
                    raise HypothesisError(
                        f"{hypothesis_id} references unknown Lean declaration {evidence['reference']}"
                    )

    for hypothesis_id, value in records.items():
        for relation in ("parent_hypothesis_ids", "competing_hypothesis_ids"):
            missing = sorted(set(value[relation]) - records.keys())
            if missing:
                raise HypothesisError(
                    f"{hypothesis_id} has unknown {relation}: {', '.join(missing)}"
                )
        if value["state"] == "supported" and not any(
            row["relation"] == "supports"
            and row["reference_type"] in {"path", "lean_declaration"}
            for row in value["links"]["evidence"]
        ):
            raise HypothesisError(
                f"{hypothesis_id} supported state lacks content-bound support evidence"
            )
    return records


def validate_manifest_links(manifest: dict[str, Any], repo_root: Path) -> None:
    """Require one primary hypothesis for every v2 research manifest."""
    if manifest.get("schema_version") != 2:
        if "hypothesis_links" in manifest:
            raise HypothesisError("research manifest v1 forbids hypothesis_links")
        return
    records = load_registry(repo_root)
    links = manifest.get("hypothesis_links", [])
    linked_ids = [row["hypothesis_id"] for row in links]
    if len(linked_ids) != len(set(linked_ids)):
        raise HypothesisError("research manifest repeats a hypothesis_id")
    primary = [row for row in links if row.get("role") == "primary"]
    if len(primary) != 1:
        raise HypothesisError("research manifest v2 requires exactly one primary hypothesis")
    unknown = sorted({row["hypothesis_id"] for row in links} - records.keys())
    if unknown:
        raise HypothesisError("unknown hypothesis_ids: " + ", ".join(unknown))
    for link in links:
        expected = records[link["hypothesis_id"]]["definition_sha256"]
        if link["hypothesis_definition_sha256"] != expected:
            raise HypothesisError(
                f"hypothesis definition digest mismatch: {link['hypothesis_id']}"
            )


def snapshot(
    repo_root: Path,
    *,
    hypothesis_id: str | None = None,
    domain: str | None = None,
    subdomain: str | None = None,
    state: str | None = None,
) -> dict[str, Any]:
    records = load_registry(repo_root)
    domains_record = _load_json(repo_root / DOMAIN_REGISTRY)
    domain_map = {
        row["domain_id"]: {item["subdomain_id"] for item in row["subdomains"]}
        for row in domains_record["domains"]
    }
    if domain and domain not in domain_map:
        raise HypothesisError(f"unknown domain {domain}")
    if subdomain:
        known_subdomains = set().union(*domain_map.values())
        if subdomain not in known_subdomains:
            raise HypothesisError(f"unknown subdomain {subdomain}")
        if domain and subdomain not in domain_map[domain]:
            raise HypothesisError(f"subdomain {subdomain} is not in domain {domain}")
    linked_manifests: dict[str, list[dict[str, str]]] = {key: [] for key in records}
    manifest_schema = _load_json(repo_root / MANIFEST_SCHEMA)
    for path in sorted((repo_root / MANIFEST_ROOT).glob("*.json")):
        value = _load_json(path)
        errors = work_objects.schema_errors(value, manifest_schema)
        if errors:
            raise HypothesisError(f"invalid committed research manifest {path}: {'; '.join(errors)}")
        if value.get("schema_version") == 2:
            validate_manifest_links(value, repo_root)
        raw = path.read_bytes()
        stable_raw = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
        if raw != stable_raw:
            raise HypothesisError(f"research manifest is not Foundation-stable JSON: {path}")
        expected_work_id = "lmw2-" + hashlib.sha256(raw).hexdigest()[:32]
        if path.stem != expected_work_id:
            raise HypothesisError(f"research manifest filename/identity mismatch: {path}")
        affected_records = _load_affected_work_records(repo_root, path.stem)
        _validate_manifest_work_spec_binding(
            path.stem, hashlib.sha256(raw).hexdigest(), affected_records
        )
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
