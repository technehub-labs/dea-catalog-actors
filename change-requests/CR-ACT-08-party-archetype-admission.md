# CR-ACT-08: Generic Party Archetype Admission (Value-Stream Served-Party References)

| Field | Value |
|-------|-------|
| **CR** | CR-ACT-08 |
| **Title** | Generic Party Archetype Admission (Value-Stream Served-Party References) |
| **Status** | Proposed (this PR) |
| **Layer** | L3 (Actors Catalog) |
| **Owner** | Emmanuel A. Otchere |
| **Date** | 2026-10-29 |
| **Depends on** | CR-ACT-07 (first admission; the pipeline this tranche reuses) |
| **Requested by** | Issue #9 (`technehub-labs/dea-catalog-value-streams`, CR-VS-09 dependency-gated) |
| **Resolves** | Issue #9 |

## 1. Purpose and demand

CR-ACT-07 proved the Phase-2 pipeline end-to-end with three internal seed
records. Issue #9 (raised from the value-stream catalog) requests the next
admission tranche: the **generic party archetypes** that
`dea-catalog-value-streams` needs as referential served-party
(`customer_ref`) and stage-actor (`actor_refs`) references. That catalog has
deliberately left those slots unpopulated since CR-VS-03 because these
records did not exist; fabricating references would violate its
reference-resolution contract. CR-VS-09 is drafted ready-to-execute and is
dependency-gated on exactly this admission.

## 2. Boundary resolution (the Actor/Stakeholder question)

Four of the six requested parties (customer, supplier, market-segment,
governance-stakeholder) have an external or affected-party aspect, which
naively reads as Stakeholder territory per the catalog boundary
(docs/relations.md: "Actor performs processes; Stakeholder is
external/affected by them").

**Resolution:** they are admitted as **Actors in their capacity as
served-party / stage-party participants within the value streams**. A party
that places orders, receives goods, or supplies services is participating in
the performance of the stream, not merely affected by it — the same
person/party can be Actor of one process and Stakeholder of another, which
is the boundary's own stated rule. The external-party *aspect* remains the
Stakeholders catalog's concern once that catalog populates; each record
carries an explicit `metadata.boundary_note` recording this, and the schema's
`links.stakeholder_ref` slot is reserved for the future cross-link (not
populated now — the Stakeholders catalog has no records to reference, and an
unresolvable reference would violate the reference-resolution contract both
catalogs enforce).

## 3. Records admitted (6)

| id | name | actor_type | scope | Dominant value-stream consumers |
|---|---|---|---|---|
| `actors:actor-customer-dsay5c` | Customer | human | ecosystem | Order to Cash, Issue to Resolve, Contract to Renewal, Return to Credit |
| `actors:actor-supplier-w3p9p8` | Supplier | team | ecosystem | Procure to Pay |
| `actors:actor-employee-mxc2nv` | Employee | human | enterprise | Hire to Retire |
| `actors:actor-internal-asset-custodian-z7xx8v` | Internal Asset Custodian | human | enterprise | Acquire to Retire |
| `actors:actor-market-segment-qzpgu2` | Market Segment | team | ecosystem | Concept to Launch |
| `actors:actor-governance-stakeholder-yxf6cd` | Governance Stakeholder | team | enterprise | Plan to Forecast, Record to Report |

Naming follows the issue's requested slugs verbatim (CR-VS-09 §3 records
that the value-stream side consumes whatever ids are admitted). `actor_type`
records the **dominant instantiation** of each archetype: individual-person
parties (customer, employee, custodian) as `human`; organization/collective
parties (supplier, market-segment, governance bodies) as `team` — a group
acting as a unit for stream purposes. Each record carries
`metadata.party_archetype` for the consumer-side mapping and the CR-ACT-07
envelope shape (flat `audit.author:`, `lifecycle_status: active`, content
hash6 at admission, per-record README per IDM-007).

## 4. Method

The six archetypes are admitted directly as canonical seeds rather than
through the candidate pipeline: the demand is referential (consuming
catalogs need stable ids, not research artifacts), the archetypes are
generic party classes rather than evidence-bearing enterprise specifics, and
issue #9's own text accepts "whatever ids you admit" with granularity
deferred. Evidence-based admissions of enterprise-specific parties (named
customer segments, actual supplier categories) remain future CR territory.

## 5. Acceptance criteria (all verified locally)

- AC-01 All 6 records validate against `schemas/entity.schema.json`.
- AC-02 `check_id_system.py --strict` → CONFORMANT, 9 records, 0 findings
  (IDM-001..007 pass; no unresolved `actors:` references introduced).
- AC-03 `check_entity_system.py` → CONFORMANT; `check_authorship.py --strict`
  → CONFORMANT (audit.author coverage live on all 9 records).
- AC-04 `regenerate_catalog.py --check` exit 0; `CATALOG.yaml` shows 9
  entities, all `state: canonical`.
- AC-05 `check_catalog_index.py --strict` exit 0.
- AC-06 CST suite (`dea-metaframework@v2.6.0`) 16/16; `pytest tests/ -q` passes.
- AC-07 Every requested archetype from issue #9 resolves to an admitted id
  (customer, supplier, employee, internal-asset-custodian, market-segment,
  governance-stakeholder).
