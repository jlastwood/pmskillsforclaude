---
name: "pm-requirements"
description: "Run Plan Requirements Management + Collect Requirements interactively — a chained sub-skill of pm-planning. Solicits requirements (from an uploaded requirements document, or elicited from the in-scope/out-of-scope statement with the model adding detail) via workshops, interviews, and surveys into a BRD; sets categories and MoSCoW prioritization (must-have vs optional); builds a numbered PRD grouped into work packages with a traceability matrix; and produces the Requirements Management Plan defining the process owner and experts, the in-scope change process, and how requirements are delivered, verified, and accepted. Produces Markdown deliverables in 02-Planning. Use when the user says 'requirements management plan', 'collect requirements', 'gather requirements', 'build the BRD', 'build the PRD', 'requirements traceability', or when pm-planning reaches the Requirements area."
---

# PM — Plan Requirements Management & Collect Requirements (pm-requirements)

A **chained sub-skill of `pm-planning`**. It runs the PMBOK processes **5.1 Plan Scope Management (Requirements Management Plan portion)** and **5.2 Collect Requirements** — soliciting the requirements, documenting them, categorising and prioritising them, making them traceable, and defining *how* they will be managed, changed, delivered, verified, and accepted. It is normally run **once** during planning, and re-run only when requirements are re-baselined.

It is invoked in two ways:

1. **From Planning (chained)** — `pm-planning` calls it in the **Scope** knowledge area, after Plan Scope Management (`pm-scopeplan`) and alongside Define Scope, before Create WBS (requirements feed the WBS and the scope baseline).
2. **Directly** — the user asks to collect requirements or build the Requirements Management Plan / BRD / PRD for an already-initiated project.

Reference: PMBOK® Guide 6th Ed. **5.1 Plan Scope Management** and **5.2 Collect Requirements**; *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), **Form 2.3 Requirements Management Plan**, **Form 2.4 Requirements Documentation**, **Form 2.5 Requirements Traceability Matrix**.

**Where things live (all in `02-Planning/`):**
- **`Requirements-Management-Plan.md`** — the *how*: owner, experts, prioritization scheme, in-scope change process, traceability approach, and delivery/verification/acceptance rules.
- **`Business-Requirements-Document.md`** (BRD) — the business needs and objectives gathered in solicitation.
- **`Product-Requirements-Document.md`** (PRD) — the numbered requirements list, each with an ID, category, priority, and work-package grouping.
- **`Requirements-Traceability-Matrix.md`** (RTM) — requirement → source → work package/deliverable → verification → acceptance.
- Its summary is written into the **`## Requirements`** section of `02-Planning/Project-Management-Plan.md`.

## Show your work

Narrate the sequence so the user always knows where they are:
- Announce each step on its own line, e.g. `> Step 1 - Collect requirements`.
- As you work, call out the sub-step (e.g. "Now categorising and applying MoSCoW priority...").
- After writing, confirm what changed and where, e.g. `Saved 02-Planning/Product-Requirements-Document.md`, then name the next step or hand-off.

