# Performance Operations — the Two-Plane Model

How an Actor's performance becomes operationally measurable in OpenDEAM:
the **structural plane** (who performs what, with which competencies,
realizing which capabilities) and the **measurement plane** (the governed
spec → baseline/target → runtime-measurement stack), joined at a single
**subject** node. This document extends `docs/relations.md` (first-order
relations; measurement stack) into the operational view.

Sources: OpenDEAM relationship registry (`dea-metamodel/metamodel/
dea-metamodel.yaml`), CR-MET-003/004/006/007 (measurement semantics,
lifecycle, baselines/targets, subject-list extension), CR-5 §4 (the
assessment profile), ADR-0002 D1 (dimension entities).

## 1. The two planes

```mermaid
flowchart TB
    subgraph REALIZATION["Structural plane (design-time, catalog content)"]
        SK[Skill SKL] -- "required-by" --> ROL[Role ROL]
        AC[Actor AC] -- "fulfills" --> ROL
        AC -- "has-skill" --> SK
        ROL -. "fulfilled within" .-> OU[OrganizationalUnit]
        AC -- "performs" --> P[BusinessProcess]
        P -- "realizes (capabilities_delivered)" --> CAP[BusinessCapability]
        CAP -- "contributes-to" --> OUT[Outcome]
        AC -- "provides" --> CAP
    end
    subgraph MEASURE["Measurement plane (spec - governance - runtime)"]
        M[PerformanceMetric MTR<br/>semantic spec] -- "applies-subject<br/>(design-time applicability)" --> S[Subject]
        B[Baseline BSL<br/>reference_value, applicable_period] -- "applies-subject" --> S
        T[PerformanceTarget PTG<br/>target_value, direction, effective_period,<br/>owner_ref, associated_objective_ref] -- "applies-subject" --> S
        X[Measurement<br/>runtime execution] -- "applies-metric (1:1, versioned)" --> M
        X -- "measures-subject (1:1)" --> S
        A[Assessment + AssessmentDimension<br/>maturity/competency evaluation] -- "assesses" --> S
    end
    S -.->|"the same subject node"| CAP
    S -.-> P
```

