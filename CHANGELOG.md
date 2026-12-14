# Changelog

All notable changes to the Actors Catalog (dea-catalog-actors) are documented here. Format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this
repository is governed by change requests (`change-requests/`).

## [Unreleased]

### examples: performance-operations end-to-end demo (`examples/performance-chain-demo.py`)

Executable worked example of `docs/performance-operations.md` §2: the ai-agent-through-Role scenario run against real catalog content. Resolves the chain link-by-link (our `Internal Asset Custodian` actor; the real `Decommission Enterprise Asset` process; the real `Asset Management` capability; the real `touchless-processing-rate` metric spec at its actual version pin `@1.1.0`), checks each edge against the OpenDEAM relationship registry (source/target type lists), and validates a synthetic Measurement against the normative schema (all 10 required fields present; `measurement_status` from the CR-MET-004 vocabulary). Result: 4 resolved, 5 legal edges, 1 valid Measurement, 3 simulated links (roles/skills catalogs empty — requests filed #50/#6), and exactly 1 illegal edge — Measurement→Actor, the proven `dea-metamodel` #224 gap. Two semantics corrections discovered while building it: Actor→Role fulfillment is typed as `dea:responsible-for` (RACI 'R', supersedes 'fulfilled by'), not a 'fulfills' edge; and metric version pins must reference the catalog's actual spec version.


### docs: performance operations — the two-plane model (`docs/performance-operations.md`)

Operational extension of the relational model: the structural plane (Actor–Role–Skill–Process–Capability–Outcome) and the measurement plane (PerformanceMetric spec, Baseline/PerformanceTarget governance, Measurement runtime, Assessment) joined at a single subject node. Includes the worked instantiation for the ai-agent-through-Role scenario, the Role-as-lens rule under current normative semantics, the five capabilities that already make the semantics operational-grade (versioned spec/execution separation, three-point per-subject governance, `logical_measurement_event` temporal integrity, `responsible_party`, assessment-as-distinct-event), and the five-gap roadmap with the modeling/content/operations layering: Role/Actor as measurable subjects (`dea-metamodel` #224), the measurement-catalog binding (Measurement/Baseline/PerformanceTarget are `catalog_repo: null`), the Skill→Capability typed edge, the empty roles/skills catalogs, and the measurement pipeline. Documents that dashboard-grade falls out of the modeling gaps; operational-grade additionally needs the pipeline layer.


### CR status close: CR-ACT-09

Per the standing landing discipline (CR-ACT-03 §2.4): the carrier closes to `Merged` with landing evidence — merged as PR #13 (`b8592d8`). `CATALOG.yaml` regenerated: `open_change_requests` 1 → 0. The catalog is now metamodel-aligned with the roles/skills sibling set (OpenDEAM v0.3.0 / ADR-0003).


### CR-ACT-09: OpenDEAM v0.2.1 → v0.3.0 Pointer Pin (Additive Regeneration, ADR-0003 Alignment)

Closes the pin gap with the roles/skills sibling set documented in `docs/relations.md`. Actor's allocation is stable across v0.2.1 and v0.3.0 (L3 / L3-work-organization / scaffold; verified against both tagged root models, with stability observed through the current v0.9.3), so this is an additive regeneration per the pointer header: `metamodel-pointer.yaml` moves to v0.3.0 with ADR-0003 provenance; `validate-allocation.yml` pins the workflow and `model_ref` to v0.3.0 (roles-catalog shape); `CATALOG.yaml` regenerates with `metamodel_version: ^0.3.0`; the relations doc version note is marked resolved. Carrier: `change-requests/CR-ACT-09-opendeam-v0.3.0-pin.md`.


### docs: measurement stack section in `docs/relations.md`

Extends the Actor relational model with performance and metrics: the OpenDEAM measurement stack (`dea:PerformanceMetric` in `dea-catalog-metrics` — a design-time semantic spec and dimension entity; `dea:Measurement` — the runtime execution; `applies-metric` 1:1, `measures-subject` 1:1), the finding that **Actor is not a measurable subject** in the CR-MET-007 16-type list, and the mapping of actor-performance questions to the indirect paths through the first-order relations (process `kpis` via `performs`, capability metrics via `provides`, OU metrics via Role, value-stream metrics via party participation). Direct actor-level measurement is noted as requiring a `dea-metamodel` CR extending the subject list with `dea:Actor` (precedented by CR-MET-007's 7-to-16 extension); proposed upstream.

### CR status close: CR-ACT-08

Per the standing landing discipline (CR-ACT-03 §2.4): the carrier closes to `Merged` with landing evidence — merged as PR #11 (`5c5f951`, also closing issue #9; PR #10's relations doc landed as `68933c4` in the same window). `CATALOG.yaml` regenerated: `open_change_requests` 1 → 0. The catalog stands at 9 canonical records; the value-stream CR-VS-09 dependency gate is now satisfied on this side.


### CR-ACT-08: Generic Party Archetype Admission (Value-Stream Served-Party References)

Second admission tranche, resolving issue #9 (raised from `dea-catalog-value-streams`, whose CR-VS-09 is dependency-gated on it). Six generic party archetypes admitted as canonical seeds: `customer`, `supplier`, `employee`, `internal-asset-custodian`, `market-segment`, `governance-stakeholder` — the served-party (`customer_ref`) and stage-actor (`actor_refs`) references the value-stream catalog has deliberately left unpopulated since CR-VS-03. Boundary resolution recorded in the CR §2: the parties are admitted as Actors in their capacity as served-party/stage-party participants within the streams (the boundary's own rule — the same party can be Actor of one process and Stakeholder of another); the external-party aspect remains the Stakeholders catalog's concern, with `links.stakeholder_ref` reserved for the future cross-link. `actor_type` records the dominant instantiation (human for individual-person parties; team for organization/collective parties). All gates pass on 9 records: IDM-001..007 CONFORMANT, ES/AUT gates CONFORMANT, index shows 9 canonical entities, CST 16/16. Carrier: `change-requests/CR-ACT-08-party-archetype-admission.md`.

### CR-ACT-07: First Phase-2 Admission (Seed Actor Records, Actor Profile, Early-Exit Drop)

First content admission — the catalog's population phase begins. Three seed Actor records land at the flat layout (`human`: Example Enterprise Architect; `system`: Architecture CI Pipeline; `ai-agent`: Conformance Review Agent) with content-derived hash6 ids, per-record READMEs (IDM-007), and the schema-required envelope plus `lifecycle_status: active` (index-schema enum). The `Actor` envelope profile is registered in the entity-system registry (ES-002 was structurally unresolvable while `profiles: {}`), and `audit.author` is registered in the authorship registry per cardinal-rules R1 (records use the flat `audit.author:` key shape so the gate actually parses them). The `ci.yml` empty-tree early-exit is dropped; schema validation runs on every entry. The admission also exposed and fixed a regenerator bug the empty tree masked: `infer_state` probed `{id}.yaml` (ids contain `:`, never a legal filename), misclassifying canonical subtrees as `state: candidate` — the canonical filename is the id with `:` → `-` (IDM-005). All gates pass against real records for the first time: IDM-001..007 CONFORMANT (3 records), ES gate CONFORMANT, AUT gate CONFORMANT, index `state: canonical` x3, CST 16/16. Carrier: `change-requests/CR-ACT-07-first-admission-seed-actors.md`.
### CR status close: CR-ACT-03..06

Per the standing landing discipline (CR-ACT-03 §2.4): all four carriers close to `Merged` with landing evidence — merged as PR #7 (`a3708ba`). `CATALOG.yaml` regenerated: `open_change_requests` 4 → 0, and `repository` restored to the canonical `origin` URL form (`...dea-catalog-actors.git`) the CI regenerator step sets, which the first post-merge run flagged as drift (the local clone used the extensionless URL).

### CR-ACT-03..06: Recon 2026-10-28 defect-closure stack

Four CRs closing the defects found in the 2026-10-28 recon (same classes as the stakeholders repo's CR-CATALOG-STRUCT-08..11, landed 2026-10-27):

- **CR-ACT-03 (main-green).** `main` failed its own regenerator check. `metamodel-pointer.yaml` gains the top-level metadata block the regenerator reads; the regenerator's CR-status counter is fixed (status-token parser, both metadata shapes, CR-DEA-BC-38 closed set); landed CR statuses backfilled with PR evidence (ACT-01 → PR #5, ACT-02 → PR #6); missing index row added; `CATALOG.yaml` regenerated (`abbreviation: AC`, `metamodel_version: ^0.2.1`, `status: draft`). Consumer validation against OpenDEAM v0.2.1 re-verified exit 0.
- **CR-ACT-04 (authorship bypass).** The cardinal-rule gate was blind to table-format CR metadata (`| **Author** | ... |` — the shape of both landed CRs). `_extract_value` now extracts anchored table rows for `**...**` paths; a new AUT-002 presence rule fires when a CR exposes no authorship field at all; 5 regression tests added. The reproduced bypass (`Coder (for eaojnr)` in table format) now fires NON-CONFORMANT; the gate remains CONFORMANT on the live tree, now with all CR files actually covered.
- **CR-ACT-05 (gate honesty, wiring, id namespace, doc truth).** `validate-entity-system.yml` strict step no longer `continue-on-error` (it can actually block); the full pytest suite (58 tests) runs in `catalog-conformance.yml`; `entity-system-registry.yaml` identity flips to the org-wide form the repo's own IDM gate enforces (`actors:` prefix, hash6; `dea:` demoted to legacy) — the two id gates no longer demand mutually exclusive forms; doc truth sweep (CONTRIBUTING retitled for this repo, cardinal-rules processes glob corrected, entities README lists only gates/artifacts that exist, README aligned to the pointer and root model — Actor is L3 / `L3-work-organization` per OpenDEAM v0.2.1, not L1).
- **CR-ACT-06 (CI hygiene).** Pinned pip installs (`pyyaml==6.0.3`, `jsonschema==4.26.0`, `pytest==9.1.1`), metaframework CST checkout pinned `ref: v2.6.0`, `python-version: "3.12"` unified, `timeout-minutes` on all directly-defined jobs. Actions SHA-pinning deferred (BC-39 §8 precedent).

### CR-ACT-02: Entity System Stage 5-6 (Actors Slice)

ACT slice of the General Entity System institutionalisation (cross-repo cascade T7 of the umbrella programme). New `reconciliation/entity-system-registry.yaml` (per-repo; generic; no profiles; canonical pattern `^dea:actor-[a-z0-9-]+$`). New `scripts/check_entity_system.py` (5-rule umbrella gate; copied verbatim from `dea-catalog-processes`). New `tests/test_check_entity_system.py` (32 tests; 4 pilot-specific tests made generic for cross-repo portability; all pass). New `.github/workflows/validate-entity-system.yml` (CI). Live: gate vacuously CONFORMANT (0 entities in file_globs). D-004 clean. 118a/b/c authorship gates remain CONFORMANT.

### CR-ACT-01: Authorship Cardinal Rule (R1, R2) - Org-Wide Propagation Slice

User directive 2026-10-13: "no `Coder` / `Agent` / agent or tool names in any
authorship field of any published artifact". The CR-BP-118 cardinal rules (R1
and R2) are propagated to this repo. New blocking gate
`scripts/check_authorship.py` (CR-BP-118 / AUT-001..003), data-driven from
`reconciliation/authorship-fields.yaml` (allowlist
`{Emmanuel A. Otchere, TechNeHub Labs}`; denylist
`{Coder, Agent, Hermes, Claude, GPT, Cline, OpenAI, MiniMax, MiniMax-M3}`).
The repo's authorship-bearing field set is identical to the 118a baseline
(`**Owner**`, `**Author**` in `change-requests/CR-*.md`); no per-repo
extension is needed. CI wiring: new workflow
`.github/workflows/validate-authorship.yml` runs the gate in `--strict` mode
on every push and PR. 21/21 `test_check_authorship` pass. Carrier:
`change-requests/CR-ACT-01-authorship-cardinal-rule.md`.
