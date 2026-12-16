---
name: "pm-procurementplanning"
description: "Run Plan Procurement Management interactively — a chained sub-skill of pm-planning that runs a yes/no procurement-strategy interview (material vs non-material resources, timing, expertise, hosting, licenses, tools), optionally links existing contracts, and produces a single PMBOK Procurement Management Plan, then updates the Procurement section of the Project Management Plan (and the Resource Management Plan if resources are procured). Produces a Markdown deliverable in 02-Planning. Use when the user says 'plan procurement', 'procurement management plan', 'procurement plan', 'do we need to buy anything', or when pm-planning reaches the Procurement knowledge area."
---

# PM — Plan Procurement Management (pm-procurementplanning)

A **chained sub-skill of `pm-planning`**. It runs the PMBOK process **12.1 Plan Procurement Management** — deciding *what* (if anything) will be bought from outside the project, *how* it will be contracted, and *when* it is needed — and produces a **single Procurement Management Plan document**.

It is invoked in two ways:

1. **From Planning (chained)** — `pm-planning` calls it when work reaches the **Procurement** knowledge area.
2. **Directly** — the user asks for a procurement plan for an already-initiated project.

Reference: PMBOK Guide 6th Ed. process **12.1 Plan Procurement Management**; *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), **Form 2.36 Procurement Management Plan** and **Form 2.37 Source Selection Criteria** (folded into the single output document here).

**Where things live:**
- The plan is saved to **`02-Planning/Procurement-Management-Plan.md`** (the single output).
- Its summary is written into the **`## Procurement`** section of `02-Planning/Project-Management-Plan.md`.
- **If** any resources are procured, a note is also added to the **`## Resource`** section of `02-Planning/Project-Management-Plan.md` (and to `02-Planning/Resource-Management-Plan.md` if it exists), so resourcing inherits the buy decisions.

## Show your work

Narrate the sequence so the user always knows where they are:
- Announce each step on its own line, e.g. `▶ Step 1 — Procurement strategy interview`.
- As you work, call out the sub-step (e.g. "Now confirming contract type for the external agency…").
- After writing, confirm what changed and where, e.g. `✓ Saved 02-Planning/Procurement-Management-Plan.md`, then name the next step or hand-off.

---

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`** (the PM run controller). It loads/creates the run-log at `_process/pm-procurementplanning-run-log.md`, decides the run mode (only-not-done / from-first / from-step N), narrates step start/finish, and resolves each step's inputs (folder → connector → simulate → ask-30s → skip) so the process can run start-to-finish unattended. Honor any run parameter passed in (e.g. "rerun step 2"). This skill's steps below are the ordered step list the controller drives.

---

## Inputs

Gather these before drafting. Offer to pull any of them from the read connector (email / Teams / SharePoint) rather than asking the user to retype, and confirm the **project name** first.

- **Project Charter** — `01-Initiating/Project-Charter.md` (objectives, high-level resources, budget authority). Read if present.
- **Scope baseline / WBS** — `02-Planning/WBS.md`, `Project-Scope-Statement.md` (what has to be delivered → what may need buying).
- **Resource Management Plan / requirements** — `02-Planning/Resource-Management-Plan.md` (roles and skills the project needs).
- **Risk Register** — `04-Monitoring/Risk-Register.md` (risks that argue for/against buying vs building).
- **Existing procurement contracts / agreements** — any already-signed contracts, SOWs, MSAs, POs, or quotes. **Link these** in the plan (file path on the folder, or a connector reference) rather than re-keying their terms.

If an input is missing, note the gap and proceed with what exists — mark any resulting field *To be confirmed* rather than inventing it.

---

## How to run this skill

1. **Call `pm-runcontroller`** (above); confirm the **project name**; check whether `02-Planning/Procurement-Management-Plan.md` already exists — never overwrite silently, offer to update.
2. **Step 1 — Procurement strategy interview** (the yes/no questionnaire below). Capture answers into a working procurement item list.
3. **Step 2 — Draft the Procurement Management Plan** (single document) from the answers and the PMBOK template. Show the draft and **ask the user to confirm or edit** before saving.
4. **Step 3 — Update the PMP `## Procurement` section.**
5. **Step 4 — If resources are procured, note it in the Resource Management Plan** section (PMP `## Resource`, and `Resource-Management-Plan.md` if present).
6. **Close** — confirm the artifacts, list any linked contracts, and hand back to `pm-planning`.

