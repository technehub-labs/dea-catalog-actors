# CR-ACT-09: OpenDEAM v0.2.1 → v0.3.0 Pointer Pin (Additive Regeneration, ADR-0003 Alignment)

| Field | Value |
|-------|-------|
| **CR** | CR-ACT-09 |
| **Title** | OpenDEAM v0.2.1 → v0.3.0 Pointer Pin (Additive Regeneration, ADR-0003 Alignment) |
| **Status** | Proposed (this PR) |
| **Layer** | L3 (Actors Catalog) |
| **Owner** | Emmanuel A. Otchere |
| **Date** | 2026-10-29 |
| **Depends on** | none (allocation-stable regeneration) |
| **Companion to** | ADR-0003 (roles/skills wave; the pointer pin the roles and skills catalogs already carry) |

## 1. Purpose

This catalog pinned OpenDEAM v0.2.1 (ADR-0002) while the Role and Skill
catalogs — the entities our relational model (docs/relations.md) connects
Actor to — pin v0.3.0 (ADR-0003). `docs/relations.md` documents this pin
difference as a version note. This CR regenerates the pointer to v0.3.0,
closing the gap with the L3 sibling set.

## 2. Allocation stability (why this is additive, not structural)

Actor's allocation is unchanged across v0.2.1 → v0.3.0 (verified against
both tagged root models): `dea:entity-actor`, alias `AC`, layer `L3`,
building block `L3-work-organization`, status `scaffold`, catalog repo
`dea-catalog-actors`, same entity description. (Stability extends beyond:
the allocation is identical through the current v0.9.3 model — noted here
as forward-observation only; no version beyond v0.3.0 is pinned, per the
org pattern of pinning the ADR wave each catalog's regeneration belongs
to: blueprints/tenets/concepts → v0.4.0/ADR-0004; roles/skills →
v0.3.0/ADR-0003.)

Per the pointer header: additive changes are a PR + patch bump; the
allocation is untouched, so this is an additive pin regeneration.

## 3. Changes

1. `metamodel-pointer.yaml`: `metamodel.version: v0.2.1` → `v0.3.0`;
   top-level `metamodel_version: "^0.2.1"` → `"^0.3.0"`; generation
   provenance headers updated to ADR-0003. All other fields unchanged
   (id, entity id, alias, layer, building block, viewer, catalog block).
2. `.github/workflows/validate-allocation.yml`: the reusable-workflow pin
   moves `@v0.2.1` → `@v0.3.0` and `model_ref: v0.2.1` → `v0.3.0` (the
   shape the roles catalog uses for the same pin).
3. `CATALOG.yaml` regenerated: `metamodel_version: ^0.3.0`.
4. `docs/relations.md` version note updated: the v0.2.1-vs-v0.3.0
   difference this CR closes is marked resolved; the pointer is now
   aligned with the roles/skills sibling set.

## 4. Acceptance criteria (all verified locally)

- AC-01 `dea-architecture-framework@v0.3.0` `validate_consumer.py`
  against the v0.3.0 `opendeam-model.yaml` → exit 0 ("Consumer Actor
  consistent with OpenDEAM v0.3.0").
- AC-02 `metamodel-pointer.yaml` contains no `v0.2.1` reference; the
  allocation block values are byte-identical to the v0.3.0 model's Actor
  entry.
- AC-03 `regenerate_catalog.py --check` exit 0; `CATALOG.yaml` carries
  `metamodel_version: ^0.3.0`; index unchanged otherwise (9 canonical
  entities, 0 open CRs before this carrier).
- AC-04 All standing gates unchanged and green (authorship, entity
  system, id system, index, CST 16/16, pytest 58).
- AC-05 CI's allocation pin runs against v0.3.0 (workflow + model_ref
  both moved; matches the roles catalog's validate-allocation shape).
