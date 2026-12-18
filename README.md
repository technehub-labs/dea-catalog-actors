# OpenDEA Actor Catalogue

> The enterprise's performers: the people, teams, systems and AI agents that carry out work, fulfil responsibilities and participate in enterprise processes.

[![OpenDEAM entity](https://img.shields.io/badge/OpenDEAM-AC-2457A7)](https://technehub-labs.github.io/metamodel/?entity=AC)
[![Layer](https://img.shields.io/badge/layer-L3-64748b)](https://github.com/technehub-labs/dea-architecture-framework)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

**Repository:** `technehub-labs/dea-catalog-actors`  
**Entity:** Actor (`AC`) · `dea:entity-actor`  
**OpenDEAM allocation:** L3 · `L3-work-organization`  
**Root-model allocation pin:** OpenDEAM `v0.9.3`  
**Metamodel compatibility metadata:** `^0.3.0` in `metamodel-pointer.yaml`  
**Catalogue record:** [`CATALOG.yaml`](CATALOG.yaml)  
**Normative entity contract:** [Actor schema](schemas/entity.schema.json)

---

## 1. What an Actor represents

An **Actor** is an entity that performs work or participates as a performer in an enterprise process. It identifies the party exercising agency in an operational context, regardless of whether that agency is exercised by a person, a group, an automated system or an AI agent.

The Actor concept answers a specific question:

> **Who or what performs this work?**

It does not, by itself, answer what responsibility the performer holds, what competency is required, what authority has been delegated, or whether the performer is affected by the process. Those are separate semantic concerns represented by adjacent entities and relationships.

An Actor is therefore not simply a person record or an inventory of applications. It is a reusable semantic identity for a performer that can be referenced by process models, responsibility allocations, operating procedures, service arrangements and governance models.

### Actor types

The catalogue schema distinguishes five performer forms:

| Actor type | Meaning | Example |
|---|---|---|
| `human` | An individual person acting in an enterprise context | An employee who performs an architecture review |
| `team` | A group of people acting as a recognised performer | An incident response team |
| `system` | A software or hardware system that performs work | A CI pipeline that runs conformance checks |
| `ai-agent` | An AI-enabled agent acting within defined authority and constraints | An agent that prepares a change assessment |
| `hybrid` | A coordinated human, team and/or system arrangement | A human-supervised agent-assisted operations team |

These are performer classifications, not levels of autonomy or authority. An `ai-agent` Actor is not automatically authorised to make decisions or execute every process with which it is associated. Authority, delegation, policy, oversight and evidence must be modelled separately.

## 2. Actor's position in the OpenDEA metamodel

Actor is a **normative Core entity** in the OpenDEA metamodel. The entity registry places it in **Layer L3**, with its catalogue allocated to the `L3-work-organization` building block in the OpenDEAM root model.

This placement is deliberate. L3 describes how enterprise work is organised and performed. Actor provides the performer identity within that organisation-of-work view. It is distinct from the organisational structures, responsibilities and competencies that shape how work is assigned.

The metamodel distinguishes two related but different concerns:

- **Structure:** the organisation, organisational units and other constructs that establish how the enterprise is arranged.
- **Agency:** the Actor that performs work, fulfils a Role or participates in an operational process.

An organisation can act as an Actor in a particular context, but the organisation's structural identity and its agency as a performer are not the same semantic assertion.

### Immediate metamodel neighbours

The following diagram shows the direct relationships most important when interpreting an Actor. Relationship direction follows the OpenDEA/OpenDEAM declarations; labels are not informal associations.

```mermaid
flowchart LR
    ROLE["Role (ROL)<br/>L3 · People, Skills & Culture"]
    ACTOR["Actor (AC)<br/>L3 · Work Organization"]
    PROCESS["Business Process (BP)"]

    ROLE -->|"fulfilled by<br/>realization · 1 : 0..N"| ACTOR
    ACTOR -->|"performs<br/>association · 0..N : 0..N"| PROCESS

    classDef focal fill:#e8f2ff,stroke:#2457a7,color:#142b4d,stroke-width:2px
    classDef adjacent fill:#f4f6f8,stroke:#68778a,color:#253247
    class ACTOR focal
    class ROLE,PROCESS adjacent
```

| Relationship | Direction | Type and cardinality | Meaning |
|---|---|---|---|
| **Role — fulfilled by — Actor** | Role → Actor | Realization · `1 : 0..N` | A Role is fulfilled by one or more Actors. The inverse view is Actor fulfils Role. |
| **Actor — performs — Business Process** | Actor → Business Process | Association · `0..N : 0..N` | An Actor may perform multiple processes; a process may involve multiple Actors. |

The metamodel registry expresses the Role relationship from the Actor side as `dea:fulfills` (Actor → Role), with inverse `dea:fulfilled-by`. The OpenDEAM allocation relationship is expressed from the Role side as `fulfilled by` (Role → Actor). These are inverse views of the same semantic connection, not two different relationships.

The process relationship is `performs`. It identifies participation in execution; it does not by itself assert process ownership, approval authority, accountability, successful completion or outcome achievement.

For the complete first-order relationship neighbourhood, including `provides`, `uses`, `consumes`, canonical Actor–Role fulfilment and measurement eligibility, see [Actor Relational Model](docs/relations.md).

### Actor, Role and Skill are different

- **Actor** identifies who or what performs work.
- **Role** defines a responsibility-bearing set of responsibilities and required Skills.
- **Skill** represents a competency requirement or competency concept in the metamodel.

An Actor may fulfil a Role; the Role specifies the Skills required for its fulfilment. These statements must not be collapsed into a single edge. In particular, an Actor's fulfilment of a Role does not prove that the Actor has demonstrated every Skill required by that Role. Skill possession, proficiency and assessment require their own governed assertions and evidence.

### Actor and Stakeholder are different

An Actor performs work. A Stakeholder is an external or affected party whose relationship with the enterprise is engaged in or affected by enterprise activity.

The same real-world person or organisation may be both, but the two classifications express different perspectives. For example, an employee may act as an Actor when performing a payroll process and be a Stakeholder in a performance-management process that affects them. The Actor catalogue owns the performer identity; the [Stakeholders catalogue](https://github.com/technehub-labs/dea-catalog-stakeholders) owns the stakeholder perspective.

## 3. How the relationships work in practice

Consider an enterprise architecture governance process.

1. An **Enterprise Architect** Role defines the responsibilities and required competencies for maintaining architecture coherence.
2. An **employee** Actor may fulfil that Role in an authorised organisational context.
3. That Actor performs activities within an architecture review or change-governance Business Process.
4. The Role's required Skills describe the competency expectations; separate evidence or assessment is needed to establish whether the Actor possesses them.
5. The process, policy and authority models determine the decisions the Actor may make and the controls that apply.

The example separates responsibility, performer, process participation and competency. It does not imply that the current Employee seed record is already linked to a particular Role or that the catalogue asserts an assignment.

### From an Actor definition to downstream architecture artefacts

An Actor record establishes a reusable performer identity. It does not create an appointment, grant authority or record an execution. The normal modelling sequence is:

1. **Instantiate the performer:** create a governed Actor record with a stable catalogue identifier, performer type, scope and provenance. The record is indexed in `CATALOG.yaml`.
2. **Connect responsibility:** when an Actor is assigned to a Role, assert canonical `dea:fulfills` from Actor to Role. This relationship is temporal and requires provenance; its inverse view is `dea:fulfilled-by` from Role to Actor. The Role catalogue remains authoritative for the Role definition.
3. **Connect execution:** when the Actor performs a process, assert `dea:performs` from Actor to the relevant Business Process. A Role assignment does not itself prove that execution occurred.
4. **Use the identity downstream:** process models, operating procedures, control designs, service arrangements and agentic operating procedures can reference the Actor identifier in their own typed structures and relationship contracts. They should distinguish performer, responsibility, authority and evidence rather than infer one from another.
5. **Measure where appropriate:** the normative `dea:measures-subject` relationship permits both Actor and Role as measurement subjects. A Measurement identifies its Metric and subject; it does not replace the underlying execution or assignment assertions.

For example, an architecture-review procedure may identify an Enterprise Architect Role as the responsibility context, an Actor as the assigned performer, a Business Process as the work being performed, and a Measurement as evidence of a defined performance characteristic. Each reference and relationship has its own semantics and provenance. The catalogue records supply stable identities; downstream models formalise the actual assignment, execution, control and measurement.

### Human and system performers

The catalogue includes both human and non-human performer examples:

| Catalogue example | Actor type | What it illustrates |
|---|---|---|
| [Employee](entities/v1-alpha/employee-mxc2nv/actors-actor-employee-mxc2nv.yaml) | `human` | An individual participating in enterprise processes across the employee lifecycle |
| [Architecture CI Pipeline](entities/v1-alpha/architecture-ci-pipeline-cz8zmp/actors-actor-architecture-ci-pipeline-cz8zmp.yaml) | `system` | An automated system that performs catalogue conformance, identity and authorship checks |

These examples demonstrate that Actor is performer-neutral. They do not make a system a human Role-holder, nor do they imply that every system is an autonomous agent.

## 4. Actor in agentic operating models

In an agentic operating model, an AI agent may be represented as an Actor when it performs enterprise work. That classification is only the starting point.

A trustworthy operating arrangement must also make explicit:

- **Role and responsibility:** which responsibility the agent is fulfilling and who remains accountable.
- **Authority and delegation:** who authorised the agent, the scope of its authority, constraints, duration and revocation conditions.
- **Policy and controls:** what the agent may do, must not do, and when it must seek approval or escalate.
- **Execution:** which process, action, tool or service the agent participates in.
- **Evidence:** what records demonstrate what the agent did, under which authority, with what inputs and result.
- **Human oversight:** where human review, approval or intervention is required.

An AI agent is an Actor, not a Role. An Agent Skill is not automatically an enterprise Skill. A system's ability to execute an action does not establish that it is authorised to do so. The relevant metamodel entities and relationships for Agent, Authority, Delegation, Policy, Action, Approval and Evidence provide the additional governance and execution semantics.

This distinction enables human-led, automated and agentic work to be described using a common performer concept without treating autonomy as a simple Actor attribute.

## 5. Catalogue scope and status

This repository is the governed catalogue for the OpenDEAM Actor entity. It currently contains **nine canonical Actor records**, indexed in [`CATALOG.yaml`](CATALOG.yaml).

The OpenDEAM allocation projection records the Actor lifecycle as `scaffold` and the allocation-side catalogue status as `scaffold`. Separately, `CATALOG.yaml` currently reports catalogue status `draft` and indexes nine canonical records. These fields describe different governance views and should not be collapsed into one status. The records are published as canonical catalogue entries, but the overall catalogue remains in draft conformance status; neither fact implies that every Actor type, industry or relationship has been fully populated.

The catalogue does not, by itself, constitute:
- an employee master or human-resources system;
- an identity and access-management directory;
- an organisation chart or position register;
- a live assignment or workforce scheduling system;
- an authority, delegation or access-control register; or
- proof that an Actor has performed a process or achieved an outcome.

Those systems may publish or consume Actor references under their own authority and data-governance arrangements.

## 6. Catalogue structure and use

```text
dea-catalog-actors/
├── metamodel-pointer.yaml       # Generated OpenDEAM allocation projection
├── CATALOG.yaml                 # Generated catalogue index
├── entities/v1-alpha/           # Governed Actor records
├── schemas/
│   └── entity.schema.json       # Actor record contract
├── classifications/             # Actor classification assets
├── reconciliation/              # Authorship and entity-system gates
├── examples/                    # Executable examples
├── change-requests/             # Formal catalogue change control
├── scripts/                     # Validation and catalogue tooling
└── .github/workflows/            # CI and conformance gates
```

Start with `CATALOG.yaml` to discover published Actor identifiers and record paths. Read the corresponding YAML record for the Actor's name, type, description, scope, lifecycle state, capabilities and metadata. Interpret process and Role relationships using the pinned metamodel and the canonical relationship declarations, not by inferring them from an Actor's name or type.

The [OpenDEA Metamodel Explorer](https://technehub-labs.github.io/metamodel/?entity=AC) provides a navigable view of the Actor entity.

## 7. Governance and contribution

Actor identity, classification and lifecycle are governed through the repository's change-control and conformance processes. Contributions should:

1. Establish that the proposed record represents a performer, not merely an affected party, organisational unit, position, Role or system asset.
2. Provide a stable identifier, a clear definition and an appropriate `actor_type`.
3. Supply evidence and provenance proportionate to the claim.
4. Avoid asserting Role fulfilment, process performance, authority or Skill possession without an appropriate relationship assertion and supporting evidence.
5. Preserve the distinction between catalogue-owned Actor definitions and externally governed records.

See [CONTRIBUTING.md](CONTRIBUTING.md), [change-requests](change-requests/) and the [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel).

## 8. Related repositories

- [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) — normative entity and relationship semantics.
- [OpenDEAM Architecture Framework](https://github.com/technehub-labs/dea-architecture-framework) — root-model allocation and building-block placement.
- [Role Catalogue](https://github.com/technehub-labs/dea-catalog-roles) — responsibility and required-Skill definitions fulfilled by Actors.
- [Stakeholders Catalogue](https://github.com/technehub-labs/dea-catalog-stakeholders) — external and affected-party perspective.
- [Skills Catalogue](https://github.com/technehub-labs/dea-catalog-skills) — competency vocabulary referenced by Role definitions.

## License

Apache 2.0 — see [LICENSE](LICENSE).
