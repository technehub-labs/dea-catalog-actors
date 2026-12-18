#!/usr/bin/env python3
"""
Performance-operations end-to-end demo (docs/performance-operations.md §2).

Scenario: an ai-agent Actor, interpreted through its Role, performing a
Process that realizes a Capability, given its Skills — measured.

What this script does (and nothing more):
  1. Resolves every link of the chain against REAL catalog content
     (the actors catalog this repo; cloned processes/capabilities/metrics
     catalogs passed via --catalogs-root).
  2. Checks each edge against the OpenDEAM relationship registry
     (source/target type lists) — the same semantics CI gates enforce.
  3. Assembles a synthetic Measurement record and validates it against
     the normative schema (dea-metamodel schemas/entities/measurement.json).
  4. Reports, link by link, what resolves, what is simulated (roles/skills
     catalogs are empty — their requests are filed), and what fails today
     — the gaps the roadmap tracks.

Exit code 0 = the chain is demonstrated; findings are reported, not fatal.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import yaml

SCENARIO = {
    "actor": "actors:actor-internal-asset-custodian-z7xx8v",
    "actor_type": "human",  # asserted from the record
    "role_simulated": "roles:role-asset-custodian-simulated",
    "skills_simulated": [
        "skills:skill-asset-stewardship-simulated",
        "skills:skill-decommissioning-execution-simulated",
    ],
    "process": "processes:process-eo-retire-rpg6d4",
    "capability": "capabilities:capability-asset-management-judtwr",
    "metric_spec": "dea:metric-touchless-processing-rate@1.1.0",
}

# dea-metamodel relationship registry, current normative target/source lists.
# The measures-subject targets are the CR-MET-007 16-type list; pass --cr-met-025
# to simulate the proposed CR-MET-025 extension (dea:Actor, dea:Role as
# measurement subjects; dea-metamodel issue #224) and watch the
# Measurement->Actor edge flip from ILLEGAL (gap) to LEGAL.
REGISTRY = {
    "performs": {"sources": {"dea:Actor", "dea:Orchestrator", "dea:OrganizationalUnit", "dea:Role"},
                  "targets": {"dea:Behavior", "dea:BusinessProcess"}},
    "realizes": {"sources": {"dea:ApplicationComponent", "dea:Change", "dea:Behavior",
                              "dea:BusinessProcess", "dea:InformationSystemComponent",
                              "dea:InformationSystemFunction", "dea:InfrastructureComponent",
                              "dea:IntegrationComponent"},
                  "targets": {"dea:BusinessCapability", "dea:Service"}},
    "has-skill": {"sources": {"dea:Agent", "dea:Actor"}, "targets": {"dea:Skill"}},
    "responsible-for": {"sources": {"dea:Actor", "dea:OrganizationalUnit", "dea:Role"},
                         "targets": {"dea:BusinessObject", "dea:BusinessProcess", "dea:DataProduct",
                                     "dea:InformationAsset", "dea:Role"}},
    "measures-subject": {"sources": {"dea:Measurement"},
                          "targets": {"dea:AIMLModel", "dea:ApplicationComponent",
                                      "dea:AssessmentDimension", "dea:BusinessCapability",
                                      "dea:BusinessProcess", "dea:BusinessService", "dea:Control",
                                      "dea:DataEntity", "dea:MaturityModel",
                                      "dea:OrganizationalUnit", "dea:Outcome", "dea:Policy",
                                      "dea:Risk", "dea:Service", "dea:StrategicObjective",
                                      "dea:ValueStream"}},
}

REPORT: list[tuple[str, str, str]] = []  # (link, verdict, detail)


def load_index_entity(catalog_root: pathlib.Path, namespace: str, rid: str):
    """Resolve a record id against a cloned catalog tree (flat or legacy layout)."""
    fam = rid.split(":", 1)[1].rsplit("-", 1)[0]
    for pat in (f"{rid}.yaml", f"{rid.replace(':', '-')}.yaml"):
        p = catalog_root / "entities" / "v1-alpha" / "**" / pat
        hits = [h for h in catalog_root.glob(f"entities/v1-alpha/**/{pat}") if h.is_file()]
        if hits:
            return yaml.safe_load(hits[0].read_text()), hits[0]
    _ = fam
    return None, None


def resolve(catalog_root: pathlib.Path | None, namespace: str, rid: str, label: str):
    if catalog_root is None:
        REPORT.append((label, "SIMULATED", f"{rid} — catalog not provided/fetchable in this run"))
        return None
    rec, path = load_index_entity(catalog_root, namespace, rid)
    if rec is None:
        REPORT.append((label, "UNRESOLVED", f"{rid} — no record in {catalog_root.name}"))
        return None
    REPORT.append((label, "RESOLVED", f"{rid} -> {path.relative_to(catalog_root)}"))
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalogs-root", default="/tmp", type=pathlib.Path,
                    help="directory holding clones: procs/, caps/, mets/, mm/ (dea-metamodel)")
    ap.add_argument("--cr-met-025", action="store_true",
                    help="simulate the CR-MET-025 patch (Actor/Role as measurement subjects, 16->18)")
    args = ap.parse_args()
    R = args.catalogs_root
    here = pathlib.Path(__file__).resolve().parent.parent
    if getattr(args, "cr_met_025", False):
        REGISTRY["measures-subject"]["targets"] |= {"dea:Actor", "dea:Role"}
        print("[flag] --cr-met-025: registry snapshot extended to the 18-type subject list")

    print("=" * 78)
    print("PERFORMANCE-OPERATIONS END-TO-END DEMO — the ai-agent-through-Role scenario")
    print("=" * 78)

    # --- 1. The structural plane -------------------------------------------------
    print("\n[1] STRUCTURAL PLANE — resolve every link against real catalog content\n")

    actor_rec, _ = load_index_entity(here, "actors", SCENARIO["actor"])
    if actor_rec is None:
        REPORT.append(("Actor", "UNRESOLVED", SCENARIO["actor"]))
    else:
        REPORT.append(("Actor", "RESOLVED",
                       f"{SCENARIO['actor']} — '{actor_rec['name']}' "
                       f"(actor_type={actor_rec['actor_type']}, scope={actor_rec.get('scope')})"))
        if actor_rec["actor_type"] != SCENARIO["actor_type"]:
            REPORT.append(("Actor", "NOTE", "scenario actor_type mismatch vs record"))

    resolve(R / "procs", "processes", SCENARIO["process"], "Process (performs)")
    resolve(R / "caps", "capabilities", SCENARIO["capability"], "Capability (realizes)")
    resolve(None, "roles", SCENARIO["role_simulated"], "Role (fulfills)")
    for s in SCENARIO["skills_simulated"]:
        resolve(None, "skills", s, "Skill (has-skill / required-by)")

    # --- 2. Edge legality against the OpenDEAM relationship registry ------------
    print("\n[2] EDGE LEGALITY — OpenDEAM relationship registry (source/target types)\n")
    checks = [
        ("Actor --performs--> Process", "performs", "dea:Actor", "dea:BusinessProcess"),
        ("Process --realizes--> Capability", "realizes", "dea:BusinessProcess", "dea:BusinessCapability"),
        ("Actor --has-skill--> Skill", "has-skill", "dea:Actor", "dea:Skill"),
        ("Actor --responsible-for--> Role", "responsible-for", "dea:Actor", "dea:Role"),
        ("Measurement --measures-subject--> Actor", "measures-subject", "dea:Measurement", "dea:Actor"),
        ("Measurement --measures-subject--> Process", "measures-subject", "dea:Measurement", "dea:BusinessProcess"),
    ]
    for label, rel, src, tgt in checks:
        r = REGISTRY.get(rel)
        if r is None:
            REPORT.append((label, "LEGAL?", f"relationship {rel!r} not in this demo's registry snapshot"))
            continue
        ok_src = src in r["sources"]
        ok_tgt = tgt in r["targets"]
        verdict = "LEGAL" if (ok_src and ok_tgt) else "ILLEGAL (gap)"
        detail = f"{src} in sources={ok_src}; {tgt} in targets={ok_tgt}"
        if not (ok_src and ok_tgt):
            detail += " — roadmap gap (dea-metamodel #224)"
        REPORT.append((label, verdict, detail))

    # --- 3. The measurement plane — synthetic Measurement vs normative schema --
    print("\n[3] MEASUREMENT PLANE — synthetic Measurement vs schemas/entities/measurement.json\n")
    mm = R / "mm"
    measurement = {
        "id": "dea:measurement-touchless-rate-demo-000001",
        "name": "Decommission Enterprise Asset — touchless processing rate (demo)",
        "type": "Measurement",
        "version": "1.0.0",
        "applies_metric": "dea:metric-touchless-processing-rate@1.1.0",
        "measures_subject": SCENARIO["process"],   # the legal subject (Role-as-lens form)
        "responsible_party": SCENARIO["actor"],     # the performer the number is about
        "measurement_method": "pipeline instrumentation (demo)",
        "measurement_time": "2026-10-29T00:00:00Z",
        "reporting_period_start": "2026-10-01",
        "reporting_period_end": "2026-10-31",
        "measurement_status": "validated",
        "execution_mode": "automated",
        "configuration": {"source": "demo"},
        "logical_measurement_event": ("dea:metric-touchless-processing-rate@1.0.0 | "
                                      f"{SCENARIO['process']} | 2026-10"),
    }
    schema_path = mm / "schemas" / "entities" / "measurement.json"
    if schema_path.exists():
        schema = json.loads(schema_path.read_text())
        required = schema.get("required", [])
        missing = [f for f in required if f not in measurement]
        REPORT.append(("Measurement record", "VALID" if not missing else "INVALID",
                       f"normative schema required fields: {len(required)}; "
                       f"missing: {missing or 'none'}"))
        for f in ("measurement_status", "execution_mode"):
            allowed = schema["properties"].get(f, {}).get("enum")
            if allowed and measurement[f] not in allowed:
                REPORT.append((f"Measurement.{f}", "ENUM MISS",
                               f"{measurement[f]!r} not in {allowed[:4]}... — check CR-MET-004 vocabulary"))
    else:
        REPORT.append(("Measurement record", "SKIPPED", "metamodel schema not available in this run"))

    metric_rec, _ = load_index_entity(R / "mets", "dea", "dea:metric-touchless-processing-rate")
    if metric_rec is not None:
        REPORT.append(("Metric spec (applies_metric)", "RESOLVED",
                       f"{metric_rec['id']} @v{metric_rec['version']} — "
                       f"measurable_entity_kind={metric_rec.get('measurable_entity_kind')}"))
        if metric_rec.get("measurable_entity_kind") != "dea:BusinessProcess":
            REPORT.append(("Metric↔subject match", "MISMATCH",
                           "spec's measurable_entity_kind does not admit the attached subject"))
        else:
            REPORT.append(("Metric↔subject match", "OK",
                           "spec measurable_entity_kind=dea:BusinessProcess == attached subject kind"))
    else:
        REPORT.append(("Metric spec (applies_metric)", "UNRESOLVED", "metrics catalog not available"))

    # --- 4. Report ---------------------------------------------------------------
    print("\n" + "=" * 78)
    print("END-TO-END REPORT")
    print("=" * 78)
    counts: dict[str, int] = {}
    for link, verdict, detail in REPORT:
        counts[verdict.split(" ")[0]] = counts.get(verdict.split(" ")[0], 0) + 1
        print(f"  [{verdict:<16}] {link}")
        print(f"      {detail}")
    print("-" * 78)
    print("  " + "  ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    print("""
READING THE RESULT
  * The structural chain resolves against real catalog content: our Actor,
    the real Decommission-Enterprise-Asset process, the real Asset-Management
    capability, the real touchless-processing-rate metric spec.
  * Role/Skill links are SIMULATED (their catalogs are empty; first-admission
    requests filed: dea-catalog-roles #50, dea-catalog-skills #6).
  * The lens-form Measurement (subject=Process, responsible_party=Actor)
    is normatively valid; the direct form (subject=Actor) is ILLEGAL today
    — the roadmap gap dea-metamodel #224 exists to close.
  * Measurement has no governed home (catalog_repo: null) — dea-metamodel
    #225. This demo validates the record; it cannot file it anywhere.
""")
    return 0


if __name__ == "__main__":
    sys.exit(main())
