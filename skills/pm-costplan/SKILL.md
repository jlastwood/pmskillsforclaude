---
name: "pm-costplan"
description: "Plan project costs: capture the cost goals and constraints, apply the rate card to the resource plan, add non-labour recurring costs, and set the time-phased cost baseline (BAC and PV) with reserves and tolerances. A chained sub-skill of pm-planning, run after resource planning; pm-costreport then tracks actuals against it. Use when the user says 'cost plan', 'cost goals', 'budget constraints', 'cost baseline', 'assign costs', 'rate card', 'plan the budget', 'run pm-costplan', or when pm-planning reaches Cost."
---

# PM Cost Plan

Captures what the project **is allowed to spend and why**, then builds the cost baseline from the
resources and their effort. Run **in planning, after resource planning**. Tracking actuals
against it belongs to **`pm-costreport`** (monitoring and control).

**PMBOK processes owned:** 7.1 Plan Cost Management, 7.2 Estimate Costs, 7.3 Determine Budget.

**Cost figures are internal only.** Keep them out of client-facing documents — reference them
as "see commercials" there. Deliverables save to `02-Planning/`.

---

## Step 1 — Cost goals and constraints

Ask these first. Pre-fill from the Charter, contract or SOW (via `pm-redact`) and show the
source. Do not answer for the user; mark anything unknown **TBC** with an owner.

**Goals**
1. What is the cost target for the project, and is it a target or a hard ceiling?
2. What must the money achieve (the outcome or return the sponsor expects)?
3. When cost conflicts with scope, time or quality, which gives way first?

**Constraints**
4. Funding source, amount approved, and any limit by period, phase or fiscal year?
5. Contract type (fixed price, time and materials, capped) and any payment milestones?
6. Mandated rates, suppliers, currency, taxes or procurement rules?
7. Contingency and management reserve: how much, and who may release it?
8. Tolerances: what variance, CPI or SPI is acceptable, and when must it be escalated?
   (Default: green ≥ 0.95, amber 0.85 to under 0.95, red < 0.85.)
9. Who approves the budget and any overrun, and how often is cost reported (weekly, monthly)?

| ID | Type (Goal / Constraint) | Statement | Value / limit | Source | Owner | Status |
|---|---|---|---|---|---|---|

---

## Rate card (default)

Cost is per **hour**, in the project's cost units. Apply these default rates unless a specific
rate is supplied (contract/SOW rate overrides the card):

| Resource class | Rate / hour |
|----------------|-------------|
| **Senior & managerial** (Project Manager, Account Manager, Technical Lead, Team Lead, architect, senior consultant/developer/analyst/designer, specialist) | **100** |
| **Intermediate** (standard developer, analyst, designer, QA, trainer, junior and all other delivery roles) | **50** |

Classify each resource from the resource plan as **Senior & managerial** or **Intermediate** and
apply the rate. Two classes, not three — if a role sits on the boundary, decide it once, record
the decision in the plan, and apply it consistently.

## Cost models per resource

Each resource is one of two costed types — **or** a client resource that carries no project
cost. Set this per resource:

> **Client resources have zero cost to the project.** Anyone on the **Client** tier of the
> resource plan / Roster (process owners, SMEs, employees/staff/users, Business PM, client
> support) is paid by the client, not the project — cost them at **0**. Include them in the
> resource plan and Roster for coordination, RACI, and scheduling, but exclude them from the
> cost baseline (BAC), PV, and AC. Never apply a rate-card rate or a salary factor to a client
> resource.

### 1. Hourly / billable resource (bills per hour)
- **Planned cost** = rate × **planned effort hours** (from the estimates / work-package plan;
  1 day = 8 hours).

### 2. Material resource — an employee (costed as a monthly factor of salary)
An employee is not billed hourly; a **factor of their monthly salary** is charged to the
project based on how much of their week is allocated to it.

- **Allocation → factor:** hours/week on the project ÷ full working week (40 hours).
  *Example: assigned **2 days/week = 16 hours/week** → 16 ÷ 40 = **40%**, so **40% of the
  employee's monthly salary** is charged to the project each month they're allocated.*
- **Planned cost** = monthly factor × monthly salary × number of project months allocated.

(1 day = 8 hours; a full week = 5 days = 40 hours — adjust if the project uses different
working-time assumptions and state it.)

### 3. Non-labour recurring costs (hosting and licences)

Beyond people, the project carries **recurring monthly costs** for the environments and licences
it runs on. Apply these defaults unless a quote or contract supplies the real figure (a supplied
figure always overrides the card):