---

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`** (the PM run controller). It loads/creates the run-log at `_process/pm-requirements-run-log.md`, decides the run mode (only-not-done / from-first / from-step N), narrates step start/finish, and resolves each step's inputs (folder -> connector -> simulate -> ask-30s -> skip) so the process can run start-to-finish unattended. Honor any run parameter passed in (e.g. "rerun step 3"). This skill's steps below are the ordered step list the controller drives.

---

## Inputs

Gather these before drafting. Offer to pull any of them from the read connector (email / Teams / SharePoint) rather than asking the user to retype, and confirm the **project name** first.

- **Project Charter** — `01-Initiating/Project-Charter.md` (objectives, high-level scope, acceptance requirements).
- **Scope Statement / in-scope & out-of-scope** — `02-Planning/Project-Scope-Statement.md` and the Scope Management Plan (`pm-scopeplan`). The **primary elicitation source** when no requirements document is supplied — requirements are elaborated from what is in scope, and out-of-scope items become explicit exclusions.
- **Uploaded requirements document(s)** — any BRD, SOW, requirements spreadsheet, RFP response, or feature list the user drops in. If present, this is the primary solicitation source (see Step 1, mode A).
- **Stakeholder Register** — `01-Initiating/Stakeholder-Register.md` (who to interview/survey, who owns requirements, who accepts them).
- **Discovery / workshop notes** — decisions, open questions, assumptions (offer to pull from the read connector, or process a Teams call via `pm-transcripts` first).

If an input is missing, note the gap and proceed with what exists — mark any resulting field *To be confirmed* rather than inventing it. Where the model adds detail (mode B below), mark those requirements clearly as **model-elaborated, needs confirmation**.

---

## How to run this skill

1. **Call `pm-runcontroller`** (above); confirm the **project name**; check whether the requirements artifacts already exist — never overwrite silently, offer to update.
2. **Step 1 — Collect requirements** (solicitation): choose the mode (upload a document, or elicit from the in/out-of-scope statement) and gather via workshops, interviews, and surveys → **BRD**.
3. **Step 2 — Categorise & prioritise**: set requirement categories and MoSCoW priority (must-have vs optional).
4. **Step 3 — Build the PRD**: numbered requirements list with category, priority, and **work-package grouping**; plan traceability.
5. **Step 4 — Requirements Traceability Matrix**: link each requirement to source, work package/deliverable, verification, and acceptance.
6. **Step 5 — Draft the Requirements Management Plan**: process owner and experts; **in-scope change process**; how requirements are delivered, verified, and accepted.
7. **Step 6 — Build the Test Plan and test cases**: turn the acceptance criteria into demo-run and user-executed test cases, scheduled by work package, with the environments and roles that run them.
8. **Step 7 — Update the PMP `## Requirements` section.**
9. **Close** — confirm the artifacts and hand back to `pm-planning` for Create WBS (scope baseline).

For the process: **Inputs -> Collect -> Categorise/Prioritise -> PRD + Traceability -> Requirements Management Plan -> Test Plan -> PMP update.**

---

## Step 1 — Collect requirements (solicitation)

**Process:** 5.2 Collect Requirements. **Form:** 2.4.

**Purpose:** Produce a business-level statement of what the project must satisfy (the **BRD**), gathered from stakeholders and scope. Pick the solicitation mode with the user:

**Mode A — the user uploads a requirements document.** Read the uploaded BRD / SOW / requirements list / feature spec. Parse it into discrete requirement statements; de-duplicate; flag ambiguous or conflicting items for the user rather than resolving silently. Keep the source reference against each requirement (for traceability in Step 4).

**Mode B — elicit from scope, with the model adding detail.** When no requirements document exists, start from the **in-scope / out-of-scope** statement (`Project-Scope-Statement.md`, or ask the user for it). For each in-scope area, the model **proposes candidate requirements** — elaborating the scope line into concrete, testable requirement statements — and turns each out-of-scope line into an explicit **exclusion**. Present these as a draft for the user to confirm, edit, or reject. **Mark every model-elaborated requirement as needs-confirmation** until the user validates it; never present model-added detail as agreed fact.