For the process: **Inputs → Interview → Plan → PMP/Resource updates.**

---

## Step 1 — Procurement strategy interview

**Knowledge area:** Procurement Management. **Process:** 12.1 Plan Procurement Management.

Ask these as **yes/no** questions, in order. Use short follow-ups only where a "yes" opens a branch. Keep it conversational — you may batch related questions. Record every answer; each "yes" becomes one or more **procurement items** with: *what · type (material/non-material) · when (stage) · scale/qty · already-contracted? (link) · preferred contract type · est. value band · make-or-buy rationale*.

### Q1 — Gate: is there any procurement at all?
**"Do you need to procure any material or non-material resources for this project?"** (Y/N)
- **Material** = physical goods/hardware/equipment/facilities. **Non-material** = services, expertise, licenses, hosting, cloud.
- **If NO** → record *No external procurement required — make/in-house*. Skip to Step 2 and produce a short plan stating make-or-buy = **make**, then still update the PMP `## Procurement` section (as "none"). Do **not** touch the Resource plan.
- **If YES** → continue.

### Q2 — Timing: when in the project are they needed?
**"At what stage(s) of the project are these needed?"** Ask Y/N for each:
- **Requirements / Design** (Y/N)
- **Execution / Delivery** (Y/N)
- **Closure / Handover** (Y/N)
Record the stage(s) against each item; this drives the procurement timetable and coordination with the schedule.

### Q3 — Prior procurement
**"Have you already procured any of these resources?"** (Y/N)
- **If YES** → for each already-procured item, ask to **link the existing contract/agreement** (file path on the folder, or connector reference). Mark its status *In place* and capture contract type and dates if known. These items are reported but not re-tendered.

### Q4 — Expertise / people (non-material)
**"Are you procuring expertise or people?"** (Y/N) — if YES, branch:
- **Q4a — From another (internal) department?** (Y/N) → internal transfer/charge-back, **not** an external contract; flag for the Resource plan, not source selection.
- **Q4b — External freelancers / independent contractors?** (Y/N) → typically Time & Materials; capture roles, day-rate band, IR35/worker-status note if relevant.
- **Q4c — External agencies / consultancies?** (Y/N) → typically Fixed-Price or T&M SOW under an MSA; capture scope, deliverables, selection criteria.

### Q5 — Hosting / infrastructure
**"Do you need to procure hosting or infrastructure?"** (Y/N) — if YES, branch:
- **Q5a — Cloud hosting?** (Y/N) → provider(s), consumption vs committed-spend, environment count; usually a subscription/consumption agreement.
- **Q5b — On-prem hardware / hosting?** (Y/N) → servers/network/facility, capex vs opex, lead time; usually Fixed-Price purchase + support contract.

### Q6 — Software licenses
**"Do you need to procure software licenses?"** (Y/N) → products, seats/scale, term (perpetual/subscription), renewal owner.

### Q7 — Other tools / equipment / materials
**"Do you need any other tools, equipment, or materials?"** (Y/N) → test devices, data sets, lab/materials, specialist tooling.

### Q8 — Anything else
**"Any other procurement needs not covered above?"** (Y/N + free text) → capture as additional items.

At the end of the interview, **play back the procurement item list** for confirmation before drafting.

---

## Step 2 — Draft the Procurement Management Plan (single output)