| Item | Default rate | Basis |
|---|---|---|
| **Hosting / environments** | **200 per month** | Flat monthly charge for the project's environments |
| **Software licences** | **50 per month per user** | Charged per licensed user, per month |

- **Planned cost (hosting)** = 200 × **number of project months** (from the schedule baseline —
  start to planned end, including any hypercare or support tail).
- **Planned cost (licences)** = 50 × **number of licensed users** × **number of months** they hold
  the licence. Take the user count from the Charter or the Roster; state which, and whether the
  count ramps (users are often licensed from go-live, not from project start — count only the
  months they are actually licensed).

> **Check who pays before adding these to the baseline.** Hosting and licences are frequently
> **billed directly to the client** and separately from implementation services — in which case
> they follow the same rule as client resources: **cost them at 0 to the project**, and record
> them as a client-borne cost noted for visibility, not in the project's BAC, PV or AC. Ask once,
> record the answer in the Cost Management Plan, and keep the two apart in the baseline table.

---

## How to run

1. Confirm the **project name**; complete **Step 1** (goals and constraints).
2. Read the **resource plan** (`02-Planning/Resource-Management-Plan.md`), **effort estimates**
   (`02-Planning/Effort-Estimates.md`) and **schedule**. Read a contract/SOW via `pm-redact`
   if it sets rates.
3. **Classify each resource**, set its type (hourly/billable, material/employee, or client at
   zero cost) and its rate or salary and allocation.
4. **Compute planned cost**, roll up to **BAC**, add reserves, and **time-phase** it across the
   schedule to give PV by period.
5. **Compare BAC plus reserve with the cost goal and constraints.** If it does not fit, say so
   and show the options (scope, time, resource mix, funding). The user decides.
6. Save the deliverables, ask for approval and hand back to `pm-planning`. Once approved, changes
   to the baseline go through `pm-changecontrol`.

## Deliverables & template

Outputs: `02-Planning/Cost-Management-Plan.md` (goals and constraints table, tolerances,
reserves, approvers, reporting cadence, who pays what), `02-Planning/Cost-Baseline.md` (and
`Activity-Cost-Estimates.md` if costing at activity level).

```markdown
# Cost Baseline — <Project Name>   (INTERNAL — do not share externally)

**Rate card:** Senior & managerial 100/hr · Intermediate 50/hr. Working time: 1 day = 8h, week = 40h.
**Non-labour:** Hosting 200/month · Licences 50/month/user. State whether each is project-borne or client-borne.

## Resource costs
| Resource / Role | Class (Senior&Mgmt / Intermediate) | Type (Hourly / Material / Client) | Rate/hr or Salary+Alloc | Planned effort (hrs) or Months × factor | Planned cost |
|-----------------|---------------------------|-----------------------------------|--------------------------|------------------------------------------|--------------|
| Project Manager | Senior & managerial | Hourly | 100/hr | | |
| Technical Lead | Senior & managerial | Hourly | 100/hr | | |
| Developer | Intermediate | Hourly | 50/hr | | |

## Non-labour costs
| Item | Basis | Rate | Qty | Months | Planned | Actual | Borne by |
|---|---|---|---|---|---|---|---|
| Hosting / environments | Per month | 200 | 1 | | | | Project / Client |
| Software licences | Per user per month | 50 | <users> | | | | Project / Client |

*Client-borne rows are recorded for visibility and excluded from BAC, PV and AC.*
| Employee (SME) | — | Material | Salary [see commercials], 2 days/wk = 40% | months × 40% | |
| Process owner (Client) | — | Client | n/a | n/a | 0 |

**BAC (total planned cost):** <sum>  · **Contingency reserve:** <amount>  · **Budget:** BAC + reserve

## Time-phased baseline
| Period | Planned cost in period | Cumulative PV |
|--------|------------------------|---------------|

## Fit to goals
| Goal / constraint ID | Limit | Baseline position | Fits? |
|----------------------|-------|-------------------|-------|

*Version | Date | Author | Status*
```

---

## Run log

Every run appends a row to **`_process/pm-costplan-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-costplan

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

`pm-maturityassessment` scores **7.1 Plan Cost Management; 7.2 Estimate Costs; 7.3 Determine Budget** from these rows — a run with no row counts as manual work, however good its output.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.

---

## Notes on judgement

- **Goals before numbers.** The baseline is judged against what the sponsor will accept.
- **Rate card is the default, contract wins.** Note which rate applies to each resource.
- **Two models, don't mix them.** Never bill an employee's hours at a card rate, and never apply
  a salary factor to a billable contractor.
- **Client resources are zero cost.** Leave them out of BAC and PV.
- **Cost is internal.** Keep figures out of client-facing artefacts.