**Elicitation techniques** (record which were used, against each requirement's source):
- **Workshops** — facilitated group sessions (offer to process a Teams workshop transcript via `pm-transcripts`).
- **Interviews** — 1:1 with named stakeholders/SMEs from the register.
- **Surveys** — structured questionnaires where the audience is large or distributed.

**Process steps**
1. Confirm the mode (A, B, or a mix). In a mix, uploaded requirements take precedence; scope-elicited ones fill the gaps.
2. Gather/parse requirements; capture for each: statement, business rationale, source (document / workshop / interview / survey / scope line), and raising stakeholder.
3. Record assumptions, constraints, and open questions surfaced during solicitation.
4. Draft the **BRD** from the confirmed business needs; show it and, on confirmation, save to `02-Planning/Business-Requirements-Document.md`.

**BRD template (`.md`):**

```markdown
# Business Requirements Document (BRD) - <Project Name>

**Process:** 5.2 Collect Requirements · **Form:** 2.4
**Solicitation mode:** <Uploaded document / Elicited from scope / Mixed>
**Techniques used:** Workshops · Interviews · Surveys
**Sources:** Charter · Scope Statement · <uploaded doc(s)> · Workshop(s)/Interview(s)/Survey(s)

## 1. Business Context & Objectives
The business problem/opportunity and the objectives the requirements must satisfy.

## 2. Business Needs (requirement themes)
| Need ID | Business need | Rationale | Source | Raised by |
|---------|---------------|-----------|--------|-----------|
| BN-01 | | | | |

## 3. In Scope / Out of Scope (from Scope Statement)
- **In scope:** <areas the requirements elaborate>
- **Out of scope (exclusions):** <out-of-scope lines carried through as explicit exclusions>

## 4. Assumptions, Constraints & Open Questions
Captured during solicitation; the authoritative list is `Assumption-and-Constraint-Log.md`.

## 5. Model-Elaborated Items Needing Confirmation
<any requirement the model proposed from scope, flagged for stakeholder validation>

## 6. Actors & Roles
The people/roles that act in the processes (who does what). Capture each actor, their role,
and whether internal or external.
| Actor / Role | Internal / External | What they do in the process |
|--------------|---------------------|-----------------------------|

## 7. Processes
Each business process the solution supports. For each, **note whether the process is unique
to this client or similar to the product's default process** — a default-fit process is
low-risk configuration; a unique process is customisation/design effort and a potential issue.
| Process | Actors involved | Unique vs product-default | Notes (fit / gap) |
|---------|-----------------|---------------------------|-------------------|

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Business-Requirements-Document.md`.

---

## Step 2 — Categorise & prioritise

**Purpose:** Make the requirement set navigable and decision-ready by grouping requirements into **categories** and assigning a **priority** so must-haves are unambiguous and optional items can be dropped or deferred without derailing delivery.

**Process steps**
1. **Set requirement categories** — a small, project-appropriate scheme (e.g. Functional, Non-functional/Quality, Data, Integration, Security/Compliance, Reporting, UX, Operational). Agree the list with the user; every requirement gets exactly one primary category.
2. **Assign priority using MoSCoW:**
   - **Must have** — required for a viable delivery; the project fails its objective without it.
   - **Should have** — important but not vital; painful to omit, has a workaround.
   - **Could have** — **optional**; included if capacity allows, first to be dropped under pressure.
   - **Won't have (this time)** — explicitly deferred/excluded; recorded so it isn't silently reintroduced.
3. State the **must-have vs optional** split plainly — the must-have set defines the minimum acceptable delivery; Should/Could are the flex.
4. Record the priority owner (who arbitrates priority disputes — normally the process owner from Step 5).

**Output:** category + priority applied to each requirement (carried into the PRD in Step 3).

---

## Step 3 — Build the PRD (numbered requirements, grouped into work packages)

**Purpose:** Turn the business needs into an implementable, numbered requirements list — the **PRD** — where each requirement is discrete, testable, categorised, prioritised, and **grouped into a work package** so it maps cleanly onto the WBS and delivery.

**Process steps**
1. Convert each business need/feature into one or more **atomic requirements**, each with a unique ID (e.g. `REQ-001`).
2. Assign to each: **category** (Step 2), **priority** (MoSCoW), **acceptance criteria** (how "done" is judged), and **verification method** (test / demo / inspection / review).
3. **Group requirements into work packages** — a work package bundles related requirements that will be delivered together (this is the hand-off to the WBS; a work package ≈ a WBS deliverable). Name/number the work packages.
4. **Plan for traceability** — ensure each requirement carries its source (from Step 1) and its work package so the RTM (Step 4) can link requirement → source → deliverable → test → acceptance end to end.
5. **Capture the delivery dimensions** as their own PRD sections (below) — and, where they imply build/effort, as requirements grouped into work packages:
   - **Integration requirements (a separate section).** For each integration with an external system: what system, what information is shared, and the mode — **automatic vs manual**, and **one-way vs two-way** (and which direction).
   - **Brand & tone.** Is there a **brand book / style guide** and **tone-of-voice** guidance to follow? Capture it or note its absence.
   - **Design.** Are **designs** needed — **user interfaces, wireframes, UX and/or UI**? Note which, and who produces/approves them.
   - **Data migration.** Is this a **system replacement or an upgrade**, and **how will data be transferred** (tooling, mapping, cleansing, cutover)? Note potential volume/quality issues.
   - **User guide, help & training.** What **user documentation, in-product help, and training** are required, for which audiences?
   - **Go-live & transfer to operations.** How does it go live, and **is the system handed over to a different operations team**? Capture the handover/run-support arrangement.
6. Show the PRD; on confirmation, save to `02-Planning/Product-Requirements-Document.md`.

**PRD template (`.md`):**

```markdown
# Product Requirements Document (PRD) - <Project Name>

**Process:** 5.2 Collect Requirements · **Form:** 2.4 (requirements list)
**Categories:** <list> · **Priority scheme:** MoSCoW

## Requirements
| Req ID | Requirement (statement) | Category | Priority (M/S/C/W) | Work package | Acceptance criteria | Verification method | Source | Status |
|--------|-------------------------|----------|--------------------|--------------|---------------------|---------------------|--------|--------|
| REQ-001 | | | Must | WP-1 | | Test | Workshop 2026-… | Draft |
| REQ-002 | | | Could (optional) | WP-1 | | Demo | Scope (model-elaborated) | Needs confirmation |

## Work Packages
| WP ID | Work package | Requirements included | Notes |
|-------|--------------|-----------------------|-------|
| WP-1 | | REQ-001, REQ-002 | |

## Must-have vs Optional summary
- **Must have (minimum viable delivery):** <count / IDs>
- **Should / Could (flex):** <count / IDs>
- **Won't have (deferred):** <count / IDs>

## Integration Requirements
External-system integrations, captured as their own section.
| Int ID | External system | Information shared | Auto / Manual | One-way / Two-way (direction) | Work package | Notes |
|--------|-----------------|--------------------|---------------|-------------------------------|--------------|-------|
| INT-01 | | | | | | |

## Design
- Designs needed? **Wireframes / UX / UI** — <which>; produced by <who>; approved by <who>.

## Brand & Tone
- Brand book / style guide: <reference or "none">. Tone of voice: <guidance>.

## Data Migration
- Replacement or upgrade? <which>. Data to transfer: <sources>. Method: <tooling / mapping / cleansing / cutover>. Potential issues: <volume / quality>.

## User Guide, Help & Training
- User documentation: <what> · In-product help: <what> · Training: <audiences & format>.

## Go-Live & Transfer to Operations
- Go-live approach: <cutover / phased>. Handed to a different operations team? <Yes/No — who>. Run-support / hypercare: <arrangement>.

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Product-Requirements-Document.md`.

---

## Step 4 — Requirements Traceability Matrix (RTM)

**Process:** 5.2 Collect Requirements. **Form:** 2.5.

**Purpose:** Guarantee every requirement is traceable from its business origin through delivery to acceptance, so nothing is built that isn't needed and nothing needed is missed.

**Process steps**
1. For each `REQ-ID` in the PRD, record: business need (BN-ID), source, work package/deliverable, design/build reference (if known), verification method, and acceptance owner.
2. Flag any requirement with **no source** (possible gold-plating) or any business need with **no requirement** (a gap).
3. Show the matrix; on confirmation, save to `02-Planning/Requirements-Traceability-Matrix.md`.

**RTM template (`.md`):**

```markdown
# Requirements Traceability Matrix - <Project Name>

**Process:** 5.2 Collect Requirements · **Form:** 2.5

| Req ID | Business need (BN) | Category | Priority | Source | Work package / Deliverable | Verification method | Acceptance owner | Status |
|--------|--------------------|----------|----------|--------|----------------------------|---------------------|------------------|--------|
| REQ-001 | BN-01 | | Must | | WP-1 | Test | <role> | Open |

## Coverage checks
- Requirements with no source (review for gold-plating): <list / none>
- Business needs with no requirement (gaps): <list / none>

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Requirements-Traceability-Matrix.md`.

---

## Step 5 — Draft the Requirements Management Plan

**Process:** 5.1 Plan Scope Management (requirements portion). **Form:** 2.3.

**Purpose:** Document *how* requirements are managed for the life of the project — ownership, the change process, and how requirements are delivered, verified, and accepted — so Steps 1–4 stay governed and current.

**Process steps** — decide and record each with the user, then show the draft and, on confirmation, save to `02-Planning/Requirements-Management-Plan.md`.

1. **Process owner & experts** — name the **requirements process owner** (accountable for the requirement set and priority arbitration) and the **subject-matter experts** consulted per category. Note the reviewers/approvers.
2. **Change process (within scope)** — how a requirement is **added, changed, or removed while staying within the approved scope baseline**: who may raise it, how impact on other requirements/work packages is assessed, who approves it, and how the PRD/RTM are versioned. Changes that alter the **scope baseline** are out of this process and route to Integrated Change Control (`pm-changecontrol`); this plan governs only within-scope requirement refinements.
3. **Delivery** — how requirements flow into delivery: work packages → WBS/schedule; iterative elaboration of Should/Could items; how requirement status is tracked (Draft → Approved → In build → Delivered → Accepted).
4. **Verification** — how each requirement is verified against its acceptance criteria (test / demo / inspection / review) and where results are recorded.
5. **Acceptance** — how completed requirements/deliverables are formally accepted, by whom (the acceptance owner from the RTM), and the evidence required. Note where `pm-acceptance` records sign-off and where Validate Scope (`pm-scopeplan`) applies.
6. **Prioritization & traceability approach** — restate the MoSCoW scheme and the requirement-numbering/traceability convention so they're governed, not ad hoc.

**Requirements Management Plan template (`.md`):**

```markdown
# Requirements Management Plan - <Project Name>

**Process:** 5.1 Plan Scope Management (requirements portion) · **Form:** 2.3
**Related artifacts:** BRD · PRD · Requirements Traceability Matrix

## 1. Purpose
How requirements are collected, analysed, documented, prioritised, traced, changed, delivered, verified, and accepted.

## 2. Roles — Process Owner & Experts
| Role | Name / Title | Responsibility |
|------|--------------|----------------|
| Requirements process owner | | Owns the requirement set; arbitrates priority |
| SMEs / experts (per category) | | Provide and validate requirements |
| Reviewers / approvers | | Approve the requirement baseline and changes |

## 3. Categories & Prioritisation
Category scheme: <list>. Priority scheme: **MoSCoW** (Must = minimum viable; Should/Could = flex; Won't = deferred). Who arbitrates priority: <process owner>.

## 4. Traceability Approach
Requirement numbering (`REQ-nnn`), grouping into work packages, and the RTM linking requirement → source → work package/deliverable → verification → acceptance.

## 5. Change Process (within scope)
How requirements are added/changed/removed **within the approved scope baseline**: who raises, how cross-impact is assessed, who approves, and how PRD/RTM are versioned. Changes affecting the **scope baseline** route to Integrated Change Control (`pm-changecontrol`), not this process.

## 6. Delivery
How requirements flow to delivery (work packages → WBS/schedule), iterative elaboration of Should/Could, and requirement status tracking (Draft → Approved → In build → Delivered → Accepted).

## 7. Verification
How each requirement is verified against acceptance criteria (test / demo / inspection / review) and where results are recorded.

## 8. Acceptance
How completed requirements/deliverables are formally accepted, by whom, and the evidence required. Sign-off recorded via `pm-acceptance`; Validate Scope per `pm-scopeplan`.

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Requirements-Management-Plan.md`.

---

## Step 6 — Build the Test Plan and test cases from the acceptance criteria

**Purpose:** Turn the acceptance criteria written in Step 3 into an executable **Test Plan**
and a **test case set**, so that every requirement has a named way of being proven before it
is accepted. This is the artefact `pm-qualityreport` reads at run time — Appendix A is its
default source for test cases and Appendix B for defects, unless the project later sets up a
DevOps/bug system.

**Inputs**
- `02-Planning/Product-Requirements-Document.md` — **acceptance criteria and work packages; the basis of every test case** `[folder: 02-Planning/Product-Requirements-Document.md] [required]`
- `02-Planning/WBS.md` and `02-Planning/Project-Schedule.md` — work packages and their delivery/demo dates `[folder: 02-Planning/WBS.md]`
- `02-Planning/Tools-and-Technology.md` — the technical environment: where testing runs, and any test-case/defect tooling `[folder: 02-Planning/Tools-and-Technology.md]`
- `02-Planning/Roles-and-Responsibilities.md`, `02-Planning/Responsibility-Assignment-Matrix.md` — who builds, runs, witnesses, and accepts `[folder: 02-Planning/Roles-and-Responsibilities.md]`
- `02-Planning/Quality-Management-Plan.md` — Definition of Done, quality gates, defect severities `[folder: 02-Planning/Quality-Management-Plan.md]`

**Sequencing note.** This skill normally runs **before Create WBS**, so the WBS, schedule,
technical environment, and roles may not exist yet. That is expected — **do not block and do
not invent them**. Build the Test Plan around the **PRD's own work-package grouping** (Step 3),
mark the schedule, environment, and role fields *To be confirmed*, and tell the user the plan
should be **re-run (rerun step 6) once the WBS, schedule, and Tools & Technology exist** so
the dates, environments, and owners fill in. A Test Plan with TBC dates is still useful; an
invented one is not.

### The delivery model this plan assumes

Iterative delivery, one work package at a time, with **two distinct execution passes over the
same acceptance criteria**:

1. **Delivery workshop / demo — run by the team.** The team demonstrates the functions
   delivered for that work package in a live, recorded demo. **The demo *is* the first
   execution of the demo test cases** — these are the cases the team runs to show the
   functions work. Per the Quality Management Plan, the demo is **Done**. Cases pass unless a
   defect is raised at the demo.
2. **User-executed verification — run by the users.** After the demo, the users execute their
   own verification of the same acceptance criteria in the test environment (the team test
   window, then client UAT), seeded from the client **master data**. This is what turns *Done*
   into a basis for **Accepted** via `pm-acceptance`.

So **each acceptance criterion normally yields at least two test cases** — one `Demo`-source
case the team runs at the workshop, and one `User/UAT`-source case the user runs afterwards.
Keep them as separate cases: they have different runners, different dates, and different
evidence, and `pm-qualityreport` counts them separately (a demo does not execute the user
cases). Add `Other`-source cases where the test approach calls for them — regression,
integration, data-migration reconciliation, or pre-go-live cross-feature testing.

**Process steps**
1. **Derive the cases.** Walk the PRD requirement by requirement. For each **acceptance
   criterion**, write the test case(s) that would prove it: a `Demo` case for the workshop and
   a `User/UAT` case for user verification, plus any `Other` case the verification method
   implies. Number them `TC-001…`, carry the `REQ-nnn` they trace to, and inherit the
   requirement's **work package**.
   - A requirement whose verification method is *inspection* or *review* still gets a case —
     the "execution" is the review, and its evidence is the reviewer's sign-off.
   - **A requirement with no acceptance criteria cannot be tested.** Flag it back to Step 3
     rather than writing a vague case; list every such requirement as a coverage gap.
2. **Group by work package and sequence them** against the schedule — each work package's
   demo date drives when its `Demo` cases execute, and the team test window / UAT period that
   follows drives its `User/UAT` cases. Where no schedule exists yet, leave the dates TBC.
3. **Set the environments** from Tools & Technology — where the demo runs, where the team test
   window runs, where client UAT runs, and how each is seeded from the **master data**.
4. **Assign the roles** from the Roles & Responsibilities / RAM: who **writes** the cases, who
   **runs** the demo cases, which users **execute** verification, who **witnesses/records**,
   who **raises defects**, and who **accepts**.
5. **Add the coverage check** — every must-have requirement traced to at least one case; list
   any requirement with no case, and any case with no requirement.
6. Show the plan; on confirmation, save to `02-Planning/Test-Plan.md`, and add the test-case
   reference to the RTM's verification column (Step 4) so traceability runs
   requirement → work package → test case → acceptance.

**Test Plan template (`.md`):**

```markdown
# Test Plan - <Project Name>

**Delivery model:** Iterative — per work package: build → **delivery workshop/demo (team-run cases = Done)** → **user-executed verification** (team test window, then client UAT) → formal acceptance via `pm-acceptance`
**Source of test cases:** the acceptance criteria in the PRD · **Quality bar:** the Definition of Done in the Quality Management Plan

## 1. Scope of Testing
What is being tested (work packages in scope), and what is explicitly not tested.

## 2. Test Levels & Approach
Unit / integration / system / demo / user verification (UAT) / regression / data-migration reconciliation. Which apply, and automated vs manual.

## 3. Environments (from Tools & Technology)
| Purpose | Environment | Seeded from | Owner |
|---|---|---|---|
| Team build & internal test | | | |
| Delivery workshop / demo | | master data | |
| Team test window (post-demo) | | master data | |
| Client UAT | | master data | |
| Pre-go-live integrated / regression | | | |

## 4. Roles & Responsibilities (from the RAM)
| Activity | Owner | Participants |
|---|---|---|
| Write test cases | | |
| Run the demo cases (delivery workshop) | | |
| Execute user verification | | |
| Record results & raise defects | | |
| Accept the work package | | |

## 5. Test Schedule by Work Package (from the WBS & schedule)
| WP | Work package | Demo date | Team test window | Client UAT | Acceptance trigger |
|----|--------------|-----------|------------------|------------|--------------------|
| WP-1 | | TBC | TBC | TBC | TBC |

## 6. Entry & Exit Criteria
Entry to demo (DoD met); exit from the test window; entry to acceptance. Per the Quality Management Plan's quality gates.

## 7. Defect Management
Severities, triage, routing (demo/UAT feedback → next available sprint; critical & blockers → current open sprint), and the correction SLA. Defects are logged in Appendix B unless a bug system is configured.

## 8. Coverage & Gaps
Must-have requirements with no test case; test cases with no requirement; acceptance criteria still to be written.

---

## Appendix A — Test Cases
| TC ID | Title | Work package | Requirement | Source | State | Executed on | Defect |
|-------|-------|--------------|-------------|--------|-------|-------------|--------|
| TC-001 | | WP-1 | REQ-001 | Demo | Draft | | |
| TC-002 | | WP-1 | REQ-001 | User/UAT | Draft | | |

- **Source:** `Demo` (run by the team at the delivery workshop) · `User/UAT` (executed by users afterwards) · `Other` (regression, integration, migration, pre-go-live)
- **State:** `Draft` · `Ready` · `Executed — Passed` · `Executed — Failed` · `Blocked`
- **Executed on:** the date. For a `Demo` case this is **the demo date** — the demo is its execution.

## Appendix B — Defects
| DEF ID | Title | Severity | Work package | Found in | State | Owner | Raised | Closed |
|--------|-------|----------|--------------|----------|-------|-------|--------|--------|
| DEF-001 | | Sev-2 | WP-1 | Demo | Open | | | |

- **Severity:** `Critical/Sev-1` · `Sev-2` · `Sev-3` · `Sev-4`
- **Found in:** `Demo` · `Team test window` · `Client UAT` · `Post-acceptance` (drives the escaped-defect metric)
- **State:** `Open` · `In progress` · `Fixed` · `Verified` · `Closed` · `Rejected`

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Test-Plan.md` (with Appendices A and B), and the RTM verification
column updated with test-case references.

---

## Step 7 — Update the Project Management Plan `## Requirements` section

**Purpose:** Keep the integrating document current — the PM plan references each subsidiary plan.

**Process steps**
1. Open `02-Planning/Project-Management-Plan.md` (if it does not exist, note `pm-planning` owns it; create a stub with a `## Requirements` heading or hold the summary until it exists — ask the user).
2. Add or refresh a **`## Requirements`** section using the block below — a short summary that **points to** the full artifacts; do not duplicate them.
3. Show the change and save.

**Requirements summary block (paste into the PMP):**

```markdown
## Requirements

**Approach.** Requirements are collected and managed per the Requirements Management Plan (processes 5.1/5.2). Solicitation: <uploaded document / elicited from scope / mixed>, via workshops, interviews, and surveys.

**Artifacts.** Business needs in the BRD; numbered, categorised, MoSCoW-prioritised requirements grouped into work packages in the PRD; end-to-end traceability in the RTM.

**Prioritisation.** MoSCoW — Must-have set = minimum viable delivery; Should/Could = flex; Won't = deferred.

**Governance.** Process owner: <name>. Within-scope requirement changes follow the Requirements Management Plan; scope-baseline changes route to `pm-changecontrol`. Requirements are verified (test/demo/inspection/review) and accepted via `pm-acceptance`.

**Verification.** Acceptance criteria are tested per the Test Plan — each work package is demonstrated in a team-run delivery workshop (Done), then verified by user-executed testing before acceptance.

**Full artifacts:** `02-Planning/Requirements-Management-Plan.md`, `Business-Requirements-Document.md`, `Product-Requirements-Document.md`, `Requirements-Traceability-Matrix.md`, `Test-Plan.md`.
```

---

## Chaining summary

- **Planning -> here:** `pm-planning` calls this skill in the Scope area (after `pm-scopeplan`, alongside Define Scope, before Create WBS); `pm-runcontroller` drives the steps.
- **Here -> Planning:** hands back the BRD, PRD, RTM, Requirements Management Plan, and Test Plan; PMP `## Requirements` refreshed; work packages feed **Create WBS** and the **scope baseline**.
- **Here -> Quality:** the **Test Plan** (`02-Planning/Test-Plan.md`) is the source of record `pm-qualityreport` reads — Appendix A for test cases, Appendix B for defects — unless the project configures a DevOps/bug system. `pm-qualityplan` sets the Definition of Done and metrics the plan is written against; re-run **step 6** once the WBS, schedule, and Tools & Technology exist so dates, environments, and owners fill in.
- **Here -> Change control:** within-scope requirement changes are governed here; scope-baseline changes route to `pm-changecontrol`.
- **Here -> Acceptance / Scope validation:** verification and acceptance name `pm-acceptance` (sign-off) and `pm-scopeplan` (Validate Scope).
- **Here -> Meetings:** requirement workshops/interviews captured via `pm-transcripts`; names resolved against the Project Glossary.

## Completion checklist

- [ ] `pm-runcontroller` called at start; run-log at `_process/pm-requirements-run-log.md` updated
- [ ] Project name confirmed; existing artifacts checked (no silent overwrite)
- [ ] Solicitation mode chosen (uploaded doc / elicited from scope / mixed); model-elaborated items flagged as needs-confirmation
- [ ] Requirements gathered via workshops/interviews/surveys with source recorded; **BRD** saved
- [ ] Categories set and **MoSCoW** priority applied; must-have vs optional split stated
- [ ] **PRD** saved: numbered requirements with category, priority, acceptance criteria, verification, and **work-package grouping**
- [ ] **RTM** saved: requirement → source → work package/deliverable → verification → acceptance; coverage gaps flagged
- [ ] **Requirements Management Plan** saved: process owner & experts, in-scope change process, delivery/verification/acceptance
- [ ] **Test Plan** saved to `02-Planning/Test-Plan.md` with **Appendix A (test cases)** and **Appendix B (defects)**
- [ ] Every acceptance criterion yields a **`Demo`** case (team-run at the delivery workshop) and a **`User/UAT`** case (user-executed verification); requirements with no acceptance criteria flagged back to Step 3
- [ ] Test schedule grouped by work package; environments and roles set, or marked TBC with a note to rerun step 6 after the WBS/schedule/Tools & Technology exist
- [ ] RTM verification column carries the test-case references
- [ ] PMP `## Requirements` section added/updated (points to full artifacts)
- [ ] Handed back to `pm-planning` for Create WBS (scope baseline)

Each deliverable ends with `Version | Date | Author | Status`. Update-in-place rather than overwriting when an artifact already exists.
