---
name: "pm-resourceplan"
description: "Plan the project's resources — a chained sub-skill of pm-planning (Plan Resource Management). It looks for resource information first from a procurement contract or SOW, then from expert-driven estimates (the estimate sheet / effort estimates); if none is supplied, it derives the team from best practice using the WBS and the architecture. Defines the resources in four tiers — Core team (Account Manager, PM, Technical Lead, Team Lead, AI agent), Internal execution team (data migration, designers, architects, developers, QA, trainers, operations), Client resources (process owners, SMEs, users, Business PM, support), and External resources (partners/consultants, security advisors, regulators, integration partners) — with a RACI and a resource management plan. Produces Markdown deliverables in 02-Planning. Use when the user says 'plan resources', 'resource management plan', 'who do we need', 'staffing', 'team plan', 'RACI', or when pm-planning reaches the Resource knowledge area."
---

# PM Resource Plan — Plan Resource Management

Works out **who the project needs** and how they're organised. A chained sub-skill of
`pm-planning`. It sources resource information in a clear order of preference, falls back to
best practice when nothing is supplied, and produces the resource management plan, the
roles & responsibilities, and a RACI.

**PMBOK processes owned:** **9.1 Plan Resource Management** and **9.2 Estimate Activity
Resources** — the resource requirements per activity that `pm-scheduleplan` converts into
duration. **9.3 Acquire Resources** is `pm-onboarding`; **9.4 Develop Team** is `pm-developteam`;
**9.5 Manage Team** is `pm-manageteam`.

**Output:** `02-Planning/Resource-Management-Plan.md`, `02-Planning/Roles-and-Responsibilities.md`,
`02-Planning/Responsibility-Assignment-Matrix.md` (RACI). Keep commercial figures out —
reference rates/day-counts as "see commercials", not values.

---

## Step 1 — Find the resource information (in this order)

Look for an authoritative source first; only fall back when there isn't one.

