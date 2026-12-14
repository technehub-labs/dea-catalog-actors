# CR-ACT-10: OpenDEAM Allocation Projection Receiver

| Field | Value |
|-------|-------|
| **CR** | CR-ACT-10 |
| **Title** | OpenDEAM Allocation Projection Receiver |
| **Status** | Proposed |
| **Layer** | L3 (Actors Catalog) |
| **Owner** | Emmanuel A. Otchere |
| **Date** | 2026-12-14 |
| **Depends on** | CR-ACT-09 (existing OpenDEAM allocation pointer and validator contract) |

## 1. Objective

Prepare Actors as a registered consumer of published OpenDEAM allocation events. The receiver must produce a governed, reviewable pull request for the generated allocation pointer without writing directly to the default branch.

## 2. Event and source verification

The receiver accepts only the `opendeam-allocation-projection` repository-dispatch event. It verifies the receiving repository identity, exact root-model source commit, root-model version and tag, the event entity set against the root-model allocation, and the deterministic SHA-256 event identity. Invalid, stale, incomplete or misdirected events fail closed.

## 3. Projection and change boundary

The receiver checks out the exact root-model commit supplied by the event and invokes the canonical `scripts/project_catalogue_allocation.py` implementation from that checkout. It does not duplicate the projection algorithm.

The generated pull request is restricted to `metamodel-pointer.yaml`. It does not modify `CATALOG.yaml`, catalogue records, catalogue-owned status, or the OpenDEA metamodel release metadata.

## 4. Versioning

The event's OpenDEAM root-model version is an allocation-source pin. It is distinct from the OpenDEA metamodel release recorded in catalogue metadata. The receiver installation does not advance the existing allocation validator pin; that is a separate conformance step after the generated pointer has been reviewed and merged.

## 5. Idempotency and retry

Processing is serialized by event ID. The deterministic event identity and generated branch make replay observable and repeatable. Once the pointer reflects the event, a replay must produce no content change.

## 6. Validation

The projection contract tests cover a valid Actors event and reject wrong event types, repository targets, model versions, model refs, source commit SHAs, entity sets and event IDs. The workflow runs independently on pushes and pull requests.

## 7. Out of scope

- No direct mutation of the default branch by the receiver.
- No changes to `CATALOG.yaml` or Actor records.
- No change to OpenDEA metamodel release metadata.
- No change to Actor–Role semantics.
