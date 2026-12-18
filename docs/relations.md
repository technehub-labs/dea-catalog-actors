# Actor Relational Model

This guide describes the first-order relationships that touch Actor in the
normative OpenDEA metamodel. It is aligned to
`dea-metamodel/metamodel/registry/relationships.yaml` at metamodel 1.0.0 and
the OpenDEAM v0.9.3 allocation. Canonical relationship direction is
source-to-target; inverse names are query views, not separate stored edges.

## Actor's immediate relationship neighbourhood

```mermaid
flowchart LR
    ROLE["Role (ROL)<br/>L3 · people-skills-culture"]
    ACTOR["Actor (AC)<br/>L3 · work-organization"]
    PROCESS["Business Process (BP)"]
    CAP["Business Capability (CAP)"]
    SERVICE["Business Service / Information System Service"]
    SKILL["Skill (SKL)"]

    ACTOR -->|"dea:fulfills<br/>realization"| ROLE
    ACTOR -->|"dea:performs<br/>execution"| PROCESS
    ACTOR -->|"dea:provides<br/>serving"| CAP
    ACTOR -->|"dea:provides<br/>serving"| SERVICE
    ROLE -->|"dea:requires<br/>dependency"| SKILL

    classDef focal fill:#e8f2ff,stroke:#2457a7,color:#142b4d,stroke-width:2px
    classDef adjacent fill:#f4f6f8,stroke:#68778a,color:#253247
    class ACTOR focal
    class ROLE,PROCESS,CAP,SERVICE,SKILL adjacent
```

| Canonical relationship | Direction | Adjacent entity types | Meaning |
|---|---|---|---|
| `dea:fulfills` (inverse `dea:fulfilled-by`) | Actor → Role | Role | Records an Actor's fulfilment of a Role. CR-MET-025 establishes it as a temporal, provenance-required realization relationship. |
| `dea:performs` (inverse `dea:performed-by`) | Actor → execution target | Behavior, Orchestration, Business Function, Business Process | Records the Actor's participation in performing work. It is distinct from Role fulfilment. |
| `dea:provides` (inverse `dea:provided-by`) | Actor → provided offering | API, Business Capability, Business Service, Information System Service | Records an offering or capability made available by an Actor. |
| `dea:uses` (inverse `dea:used-by`) | Actor → used offering | API, Tool, Business Service, Digital Identity, Information System Service, Integration Interface, Platform | Records an Actor's use of an offering or resource. |
| `dea:consumes` (inverse `dea:consumed-by`) | Actor → consumed input | Business Object, Business Service, Data Entity, Event, Information Asset | Records an Actor consuming or processing an input. |

The exact allowed endpoints are defined by the normative relationship registry.
The table is a practical summary, not a replacement for that registry or the
relationship-instance schema.

## Actor, Role and Skill are distinct

- **Actor** identifies who or what performs work.
- **Role** defines a responsibility-bearing construct and its required Skills.
- **Skill** represents a competency requirement or competency concept.

The canonical assignment relationship is `dea:fulfills`, directed Actor → Role.
Its inverse view is `dea:fulfilled-by`, directed Role → Actor. The upstream
OpenDEAM relationship label `fulfilled by` is accepted as that inverse view;
it is not a second independent relationship.

Role-to-Skill requirements use `dea:requires` (Role → Skill), with inverse
`dea:required-by`. Do not model enterprise Skill possession as Actor →
Skill using `dea:has-skill`: in the current normative registry,
`dea:has-skill` is Agent → AgentSkill. A Role's Skill requirements also do not
prove that an Actor assigned to the Role has demonstrated those competencies.
Assessment and proficiency claims require their own evidence.

## Assignment is not execution

A Role may exist before an Actor is assigned. When the assignment is made,
`dea:fulfills` records the Actor-to-Role relationship with temporal context and
required provenance. When the Actor performs a process or function,
`dea:performs` records that execution participation. Neither relationship
should be inferred from the other.

For example, an Enterprise Architect Role can define architecture
responsibilities and required Skills. An Actor may fulfil that Role during a
specified period. The Actor may then perform an architecture-governance
Business Process. The Role definition, assignment and process execution are
three distinct model facts.

## Measurement and performance

OpenDEA separates the Metric definition from a Measurement instance:

```mermaid
flowchart LR
    METRIC["PerformanceMetric (MTR)<br/>design-time definition"]
    MEASUREMENT["Measurement<br/>runtime observation"]
    SUBJECT["Measured subject<br/>Actor, Role, Process, Capability, ..."]
    METRIC -->|"dea:applies-metric"| MEASUREMENT
    MEASUREMENT -->|"dea:measures-subject"| SUBJECT
```

CR-MET-025 adds Actor and Role to the eligible targets of
`dea:measures-subject`; the subject set now contains 18 entity types. The
inverse is `dea:measured-by`. Direct Actor-level measures (such as an agent's
task-completion rate) and Role-level measures (such as fulfilment coverage)
are therefore permitted, provided the Metric, measurement method, temporal
context and provenance are properly defined.

A Measurement does not prove that an Actor fulfilled a Role or performed a
process. Those facts remain represented by `dea:fulfills` and
`dea:performs`, respectively.

## Actor and Stakeholder boundary

Actor and Stakeholder are separate concepts. Actor is a performer; Stakeholder
is an external or affected party whose relationship with enterprise activity
is engaged or affected. The same real-world person or organisation may be
represented in both catalogues where the two perspectives apply. The
Stakeholder relationship to a process must not be misrepresented as an Actor
relationship.

## Cross-catalogue identity and use

Use stable identifiers from each catalogue's `CATALOG.yaml` and preserve
their source and version context. A downstream process, procedure, control,
service or agentic operating artefact should reference Actor and Role through
its declared typed fields or relationship contract. Do not infer an assignment,
authority, process execution or competency assessment from a display name or
from the presence of an Actor or Role record.

## Normative sources

- [OpenDEA relationship registry](https://github.com/technehub-labs/dea-metamodel/blob/main/metamodel/registry/relationships.yaml)
- [Actor schema](https://github.com/technehub-labs/dea-metamodel/blob/main/schemas/entities/actor.json)
- [Role schema](https://github.com/technehub-labs/dea-metamodel/blob/main/schemas/entities/role.json)
- [CR-MET-025: Actor–Role fulfilment and measurement subjects](https://github.com/technehub-labs/dea-metamodel/blob/main/change-requests/CR-MET-025.md)
- [OpenDEAM root model](https://github.com/technehub-labs/dea-architecture-framework/blob/main/model/opendeam-model.yaml)