1. **Procurement contract** — if a signed contract names resources, roles, or a team
   structure, use it. Read it via **`pm-redact`** (it's commercial) and take the roles,
   quantities, and any named responsibilities — not the rates.
2. **SOW (Statement of Work)** — if there's an SOW, it usually lists the team, roles, and
   effort split. Read via `pm-redact`; extract the roles and allocations.
3. **Expert-driven estimates** — the estimate sheet / `02-Planning/Effort-Estimates.md`
   (from pm-planning 2.9a): the **resource/role per activity** captured there tells you which
   roles the work needs and how much of each. Roll the activity roles up into a team.

**If none of these supplies resource information, go to Step 2** — derive the team from best
practice using the WBS and the architecture.

## Step 2 — Derive the team from best practice (WBS + architecture)

When there's no contract, SOW, or estimate to read from, build the team from the **WBS**
(what has to be delivered) and the **architecture / solution design** (what has to be built),
applying a standard delivery-team shape. Size each role to the work packages and the
technical footprint; state that the team is a **best-practice default** to be confirmed.

Map work to roles: management and coordination work → PM/Account Manager; technical direction
and architecture → Technical Lead; build work packages → developers and technical specialists;
design work → designers; requirements/analysis work → analysts; test/quality work → QA.

## Step 3 — Define the resources

Define the resources in **four tiers**, in this order. The tiers map to the team-membership
categories used by the Roster (`pm-onboarding` → `03-Executing/Team-Roster.md`): **Core →
Internal → Client → External**. Scale each up/down and rename to the project's convention, and
add specialists the architecture or requirements imply.

### 3a — Core team (start-to-finish)

The people who are with the project **from start to finish** — continuous delivery leadership
and coordination:

- **Account Manager** — commercial owner and primary client relationship; scope/change
  commercials, invoicing triggers, escalation. (Keep commercial detail out of shared docs.)
- **Project Manager** — plans, directs, and controls delivery; owns schedule, scope, risk,
  and reporting; the single point of delivery accountability.
- **Technical Lead** — technical direction and the architecture; sets standards, reviews work,
  unblocks the technical team, owns the definition of done technically.
- **Team Lead** — leads the delivery team day-to-day; coordinates the work, removes blockers,
  runs the ceremonies with the PM.
- **AI agent** — the AI delivery/support agent working alongside the team (drafting, analysis,
  processing communications and documents); note its role and where it assists.

### 3b — Internal team (execution)

The people who carry out the **execution activities defined by the requirements** — sized to the
work packages and the architecture (data migration, designers, architects, developers, quality
assurance, trainers, operations):

- **Data migration** — data mapping, extract/transform/load, reconciliation and cutover.
- **Designers** — solution / UX / UI design; turn requirements into designs the developers build.
- **Architects** — solution/technical architecture and integration design (under the Technical Lead).
- **Developers** — build the features/work packages to the design and the definition of done.
- **Quality Assurance** — test planning and execution, defect management, quality control
  against the Quality Management Plan.
- **Trainers** — user guides, help, training and enablement for go-live.
- **Operations** — environments, deployment/DevOps, run/support readiness and transfer to operations.

Add other execution specialists the requirements/architecture call for (e.g. integration, data,
infrastructure, security engineering) and analysts for requirements/traceability where needed.

### 3c — Client resources

The customer's people the project depends on for input, decisions, and adoption:

- **Process owner(s)** — own the business process(es) the solution changes; key decision-makers.
- **Subject-matter experts (SMEs)** — provide domain detail behind requirements and acceptance.
- **Employees / staff / users** — the people who will use the solution; engaged for requirements,
  UAT, and adoption (note whether internal or external users).
- **Business PM** — the client-side project manager and primary coordination counterpart.
- **Support** — client support/service-desk staff who take on the solution after go-live.

Mark client resources so the Roster shows **(Client)** after their name.

### 3d — External resources

Everyone else, outside the delivering organisation and the client:

- **Partners & consultants** — specialist third parties contributing to delivery.
- **Security advisors** — security/assurance review and sign-off.
- **Regulators** — regulatory bodies whose approval or compliance constraints apply.
- **Integration partners** — owners of the third-party/partner systems the solution integrates
  with (their availability and interfaces are a dependency).

For each resource captured, record: responsibility, the work packages/areas it covers, quantity
(how many), skill level, the **tier** (Core / Internal / Client / External), and whether the
resource is **assigned, to be assigned, or to be procured** (route any to-procure role to
`pm-procurementplanning`). These roles feed the Roster at onboarding (`pm-onboarding`).

## Step 4 — Build the RACI and the plan

- **RACI** — map roles against the WBS work packages / major deliverables (Responsible,
  Accountable, Consulted, Informed). Exactly one **Accountable** per row.
- **Resource Management Plan** — staffing approach (source, on/off-boarding, ramp), team
  development, physical/logical resources (environments, licences, tooling — cross-reference
  `pm-operations`), and how resource performance is managed.
- Present the team, RACI, and plan for the user to confirm; note assumptions and any gaps.

## Step 5 — Hand back

Save the deliverables; summarise the team (roles × quantity, source of the information —
contract / SOW / estimates / best-practice default), the RACI coverage, and anything **to be
procured**. Hand back to `pm-planning`; the schedule, cost, and communications steps read the
resource plan.

## Resource Management Plan template (`.md`)

```markdown
# Resource Management Plan — <Project Name>

**Source of resource information:** Contract | SOW | Expert estimates | Best-practice default (WBS + architecture)

## Roles & Staffing (by tier)
| Tier | Role | Responsibility | Covers (WBS / area) | Qty | Skill level | Status (Assigned / To assign / To procure) |
|------|------|----------------|---------------------|-----|-------------|---------------------------------------------|
| Core | Account Manager | | | | | |
| Core | Project Manager | | | | | |
| Core | Technical Lead | | | | | |
| Core | Team Lead | | | | | |
| Core | AI agent | | | | | |
| Internal | Data migration | | | | | |
| Internal | Designer(s) | | | | | |
| Internal | Architect(s) | | | | | |
| Internal | Developer(s) | | | | | |
| Internal | Quality Assurance | | | | | |
| Internal | Trainer(s) | | | | | |
| Internal | Operations | | | | | |
| Client | Process owner(s) | | | | | |
| Client | SME(s) | | | | | |
| Client | Employees / staff / users | | | | | |
| Client | Business PM | | | | | |
| Client | Support | | | | | |
| External | Partners / consultants | | | | | |
| External | Security advisors | | | | | |
| External | Regulators | | | | | |
| External | Integration partners | | | | | |

## RACI (roles × work packages)
| Work package / deliverable | PM | AM | Tech Lead | Dev | Design | Analyst | QA |
|----------------------------|----|----|-----------|-----|--------|---------|----|

## Staffing, Development & Physical Resources
- Staffing approach, on/off-boarding, ramp:
- Team development:
- Environments / licences / tooling (see Tools & Technology):
- Resource performance management:

*Version | Date | Author | Status*
```

---

## Run log

Every run appends a row to **`_process/pm-resourceplan-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-resourceplan

**Project:** <project name>
**Last run:** <YYYY-MM-DD> · **Mode:** <mode> · **Unattended:** yes | no

| Step | Name | Status | Run mode | Inputs (source) | Output | Timestamp | Notes |
|------|------|--------|----------|-----------------|--------|-----------|-------|
```

- One row per step or mode actually performed, numbered on from the last row.
- **Status** is `Done` only when the output was written. Otherwise use `Skipped (missing input)`,
  `Skipped (already done)`, `Simulated-input` or `Failed`, with the reason in **Notes**.
- **Output** is the path written (or `—`), and **Timestamp** is the date and time.
- Update **Last run**, and write the row even if the run stops part-way.

`pm-maturityassessment` scores **9.1 Plan Resource Management; 9.2 Estimate Activity Resources** from these rows — a run with no row counts as manual work, however good its output.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.

---

## Notes on judgement

- **Authoritative source first.** A contract or SOW that names the team beats a derived one —
  use it; don't reinvent the team the client already agreed.
- **Best practice is a default, not a fact.** When you derive the team from the WBS and
  architecture, say so and get it confirmed.
- **Roles come from the work.** Every role should map to work packages in the WBS or the
  architecture — don't add a role with nothing to own, or leave work with no owner.
- **One Accountable per RACI row.** Consult widely, but a single owner is accountable.
- **Keep commercials out.** Reference rates and day-counts as "see commercials", never values.
