# CR-ACT-11: OpenDEAM v0.9.3 → v0.9.4 Consumer Pin Advancement

| Field | Value |
|---|---|
| **CR** | CR-ACT-11 |
| **Title** | OpenDEAM v0.9.3 → v0.9.4 Consumer Pin Advancement |
| **Status** | Merged (PR #27) |
| **Layer** | L3 (Actors Catalog) |
| **Owner** | Emmanuel A. Otchere |
| **Author** | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| **Date** | 2026-12-24 |
| **Depends on** | OpenDEAM v0.9.4 approved release; CR-ACT-09 (prior consumer pin governance) |
| **Scope** | Consumer release-pin alignment; Actor allocation unchanged |

## 1. Purpose

The Actors catalogue currently pins OpenDEAM v0.9.3. The authoritative OpenDEAM release authority now declares v0.9.4 as the approved release. The allocation validator therefore correctly rejects the stale consumer pin unless a governed exception is supplied.

This CR proposes advancing the Actors consumer pin to v0.9.4. It does not introduce a pin exception: the consumer will be aligned to the current approved release rather than retain an older release indefinitely.

## 2. Allocation qualification

The Actor allocation in OpenDEAM v0.9.4 is unchanged from the existing consumer declaration:

- Entity: `dea:entity-actor`
- Alias: `AC`
- Display name: `Actor`
- Layer: `L3`
- Building block: `L3-work-organization`
- Status: `scaffold`
- Catalogue repository: `dea-catalog-actors`
- Description: performer of enterprise processes (human, team, system, or AI agent)

The v0.9.4 root model was inspected directly. These allocation fields match the existing Actors pointer. No entity identity, allocation, lifecycle, relationship, or catalogue content change is proposed.

## 3. Changes

1. Advance `metamodel-pointer.yaml` provenance header and `metamodel.version` from `v0.9.3` to `v0.9.4`; preserve all allocation fields.
2. Advance `.github/workflows/validate-allocation.yml` `model_ref` from `v0.9.3` to `v0.9.4`.
3. Preserve `CATALOG.yaml`'s `metamodel_version: ^0.3.0`; this is the Core metamodel compatibility range, not the OpenDEAM release pin.
4. Register this CR and update the generated open-CR count.

## 4. Acceptance criteria

- AC-01 The approved release authority reports OpenDEAM v0.9.4.
- AC-02 The v0.9.4 Actor allocation matches the existing pointer's entity ID, alias, layer, building block, status, repository and description.
- AC-03 Pointer and workflow both pin v0.9.4.
- AC-04 The allocation validator passes against the approved v0.9.4 release without a pin exception.
- AC-05 Catalogue conformance, projection, authorship, entity-system and general validation checks remain green.
- AC-06 No Actor records, IDs, lifecycle states, relationships or consumer references are changed.

## 5. Explicit non-goals

- No allocation or metamodel entity change.
- No change to `CATALOG.yaml`'s Core metamodel compatibility range.
- No pin exception, expiry waiver or stale-release exemption.
- No entity record or consumer-reference migration.
