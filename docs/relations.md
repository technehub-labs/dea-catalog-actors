# Actor Relational Model — First-Order Relations

How `dea-catalog-actors` (Actor, `AC`, L3-work-organization) relates to the
Process, Capability, Skill, and Role catalogs. Sources: the OpenDEAM
relationship registry (`dea-metamodel/metamodel/dea-metamodel.yaml`), the
entity schemas (`dea-metamodel/schemas/entities/*.json`), the metamodel
ontology TTL, and the sibling catalogs' own READMEs. This document models
the **first-order relations around the Actor** — the edges that touch the
Actor node directly.

## Diagram

```mermaid
erDiagram
    ACTOR["Actor (AC) — this repo"] {
        string id PK "actors:actor-<slug>-<hash6>"
        string actor_type "human|team|system|ai-agent|hybrid"
        string scope "individual..ecosystem"
    }
    PROCESS["Process — dea-catalog-business-processes"]
    CAPABILITY["BusinessCapability (CAP) — dea-catalog-business-capabilities"]
    SKILL["Skill (SKL) — dea-catalog-skills"]
    ROLE["Role (ROL) — dea-catalog-roles"]
    OU["OrganizationalUnit (OU) — dea-catalog-organizational-units"]
    STAKEHOLDER["Stakeholder — dea-catalog-stakeholders"]

    ACTOR ||--o{ PROCESS : "performs (dea:performs)"
    PROCESS }o--|| ACTOR : "performed-by (inverse)"
    ACTOR ||--o{ CAPABILITY : "provides (dea:provides)"
    PROCESS ||--o{ CAPABILITY : "realizes (capabilities_delivered)"
    CAPABILITY ||--o{ CAPABILITY : "decomposes (parent-to-child)"
    ACTOR ||--o{ SKILL : "has-skill / possesses (dea:has-skill)"
    SKILL }o--o{ ROLE : "required-by (SKL to ROL dependency)"
    ACTOR }o--o{ ROLE : "fulfills (ROL fulfilled-by AC)"
    ROLE }|--| OU : "fulfilled within (Role is OU-scoped)"
    OU ||--o{ PROCESS : "runs"
    OU ||--o{ CAPABILITY : "owns (custodian)"
    STAKEHOLDER ||--o{ PROCESS : "engaged-in / affected-by (boundary counterpart)"
```

ASCII fallback:

```
                    +---------------------------------+
                    |  dea-catalog-actors  (THIS REPO)|
                    |  Actor (AC) . L3-work-organiz.  |
                    |  human | team | system |        |
                    |  ai-agent | hybrid              |
                    +--------+---------+----------+---+
       performs  +-----------+         |          +-------------+
   (dea:performs| inverse:           | provides             | fulfills
   performed-by)v                    v (dea:provides)       v
   +-------------------+  realizes  +----------------+  +-----------------+
   | PROCESSES         |----------->| CAPABILITIES    |  | ROLES (ROL)     |
   | dea-catalog-      | capabilities| dea-catalog-    |  | dea-catalog-    |
   | business-processes| _delivered  | business-       |  | roles . L3-     |
   |                   |             | capabilities    |  | people-skills-  |
   +--------+----------+             +-------+--------+  | culture         |
            | decomposes                     | owned    +------+----------+
   engaged-in/                              |        required-by
   affected-byv                  +----------v----+  +-----------------+
   +-------------------+          | ORG UNITS (OU)|  | SKILLS (SKL)    |
   | STAKEHOLDERS      |          | dea-catalog-  |  | dea-catalog-    |
   | dea-catalog-      |          | organizational|  | skills . "a    |
   | stakeholders      |          | -units        |  | capability an   |
   | (external/affected|          +---------------+  | individual Actor|
   +-------------------+                             | possesses"      |
                                                     +--------^--------+
                                                       has-skill (dea:has-skill)
                                                              |
                                                          ACTOR
```

## Edges, with sources

| Edge | Relationship | Source |
|---|---|---|
| Actor → Process | `dea:performs` (source: Actor/OU/Role; inverse `performed-by`) — "carries out the target process or function"; process records carry actors as multi-valued typed references | OpenDEAM relationship registry; `process.json` |
| Actor → Capability | `dea:provides` — "A SolutionComponent **or Actor** provides a BusinessService or Capability" | relationship registry |
| Process → Capability | `dea:realizes` — a Process delivers a Capability; concretely the `capabilities_delivered` array on process records | relationship registry; `process.json` |
| Actor → Skill | `dea:has-skill` — "An Agent possesses an AgentSkill"; the Skill entity is defined as "a capability an individual **Actor** possesses or must develop" — personal, not enterprise | relationship registry; `skill.json`; skills README |
| Skill → Role | required-by (dependency, 0..N:0..N) — a Role is a defined set of required Skills | skills/roles READMEs (OpenDEAM v0.3.0, ADR-0003) |
| Actor → Role | fulfilled-by — "a defined set of required Skills and responsibilities that an **Actor fulfills within an Organizational Unit**" | roles README; Role entity definition |
| Capability → Capability | `dea:decomposes` — parent capability → children | relationship registry |

