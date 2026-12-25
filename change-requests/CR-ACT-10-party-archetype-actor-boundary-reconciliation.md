# CR-ACT-10: Party Archetype and Actor Boundary Reconciliation

| Field | Value |
|---|---|
| **CR** | CR-ACT-10 |
| **Title** | Party Archetype and Actor Boundary Reconciliation |
| **Status** | Proposed |
| **Layer** | L3 (Actors Catalog) |
| **Owner** | Emmanuel A. Otchere |
| **Author** | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| **Date** | 2026-12-24 |
| **Depends on** | CR-MET-026 (interim decisions D1-D7 accepted in dea-metamodel PR #233); CR-MET-028 (Party identity anchor contract; Proposed); CR-MET-025 (Actor–Role fulfilment; Implemented); CR-ACT-11 (OpenDEAM v0.9.4 consumer pin; merged in PR #27) |
| **Companion / consumer dependency** | `dea-catalog-value-streams` CR-VS-09 (Merged, PR #25) |
| **Scope** | Semantic reconciliation proposal only; no catalogue-record or consumer-reference migration |

## 1. Purpose

CR-ACT-08 admitted six generic party archetypes as canonical Actor records to satisfy served-party and anticipated stage-actor reference demand from `dea-catalog-value-streams`. Its boundary resolution treated a party's participation as a served party as sufficient grounds for Actor classification.

That decision conflates distinct semantic questions:

- **Identity:** which person, organization, collective or other party is the subject?
- **Agency:** which entity performs work in a defined operational context?
- **Responsibility:** which Role defines the responsibilities being fulfilled?
- **Participation:** which party is served by a value stream, and which Actor performs a value stage?
- **Stakeholder perspective:** which party is affected by, has an interest in, or engages with enterprise activity?

The normative Actor definition is a performer concept. A party does not become an Actor merely because a value stream serves it. A party may also act as an Actor where it actually performs work in a defined context, but that is a separate, evidenced assertion.

CR-MET-026 D1-D7 are now accepted as the interim semantic baseline (dea-metamodel PR #233). The identity-anchor implementation remains unresolved and is governed by proposed CR-MET-028. Neither acceptance creates a canonical `dea:Party` entity nor authorizes record migration. This CR continues to define the Actors-side reconciliation path without anticipating unapproved identity or reference contracts.

## 2. Current repository and consumer evidence

### 2.1 CR-ACT-08 admissions

CR-ACT-08 admitted these six records as canonical, active Actor records:

| Archetype | Current Actor ID | Current classification in CR-ACT-08 |
|---|---|---|
| Customer | `actors:actor-customer-dsay5c` | `human`, `ecosystem` |
| Supplier | `actors:actor-supplier-w3p9p8` | `team`, `ecosystem` |
| Employee | `actors:actor-employee-mxc2nv` | `human`, `enterprise` |
| Internal Asset Custodian | `actors:actor-internal-asset-custodian-z7xx8v` | `human`, `enterprise` |
| Market Segment | `actors:actor-market-segment-qzpgu2` | `team`, `ecosystem` |
| Governance Stakeholder | `actors:actor-governance-stakeholder-yxf6cd` | `team`, `enterprise` |

The records remain in the canonical Actor catalogue. Their current descriptions and boundary notes encode served-party or oversight meanings as well as performer language. This is the semantic ambiguity addressed by this proposal.

### 2.2 CR-VS-09 is already executed

The consumer-side dependency is not pending. `dea-catalog-value-streams` CR-VS-09 was executed in PR #25 and merged at `68696b7e934a200222915db688bb31e70d6e2074` on 2026-12-24. Its post-merge qualification passed.

CR-VS-09 populated exactly ten `customer_ref` mappings across the ten named streams:

| Value stream | Existing served-party reference |
|---|---|
| Order to Cash | `actors:actor-customer-dsay5c` |
| Issue to Resolve | `actors:actor-customer-dsay5c` |
| Contract to Renewal | `actors:actor-customer-dsay5c` |
| Return to Credit | `actors:actor-customer-dsay5c` |
| Procure to Pay | `actors:actor-supplier-w3p9p8` |
| Hire to Retire | `actors:actor-employee-mxc2nv` |
| Acquire to Retire | `actors:actor-internal-asset-custodian-z7xx8v` |
| Concept to Launch | `actors:actor-market-segment-qzpgu2` |
| Plan to Forecast | `actors:actor-governance-stakeholder-yxf6cd` |
| Record to Report | `actors:actor-governance-stakeholder-yxf6cd` |

The consumer catalogue vendors the complete nine-ID Actor snapshot. All ten mappings resolve and the exact-set acceptance gate passed. No `actor_refs` were populated. CR-VS-09 explicitly states that stage actors must be operating performers and must not be inferred from served-party references.

**This CR does not invalidate those references, alter their values, or treat the successful referential-integrity checks as proof that the target type is semantically correct.** Referential resolution and semantic classification are separate conformance concerns.

## 3. Proposed archetype dispositions

The following are proposed semantic dispositions for review. They are not immediate record-state changes and do not establish a new canonical identity entity.

| Current archetype | Proposed semantic disposition | Actor catalogue implication |
|---|---|---|
| Customer | A served-party identity. A customer may also perform work in a particular context, but customer status alone does not establish that agency. | Do not treat the generic Customer archetype as an operating Actor by default. Preserve the current ID as a compatibility reference until a governed replacement contract exists. |
| Supplier | An external trading party / ecosystem participant. A supplier organization or its personnel may perform work in a defined value-stage context, but supplier status alone does not establish Actor identity. | Do not use the generic Supplier served-party archetype as a stage Actor by default. Preserve the current ID and consumer mapping pending the identity and external-participant contracts. |
| Employee | An employment-related person/party subject. An individual employee may separately be an Actor when performing enterprise work. | Separate the employee identity/served-party meaning from any contextual performer Actor. Retain the current record provisionally; do not infer a person-to-Actor identity equivalence. |
| Internal Asset Custodian | A stewardship responsibility or function may be Role-like; the human or team performing asset work is the Actor. The current generic label does not identify a particular performer. | Do not equate the generic custodian archetype with a human Actor or automatically convert it to Role. Determine the responsibility definition and actual performer separately. |
| Market Segment | A market classification or collective served-market concept, not necessarily an identifiable party and not a performer merely because it is served by a value stream. | Do not classify a market segment as an Actor by default. Its appropriate domain model and reference contract require separate determination. |
| Governance Stakeholder | A stakeholder perspective or governance-interest subject. A governance body or individual may separately act as an Actor when it performs an oversight process. | Keep stakeholder identity/perspective distinct from any contextual governance performer. Do not infer Actor status from oversight interest. |

The same real-world person or organization may be represented in more than one semantic capacity where the model records distinct, justified facts. Such co-reference must not be implemented by assuming that two catalogue identifiers are interchangeable.

## 4. Normative boundaries to preserve

1. **Actor remains a performer concept.** Actor records identify who or what performs work. Served-party status, customer status, supplier status, stakeholder interest, employment status or market classification does not independently establish performance.
2. **Party identity remains unresolved at the implementation level.** CR-MET-026 D1-D7 are accepted; CR-MET-028 remains Proposed. This CR does not introduce `dea:Party`, Person, or a new identity anchor in the Actors catalogue.
3. **Stakeholder remains distinct from Actor.** A party may be both in different capacities, but the stakeholder perspective is not itself a performer assertion.
4. **Ecosystem participation remains distinct from internal Actor agency.** An external party's value exchange does not automatically make it an internal operating Actor.
5. **Role remains distinct from Actor.** Under implemented CR-MET-025, Actor fulfils Role through temporal, provenance-required `dea:fulfills`. A responsibility description such as Internal Asset Custodian is not proof of an Actor–Role fulfilment assertion.
6. **Served-party and stage-actor references remain distinct.** CR-VS-09's `customer_ref` is a served-party reference; `actor_refs` are reserved for operating Actors evidenced at the relevant stage.
7. **No reverse catalogue links.** Consumer references remain one-way and embedded in the consuming artefact. No Actor catalogue back-reference to value streams is introduced.

## 5. Proposed reconciliation approach

This CR proposes the following controlled sequence:

### 5.1 Retain the current records and references during the decision phase

- Keep all six records and their current IDs unchanged.
- Keep the ten CR-VS-09 `customer_ref` values unchanged.
- Keep the vendored nine-ID Actor snapshot and its source provenance unchanged.
- Do not change record versions, lifecycle states, directory names, filenames or catalogue IDs as part of this proposal.
- Do not populate stage-level `actor_refs` from any of the six served-party mappings.

This is a compatibility hold, not a finding that all six records are normatively valid Actor archetypes.

### 5.2 Resolve the identity and reference contracts before implementation

The following decisions must be approved before data migration:

- the canonical identity anchor and its relationship to Actor, Stakeholder and EcosystemActor, under the CR-MET-028 identity-anchor and capacity-link contract;
- the typed target contract for a Value Stream's served party, including how the consumer resolves and validates that target;
- the representation of an external trading party and the distinction between a party's ecosystem participation and its performance of work;
- the separation of an employee/person subject from a contextual Actor;
- the treatment of responsibility-bearing concepts such as Internal Asset Custodian, including whether a Role definition is warranted;
- the domain ownership and representation of Market Segment;
- the distinction between a governance stakeholder and the Actor that performs a governance process;
- stable-ID, alias, deprecation, provenance and temporal rules for any eventual transition.

### 5.3 Execute through coordinated, independently governed changes

After the identity contract is approved:

1. A metamodel CR/ADR must establish any required canonical entities, relationships, endpoint constraints and identity semantics.
2. An Actors catalogue CR must implement only the Actor-side changes authorized by that contract, with explicit record-by-record dispositions.
3. A Value Streams catalogue CR must update the served-party reference contract and consumer validation, then migrate the ten existing mappings under an approved mapping table.
4. Any Stakeholders, EcosystemActor or other domain catalogue changes must be governed by their respective owning repositories.
5. Cross-catalogue qualification must prove both semantic target validity and referential integrity, including the offline snapshot and source/version provenance.
6. Existing IDs and consumer references must remain resolvable through the approved transition; no silent rename, deletion, or reinterpretation is permitted.

The Actor and Value Streams implementation changes must not be merged independently if doing so would leave the consumer contract invalid or semantically misleading.

## 6. Explicit non-goals

- No edits to the six canonical Actor records.
- No Actor retirement, deprecation, renaming, splitting or ID replacement.
- No changes to the ten existing `customer_ref` values.
- No change to the Value Stream schema, CR-VS-09, or the vendored Actors ID snapshot.
- No new `actor_refs` population.
- No new Party, Person, Organization identity, Stakeholder or EcosystemActor entity or relationship.
- No automatic conversion of Internal Asset Custodian to Role.
- No assumptions that a served party is a stage performer.
- No reverse references or catalogue back-links.
- No migration based solely on the fact that the current references resolve.

## 7. Acceptance criteria for this proposal

- AC-01 The six CR-ACT-08 records and their exact identifiers are inventoried.
- AC-02 The ten CR-VS-09 served-party mappings and their consumer scope are recorded accurately.
- AC-03 The distinction between referential integrity and semantic target validity is explicit.
- AC-04 Each of the six archetypes has a proposed disposition and an identified unresolved decision.
- AC-05 Existing canonical records, IDs, lifecycle states, versions and consumer references remain unchanged.
- AC-06 No stage-level `actor_refs` are inferred from `customer_ref`.
- AC-07 CR-MET-026's accepted D1-D7 baseline is preserved; implementation and migration remain gated by approval of CR-MET-028 and the served-party reference contract.
- AC-08 The follow-on implementation is dependency-gated on approved identity and reference contracts and coordinated consumer changes.

## 8. Decision requested

Approve this reconciliation approach as the governing direction for resolving CR-ACT-08's semantic boundary, while retaining the existing records and CR-VS-09 mappings unchanged until the identity anchor and served-party reference contract are approved.

Approval of this proposal does not authorize implementation or migration. Those changes require subsequent, explicitly scoped CRs and cross-catalogue qualification.