The critical semantic: **the subject is a single shared node**. Baseline,
PerformanceTarget, and Measurement all attach to it, so *where you attach
determines what you are managing*. Today the legal subject attachment
points are the CR-MET-007 16-type list (BusinessProcess,
BusinessCapability, OrganizationalUnit, ValueStream, …) — **not** Actor,
Role, or Skill (proposed upstream: `dea-metamodel` issue #224).

## 2. The worked instantiation

Scenario: an `ai-agent` Actor, interpreted through its Role, performing a
Process that realizes a Capability, given its Skills.

```yaml
# Structural plane (catalog content)
actor:       actors:actor-conformance-review-agent-svhhwu   # this catalog (CR-ACT-07)
role:        roles:role-<slug>-<hash6>                       # catalog empty — needs admission
skills:      skills:skill-<slug>-<hash6>                    # catalog empty — needs admission
process:     processes:process-<...>-<hash6>                # dea-catalog-business-processes
capability:  capabilities:capability-<slug>-<hash6>         # dea-catalog-business-capabilities
metric_spec: dea:metric-<slug>@1.0.0                        # dea-catalog-metrics, versioned pin

# Governance objects (metamodel entities; currently catalog_repo: null)
baseline:            # BSL: reference_metric_ref, subject_ref, reference_value,
                     #     establishment_date, applicable_period, methodology, approval_status
performance_target:  # PTG: target_value/range, target_direction, effective_period,
                     #     owner_ref, associated_objective_ref -> StrategicObjective

# Runtime — the Measurement is a first-class governed record, not a number:
measurement:
  applies_metric: dea:metric-<slug>@1.0.0    # 1:1, version-pinned
  measures_subject: <subject id>             # 1:1 — the attachment decision
  measurement_method: ...                    # required (CR-MET-003)
  measurement_time: ...                      # required
  reporting_period_start: ...               # conditional on the metric's periodicity
  reporting_period_end: ...
  measurement_status: ...                    # 10-value lifecycle enum (CR-MET-004)
  execution_mode: ...                        # classification (CR-MET-004)
  logical_measurement_event: ...              # metric x subject x period identity key
  configuration: ...                         # reproducibility parameters
  evidence_reference: [...]                  # governance/evidence handles
  responsible_party: ...                     # CR-MET-010 governance object (party-shaped)
  state_transitions: [...]                   # declared lifecycle record
```

**The Role-as-lens rule** (current normative semantics): the Role is the
*interpretation lens*, not the measurement subject. Measure the Process
the role-filling Actor performs; the Role supplies the expectation
semantics via `PerformanceTarget.owner_ref` + `applies-subject`. Skills
explain *capacity to perform* (`has-skill`, required-by the Role); the
measurement explains *performance achieved* (on the process); the gap
between required and possessed skills is **assessment** territory
(`dea:Assessment` + `assesses` + `AssessmentDimension`), not measurement
territory. If issue #224 ratifies, Baseline/Target/Measurement attach
directly to the Role (or Actor) and the clean HR-style scorecard form
becomes available.

## 3. What makes the semantics operational-grade

Already normative, and genuinely operational rather than
dashboard-grade:

1. **Spec/execution separation** — the Metric is a versioned semantic
   spec; the Measurement is a governed runtime event with method, time,
   configuration, evidence, and a 10-state lifecycle. Numbers are
   auditable and revocable.
2. **Three-point governance per subject** — Baseline (start), Target
   (intent, owned, objective-linked), Measurement (state): the full
   management triangle, per subject, per period.
3. **Temporal integrity** — `logical_measurement_event` keys
   (metric, subject, reporting period): no double-counting, clean time
   series, explicit re-measurement.
4. **`responsible_party` (CR-MET-010)** — every Measurement names its
   accountable party; this catalog is where that governance chain grounds
   out.
5. **Assessment as a distinct event type** — competency/maturity
   evaluation is separated from performance measurement by design.

## 4. Gaps to close (performance-operations roadmap)

| # | Gap | Impact | Path | Status |
|---|---|---|---|---|
| 1 | Role/Actor are not measurable subjects | No direct role/actor-level Baseline/Target/Measurement | `dea-metamodel` #224; precedented by CR-MET-007 (7 → 16) | Filed, upstream |
| 2 | Measurement, Baseline, PerformanceTarget are unbound (`catalog_repo: null`) | Runtime performance data has no governed home; the metrics catalog holds specs only | `dea-metamodel` #225 — dedicated `dea-catalog-measurements` binding proposal | Filed, upstream |
| 3 | Skill → Capability contribution is prose (G014), not a typed edge | Cannot trace which skill drove which capability outcome | `dea-metamodel` #226 — extend `dea:contributes-to` sources with `dea:Skill` | Filed, upstream |
| 4 | Roles and Skills catalogs empty (`status: proposed`); metric specs for the flagship performers missing | `fulfills`/`requires`/`has-skill` edges cannot instantiate; the runtime Measurements have no specs to apply | First-admission requests filed: `dea-catalog-roles` #50 (Conformance Reviewer, Enterprise Architect), `dea-catalog-skills` #6 (analysis/reconnaissance, defect reproduction, CR drafting, stewardship), `dea-catalog-metrics` #20 (task-completion-rate, actor-utilization, cost-per-task) | Requested, upstream |
| 5 | No measurement *pipeline* binding | Metric specs exist; nothing emits governed Measurement records automatically | Runtime/tooling concern on top of gaps 1–2 (dea-cli / observability integration) | Identified |

**Maturity view:** gaps 1–2 are the modeling layer (make direct
role/actor measurement *legal* and *housable*); gaps 3–4 are the content
layer (make the chain instantiable); gap 5 is the operations layer
(make the numbers flow). Dashboard-grade (a read-only view of
Measurements against Baselines/Targets) falls out of gaps 1–2 alone;
operational-grade (closed-loop: measure → compare → target revision →
re-measure, with lifecycle and evidence) additionally needs gap 5.

## 5. Catalog-side readiness (this repo)

No record-schema change is needed for any of the above: Actor records
already carry `actor_type: ai-agent` (admitted, CR-ACT-07), the party
archetypes (CR-ACT-08) give served-party subjects for value-stream
metrics, and `metadata`/`relationships` slots can carry future
Measurement back-references once the metamodel binds them. When issue
#224 ratifies and a measurement home exists, this document's §2 example
flips from lens-form to direct-form without structural change here.