**Purpose:** Document *how* procurement will run for this project — make-or-buy decisions, contract approach, selection criteria, timetable, roles, and the procurement item register — as one PMBOK-structured document.

**Process steps** — decide and record each with the user, then show the draft and, on confirmation, save to `02-Planning/Procurement-Management-Plan.md`.

**Procurement Management Plan template (`.md`):**

```markdown
# Procurement Management Plan — <Project Name>

**Process:** 12.1 Plan Procurement Management · **Delivery approach:** <Waterfall / Agile / Hybrid>
**Sources:** Project Charter · Scope/WBS · Resource requirements · Risk Register · Existing contracts

## 1. Purpose & Procurement Approach
Whether and how the project will procure from outside. One line: **Overall make-or-buy stance** = <Make / Buy / Mixed>. Summary of what is bought and why.

## 2. Make-or-Buy Decisions
| Need | Material / Non-material | Make or Buy | Rationale | Stage needed |
|------|-------------------------|-------------|-----------|--------------|
| <e.g. UX expertise> | Non-material | Buy (external agency) | No in-house skill; time-boxed | Requirements/Design |

## 3. Procurement Item Register
| ID | Item / Service | Category (Expertise-internal / Freelancer / Agency / Cloud / On-prem / License / Tool / Material / Other) | Stage(s) | Scale / Qty | Preferred contract type | Est. value band | Already contracted? (link) | Status |
|----|----------------|--------|----------|-------------|-------------------------|-----------------|----------------------------|--------|
| P-01 | | | | | | | | Planned / In place |

## 4. Contract Types & Rationale
Which contract types apply and when: **Fixed-Price (FP/FFP)** for well-defined scope; **Time & Materials (T&M)** for freelancers/uncertain effort; **Cost-Reimbursable** for evolving scope; **Subscription/Consumption** for cloud & licenses. Note risk allocation per type.

## 5. Source Selection Criteria (Form 2.37)
How sellers are evaluated — e.g. capability, relevant experience, price/TCO, delivery timeline, security/compliance, cultural fit, references. Weighting or pass/fail per criterion. (Skip for internal transfers and already-signed contracts.)

## 6. Procurement Documents
Which instruments are used: RFI / RFP / RFQ / IFB / SOW / PO / MSA. Standardized templates and where they live.

## 7. Timetable & Coordination
Procurement milestones mapped to project stages (Requirements/Design, Execution, Closure) and to the schedule and cost baselines. Lead times (esp. on-prem hardware, agency onboarding).

## 8. Roles, Responsibilities & Authority
| Activity | Owner | Approver / Signature authority |
|----------|-------|-------------------------------|
| Raising requisitions | | |
| Seller selection | | |
| Contract signature | | |
| Vendor/contract management | | |

## 9. Existing / Linked Contracts
| Contract | Seller | Covers (item ID) | Type | Start–End | Link |
|----------|--------|------------------|------|-----------|------|
| | | | | | <path or connector ref> |

## 10. Constraints, Assumptions & Potential Issues
Budget ceilings, mandated suppliers/frameworks, security/compliance constraints; assumptions (availability, lead times); procurement-specific potential issues (single-source, FX, worker-status/IR35) — citing any related registered risk.

## 11. Procurement Metrics & Close-out
How performance is measured (on-time, on-budget, quality/SLA) and how procurements are administered and closed (hand-off to `pm-executing` Conduct Procurements, `pm-monitoring` Control Procurements, `pm-closing` Close Procurements).

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Procurement-Management-Plan.md` (single document). If Q1 = NO, produce a one-section version stating make-or-buy = **make / in-house**, register empty, and no seller activity.

---

## Step 3 — Update the Project Management Plan `## Procurement` section

**Purpose:** Keep the integrating document current — the PM plan references each subsidiary plan.

