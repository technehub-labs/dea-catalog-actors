# Performance Operations — Actor and Role Measurement

This guide describes how OpenDEA can measure the performance of an Actor or
Role without confusing the performer, the work context, the semantic Metric
specification, and the runtime Measurement record.

The model has two connected planes:

- **Structural plane:** who performs work, which Role the Actor fulfils, and
  which BusinessProcesses and Capabilities are involved.
- **Measurement plane:** which Metric applies to a subject, how its value is
  determined, and (once a governed runtime home is available) how Baselines,
  PerformanceTargets, and Measurements are recorded.

The two planes meet at the measurement subject. The subject is not required
to be a BusinessProcess: **Actor and Role are now eligible direct measurement
subjects**, alongside the existing subject types.

## 1. Structural and measurement planes

```mermaid
flowchart TB
    subgraph STRUCTURAL["Structural plane"]
        A["Actor"]
        R["Role"]
        SK["Skill"]
        P["BusinessProcess"]
        C["BusinessCapability"]
        A -->|"dea:fulfills (temporal)"| R
        R -->|"dea:requires"| SK
        A -->|"dea:performs"| P
        P -->|"realizes"| C
    end
    subgraph MEASUREMENT["Measurement plane"]
        M["PerformanceMetric<br/>versioned specification"]
        S["Measurement subject<br/>Actor / Role / BusinessProcess / ..."]
        B["Baseline"]
        T["PerformanceTarget"]
        X["Measurement<br/>runtime observation"]
        M -->|"applicability"| S
        B -->|"applies to"| S
        T -->|"applies to"| S
        X -->|"applies metric"| M
        X -->|"measures subject"| S
    end
    A -.-> S
    R -.-> S
    P -.-> S
```

The canonical Actor–Role assignment is `dea:fulfills`, directed Actor →
Role. It is temporal and provenance-required. Its inverse view is
`dea:fulfilled-by`. Role-to-Skill requirements remain `dea:requires`;
Skill is not itself a measurable performer in this adoption.

CR-MET-025 extended the normative `dea:measures-subject` eligibility from
16 to 18 entity types by adding `dea:Actor` and `dea:Role`. The corresponding
consumer adoption in the Metrics catalogue is implemented by CR-MET-027.
This is a direct-subject capability, not an inference rule: a BusinessProcess
result MUST NOT be copied, divided, weighted, or otherwise represented as an
Actor or Role result.

## 2. Three Metric specifications

The Metrics catalogue now contains three candidate specifications for the
Actor-performance programme. All remain **candidate** records with
**emerging** reputability. Their existence does not imply admission, a
standardized benchmark, or a universal target.