## Semantic distinctions this catalog enforces

- **Actor vs Stakeholder** — the hard boundary: Actor performs processes;
  Stakeholder is external/affected by them. The same person can be both,
  in different processes.
- **Actor vs Capability** — an Actor *provides* capabilities; it is never
  itself one.
- **Actor vs Skill** — Skill is personal know-how ("belongs to the person,
  not the enterprise"), attached to Actors directly and to Roles as
  requirements. Skill ≠ BusinessCapability by definition (G014).
- **Actor vs Process** — the primary relation of this catalog: Actors exist
  as the `performed-by` answer to the process records in
  `dea-catalog-business-processes`.

## Performance and metrics (the measurement stack)

OpenDEAM separates measurement **specification** from measurement
**execution**, and neither is an Actor-repo concern — but Actor
performance is resolved through the first-order relations above. The
stack:

```mermaid
erDiagram
    METRIC ||--|| MEASUREMENT : "applies-metric (1:1, may pin version)"
    MEASUREMENT ||--|| SUBJECT : "measures-subject (1:1)"
    METRIC {
        string id "dea-catalog-metrics (MTR)"
        string kind "design-time semantic spec"
    }
    MEASUREMENT {
        string kind "runtime execution / observed result"
    }
    SUBJECT {
        string kind "16 measurable entity types"
    }
```

- **`dea:PerformanceMetric`** (`dea-catalog-metrics`, alias `MTR`) — a
  reusable, design-time semantic specification of what is measurable and
  the rules for interpreting its value. It is a **dimension entity**
  (measurement-dimension, ADR-0002 D1): no home layer, referencable from
  any profile where measurement is in scope.
- **`dea:Measurement`** (metamodel-only; no catalog) — the runtime
  execution. Each Measurement `applies-metric` exactly one Metric
  definition version and `measures-subject` exactly one subject.

**Actor is not a measurable subject** — the `dea:measures-subject` /
`dea:measured-by` target list (CR-MET-007, 16 entity types) is:
AIMLModel, ApplicationComponent, AssessmentDimension,
BusinessCapability, BusinessProcess, BusinessService, Control,
DataEntity, MaturityModel, OrganizationalUnit, Outcome, Policy, Risk,
Service, StrategicObjective, ValueStream. Actor, Skill, and Role are
absent, so actor performance is factored in **indirectly** through the
first-order relations:

| Performance question | Where the measurement lands | Actor's edge |
|---|---|---|
| Is this actor's work performing? | Measurements target the **BusinessProcess** (its `kpis` fields) | `performs` |
| Is what the actor delivers working? | Measurements target the **BusinessCapability** | `provides` |
| Is the team performing? | Measurements target the **OrganizationalUnit** (a measurable subject) | Role fulfilled within OU |
| Is the value stream healthy? | Measurements target the **ValueStream** (e.g. Order-to-Cash cycle time) | party participation (CR-ACT-08) |

Direct actor-level measurement (utilization, task-completion rate for
an `ai-agent` actor, per-role scorecards) would require extending the
`dea:measures-subject` subject list with `dea:Actor` (and possibly
`dea:Role`) — a `dea-metamodel` CR, precedented by CR-MET-007's 7-to-16
extension. Proposed upstream.

## Cross-catalog references

Once records begin declaring edges, references use the org-wide id form
`<namespace>:<level>-<slug>-<hash6>` (see
`dea-metaframework/docs/id-system.md` §4 for the namespace→repo registry
binding):

- `processes:process-...` — dea-catalog-business-processes
- `capabilities:capability-...` — dea-catalog-business-capabilities
- `skills:...` — dea-catalog-skills
- `roles:...` — dea-catalog-roles
- `orgunits:orgunit-...` — dea-catalog-organizational-units
- `stakeholders:stakeholder-...` — dea-catalog-stakeholders
- `dea:metric-...` (legacy family, as in `applies-metric` version pins) —
  dea-catalog-metrics

## Model-version note

This repo pins OpenDEAM v0.3.0 (CR-ACT-09; previously v0.2.1), matching
the Role and Skill catalogs' pin (ADR-0003 wave). Actor is allocated to
L3-work-organization in both versions; the pin change is additive
(allocation-stable). The edges above are stated per the v0.3.0
relationship registry, which is a superset of v0.2.1; the Actor-side
relations (`performs`, `provides`, `has-skill`) are stable across both.