**Process steps**
1. Open `02-Planning/Project-Management-Plan.md` (if it does not exist, note `pm-planning` owns it; create a stub with a `## Procurement` heading or hold the summary until it exists — ask the user).
2. Add or refresh a **`## Procurement`** section using the block below — a short summary that **points to** the full plan; do not duplicate it.
3. Show the change and save.

**Procurement summary block (paste into the PMP):**

```markdown
## Procurement

**Approach.** Procurement is planned per the Procurement Management Plan (process 12.1). Overall make-or-buy stance: <Make / Buy / Mixed>.

**What is procured.** <e.g. external UX agency (Design), cloud hosting (Execution), 3 software licenses>. Items needed at: <stages>.

**Contracting.** Contract types: <FP / T&M / Subscription>. Selection criteria and timetable in the full plan.

**Linked contracts.** <list or "none yet">.

**Full plan:** `02-Planning/Procurement-Management-Plan.md`. Executed via Conduct Procurements (`pm-executing`), controlled via Control Procurements (`pm-monitoring`), closed via Close Procurements (`pm-closing`).
```

---

## Step 4 — If resources are procured, note it in the Resource Management Plan

**Trigger:** any procurement item that supplies **people/expertise or resources** (Q4 internal transfer, Q4b freelancers, Q4c agencies, and any material resource that a team member depends on).

**Purpose:** Resource planning must reflect that some capacity comes from outside the project, with different availability, onboarding, and cost treatment.

**Process steps**
1. Add/refresh a **procurement note** in the **`## Resource`** section of `02-Planning/Project-Management-Plan.md`, and — if `02-Planning/Resource-Management-Plan.md` exists — append the same note there (do not overwrite existing content).
2. Capture, per procured resource: role/skill, source (internal dept / freelancer / agency), when needed, onboarding lead time, and cost basis (internal charge / day-rate / SOW).
3. Show the change and save.

**Resource procurement note (paste into `## Resource` / Resource-Management-Plan.md):**

```markdown
### Procured resources (from Procurement Management Plan)
| Role / Skill | Source (Internal dept / Freelancer / Agency) | Stage needed | Onboarding lead time | Cost basis | Procurement item ID |
|--------------|----------------------------------------------|--------------|----------------------|-----------|---------------------|
| | | | | | P-0x |

*Some project capacity is procured externally — see `02-Planning/Procurement-Management-Plan.md`.*
```

If **no** resources are procured (only material goods, licenses, or hosting with no human dependency), **skip this step** and say so.

---

## Chaining summary

- **Planning → here:** `pm-planning` calls this skill at the Procurement knowledge area; `pm-runcontroller` drives the steps.
- **Here → Planning:** hands back the single Procurement Management Plan; PMP `## Procurement` (and `## Resource` when relevant) refreshed.
- **Here → Executing / Monitoring / Closing:** the plan names `pm-executing` (Conduct Procurements), `pm-monitoring` (Control Procurements), and `pm-closing` (Close Procurements) as the downstream owners.
- **Here → Risk / Change:** procurement risks cross-reference the Risk Register; contract changes route through `pm-changecontrol`.

## Completion checklist

- [ ] `pm-runcontroller` called at start; run-log at `_process/pm-procurementplanning-run-log.md` updated
- [ ] Project name confirmed; existing plan checked (no silent overwrite)
- [ ] Q1 gate answered; if NO, a make/in-house plan produced and PMP `## Procurement` = none
- [ ] Interview completed (timing, prior procurement, expertise, hosting, licenses, tools, other); item list played back and confirmed
- [ ] Any existing contracts **linked** (path or connector ref), not re-keyed
- [ ] Single document saved to `02-Planning/Procurement-Management-Plan.md`
- [ ] PMP `## Procurement` section added/updated (points to full plan)
- [ ] If resources procured → `## Resource` / `Resource-Management-Plan.md` note added; else skipped and stated
- [ ] Handed back to `pm-planning`

Each deliverable ends with `Version | Date | Author | Status`. Update-in-place rather than overwriting when a plan already exists.