| Metric | Canonical record | Direct subjects | Measurement question |
|---|---|---|---|
| Task Completion Rate (TCR) | [`dea:metric-task-completion-rate`](https://github.com/technehub-labs/dea-catalog-metrics/tree/main/entities/v1-alpha/t/dea:metric-task-completion-rate) | Actor, Role, BusinessProcess | What share of the subject's eligible tasks were accepted by their committed due time? |
| Cost per Task (CPT) | [`dea:metric-cost-per-task`](https://github.com/technehub-labs/dea-catalog-metrics/tree/main/entities/v1-alpha/c/dea:metric-cost-per-task) | Actor, Role, BusinessProcess | What fully attributed cost was incurred per accepted completed task in the subject's cohort? |
| Actor Utilization (AU) | [`dea:metric-actor-utilization`](https://github.com/technehub-labs/dea-catalog-metrics/tree/main/entities/v1-alpha/a/dea:metric-actor-utilization) | Actor only | How much of the Actor's declared available execution capacity was occupied across its work? |

### 2.1 Task Completion Rate

```
TCR = (Eligible tasks attributed to subject S and accepted by committed due time
       / Eligible tasks attributed to S and due in the reporting period) × 100
```

The eligible cohort is subject-relative:

- **BusinessProcess:** tasks assigned to the measured BusinessProcess.
- **Actor:** tasks explicitly assigned to, or otherwise directly attributed to,
  the measured Actor under an evidenced assignment rule.
- **Role:** tasks explicitly assigned to the measured Role, or attributed
  through an Actor's temporal `dea:fulfills` relationship valid for the task
  assignment or execution interval.

A task counts as complete only when the applicable acceptance criteria are
satisfied by the committed due time. Failed, abandoned, cancelled-after-due,
and incomplete tasks remain in the denominator. If no eligible tasks are due
for the subject in the period, the result is not computable; it is not 0% or
100%.

### 2.2 Cost per Task

```
CPT = Total attributable cost of tasks attributed to subject S
      / Accepted completed tasks attributed to S
```

The numerator includes successful and unsuccessful attempts, retries,
execution infrastructure, tools, platform operations, human oversight,
escalation, correction, and rework. Shared or fixed costs require a disclosed
allocation method, and cost categories must be mutually exclusive.

Actor, Role, and BusinessProcess values are separate subject views. They are
not automatically additive cost pools. Role attribution must be supported by
direct assignment or the relevant temporal `dea:fulfills` relationship.
If no tasks in the subject's cohort are accepted as complete, CPT is not
computable; report total cohort cost and accepted-task count separately.

### 2.3 Actor Utilization

```
AU = (Occupied Actor capacity-unit time
      / Available Actor capacity-unit time) × 100
```

AU is a cross-process Actor measure. It integrates the Actor's declared,
time-varying capacity and the capacity occupied by executing or reserved
work. The capacity unit, availability calendar, concurrency model,
reservation policy, time basis, and attribution rules must be disclosed.
Concurrent tasks are counted by distinct or fractional capacity units over
time; overlapping task wall-clock durations must not double-count the same
capacity unit.

AU is directly applicable to `dea:Actor` only. It excludes Role and
BusinessProcess as direct subjects and must not be inferred from either
aggregate. A zero numerator with a positive denominator is a valid 0%;
a zero available-capacity denominator is not computable. Results above 100%
are preserved and flagged as overcommit or a capacity-model mismatch.

AU uses `target_band` directionality. Higher utilization is not inherently
better: sustained saturation can reduce resilience, increase queueing, and
constrain recovery capacity. There is no universal capacity unit or target
threshold.

## 3. Choosing the subject correctly

The metric and the subject answer different questions. Select the subject
whose performance is being governed, then construct that subject's own
evidenced cohort.

- Use **Actor** when the question concerns the performance or capacity
  occupancy of a specific performer, potentially across multiple processes.
- Use **Role** when the question concerns the responsibilities represented by
  a Role. Task attribution must be explicit or supported by the Actor's
  time-valid `dea:fulfills` assignment.
- Use **BusinessProcess** when the question concerns the process's own task
  performance and economics.

A Role may still provide an interpretation or accountability lens when
reviewing an Actor's results. That does not replace the subject reference:
a Role-level Measurement is a direct Role measurement, not an Actor result
relabeled with the Role, and a process result is not an Actor/Role result.

## 4. Worked measurement pattern

For an AI-agent Actor performing work across several BusinessProcesses:

```yaml
actor: actors:actor-<canonical-actor-id>
role: roles:role-<canonical-role-id>
metric_specifications:
  task_completion_rate: dea:metric-task-completion-rate@1.0.0
  cost_per_task: dea:metric-cost-per-task@1.0.0
  actor_utilization: dea:metric-actor-utilization@1.0.0

# Each runtime Measurement is a separate governed record.
measurement:
  applies_metric: dea:metric-task-completion-rate@1.0.0
  measures_subject: actors:actor-<canonical-actor-id>
  reporting_period_start: <period-start>
  reporting_period_end: <period-end>
  measurement_method: <declared-method>
  evidence_reference: [<evidence-handles>]
```

The same subject can have distinct Measurements for TCR, CPT, and AU.
A separate Role Measurement may use the same task-performance Metric only
where Role attribution is evidenced. AU cannot be attached to the Role.
Metric versions are pinned; each Measurement identifies one Metric and one
subject. The YAML is an illustrative pattern, not a claim that runtime
Measurement records are currently bound to this catalogue.

## 5. Governance and current implementation state

| Concern | Current state | Consequence |
|---|---|---|
| Actor and Role measurement-subject eligibility | Implemented by dea-metamodel CR-MET-025 / PR #227; 18 eligible subject types | Direct Actor and Role Measurement subjects are model-legal. |
| Task-performance Metric applicability | Implemented by Metrics CR-MET-027 / PR #23 | TCR and CPT declare Actor, Role, and BusinessProcess applicability with subject-specific attribution rules. |
| Cross-process Actor utilization | Implemented by Metrics CR-MET-028 / PR #24 | AU is an Actor-only candidate with capacity-unit-time semantics. |
| Runtime Measurement, Baseline, and PerformanceTarget catalogue binding | Proposed separately in dea-metamodel #225 | The Metrics catalogue publishes specifications, not runtime observations or governance records. |
| Skill-to-Capability contribution | Tracked separately in dea-metamodel #226 | Skill contribution to capability outcomes remains a modelling concern. |
| Role and Skill catalogue population | Separate catalogue admission work | The measurement model does not itself populate Role or Skill records. |
| Automated measurement pipeline | Not implemented by these Metric specifications | Emitters and observability integrations still need to create governed Measurement records. |

### Runtime boundary

The metamodel defines `dea:Measurement`, `dea:Baseline`, and
`dea:PerformanceTarget`, but their `catalog_repo` bindings remain
unassigned. dea-metamodel issue #225 proposes a dedicated
`dea-catalog-measurements` repository for those runtime and governance
records. This is independent of Metric-specification publication and remains
open. Do not treat a Metric record or a dashboard value as a governed
Measurement record.

## 6. Operational maturity

The three specifications establish the **content layer**. Direct Actor/Role
subject eligibility establishes the relevant **modelling capability**.
Operational-grade performance management still requires a governed runtime
home, evidence-bearing Measurement creation, Baseline and PerformanceTarget
governance, and a measurement pipeline.

The intended operating loop is:

1. Select a candidate Metric and pin its version.
2. Resolve the direct measurement subject and its attribution evidence.
3. Determine the subject-specific cohort and calculate the value using the
   Metric's determination rules.
4. Record a governed Measurement with method, reporting period, evidence,
   configuration, responsible party, and lifecycle.
5. Compare it with the applicable Baseline and PerformanceTarget.
6. Review exceptions, revise targets through governance, and re-measure.

Until the runtime binding and pipeline are implemented, this is the target
operating pattern rather than an assertion that the full loop is live.
