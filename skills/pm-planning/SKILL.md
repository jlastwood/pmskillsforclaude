---
name: "pm-planning"
description: "Run the Planning Process Group interactively — build the Project Management Plan, scope baseline, WBS, schedule, cost baseline, and the risk, quality, resource, communications, procurement, and stakeholder plans, plus governance logs and a project glossary. Produces Markdown deliverables in 02-Planning. Use when the user says 'plan the project', 'project management plan', 'create the WBS', 'build the schedule', 'cost baseline', 'project glossary', or 'start planning'."
---

# PM — Planning Process Group

Facilitates the Planning processes with the user, gathering inputs, drafting each subsidiary plan and baseline, and confirming before saving Markdown deliverables to `02-Planning/`.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), Forms 2.1–2.39.

## Purpose of the Planning Process Group

Elaborate the Project Charter into a comprehensive, integrated set of plans and baselines that let the team deliver the objectives. There are **24 processes**. Planning is iterative — plans are progressively elaborated and revisited whenever change is approved.

## Start — call `pm-runcontroller`

This skill is driven by the **`pm-runcontroller`**. Call it **before any step**. It
**loads or creates the run-log at `_process/pm-planning-run-log.md`, pre-seeded with every
step below as `Pending`, and updates each row to `Done` / `Skipped` / `Failed` with the output
path and timestamp as the run proceeds** — the run-log is written even if the run is abandoned
part-way, and it is the evidence `pm-maturityassessment` scores from. **A process executed
without a run-log row scores as "Manual" no matter how good its output is.** The controller
also decides the run mode (only-not-done / from-first / from-step N / rerun N).

Each numbered process below is a controller step, reported `▶` at start and `✓`/`⊘` at finish. The **input-sourcing tags** on each Inputs line tell the controller how to source it: `[folder: <path>]` = expected on the shared folder; `[connector]` = pullable from a read connector; `[simulate]` = AI may generate a stand-in if missing; `[required]` = ask before skipping. Default when an input is missing and untagged: ask 30s, then skip.

**The steps the controller drives:** the 20 processes listed below, in knowledge-area order, plus the security (2.4a) and design (2.7a) steps.

## Show your work

Narrate the sequence as you go so the user always knows where they are:
- Before each process, announce it on its own line, e.g. `▶ Step 8 — Create WBS`.
- As you work a process, call out the sub-step you are on (e.g. "Now decomposing deliverables to work-package level…").
- After saving a deliverable, state what was produced and where, e.g. `✓ Saved 02-Planning/WBS.md`, and flag when a baseline is set (scope / schedule / cost), then name the next step.

## How to run this skill

1. **Call `pm-runcontroller` first, before anything else.** It creates `_process/pm-planning-run-log.md` pre-seeded with every process below as `Pending`, decides the run mode, and updates each row as the run proceeds — including marking processes `Skipped` with a reason on a lite pass. **Do not start drafting until the run-log exists.**
2. Confirm the **project name**, then read `01-Initiating/Project-Charter.md` and the Stakeholder Register if present — planning inputs come from Initiating.
3. Ask the user how much rigor they want: a **lite** pass (charter-level plans, one management-approach doc, WBS, schedule, risk register) or the **full** set below. Tailor — "use the forms you need, to the degree you need them."
4. Work the processes **by knowledge area in the order below**, announcing each step as described in *Show your work*. For each, gather inputs, draft, **show the draft and ask for confirmation/edits**, then save.
5. For schedule and cost, build the task / resource / dependency structure with the `pm-msproject` skill (after the WBS and estimates are done).
6. Save each confirmed deliverable to `02-Planning/`.
7. Close by summarizing the baselines set (scope, schedule, cost) and pointing to Executing (`pm-executing`).

For every process: **Inputs → Process steps → Outputs.**

---

## Integration
### 2.1 Develop Project Management Plan — Form 2.1
- **Inputs:** Project Charter `[folder: 01-Initiating/Project-Charter.md] [required]`; outputs of the other planning processes `[folder: 02-Planning/] [simulate]`; EEFs `[simulate]`; OPAs `[folder: 01-Initiating/] [simulate]`.
- **Steps:** Decide the life cycle and delivery approach; integrate all subsidiary plans and baselines; define how the plan is executed, monitored, and changed (change & configuration management).
- **Output:** `02-Planning/Project-Management-Plan.md` (the integrating document that references everything below).

## Scope
### 2.2 Plan Scope Management · 2.3 Requirements Management
- **Inputs:** Charter `[folder: 01-Initiating/Project-Charter.md] [required]`; PM plan `[folder: 02-Planning/Project-Management-Plan.md]`; EEFs/OPAs `[simulate]`.
- **Steps:** **Call `pm-scopeplan`** for the Scope Management Plan (how scope is defined,
  validated and controlled, plus the Assumption & Constraint Log). The **Requirements
  Management Plan is owned by `pm-requirements`** (its Step 5) — do not write it here; it is
  produced when Collect Requirements runs below.
- **Outputs:** `Scope-Management-Plan.md` (via `pm-scopeplan`); `Requirements-Management-Plan.md`
  (via `pm-requirements`, at 2.4).
### 2.6 Define Scope — Forms 2.6 · 2.7
- **Inputs:** Charter `[folder: 01-Initiating/Project-Charter.md] [required]`.
- **Steps:** Write the project scope statement at a **high level, straight from the Charter** — this comes **before** Collect Requirements and sets the frame the requirements elaborate. Capture the **overall project scope** and the **major activities/deliverables as epic-level items** (not detailed requirements), plus acceptance criteria and exclusions at that level; log assumptions and constraints. Detailed elaboration follows in Collect Requirements and the WBS.
- **Outputs:** `Project-Scope-Statement.md`, `Assumption-and-Constraint-Log.md`.
- **After the scope/goals are defined, call `pm-stakeholder` (Pass 2 — Power & influence)** to rate each stakeholder's power and influence and plot the power/interest grid, producing `02-Planning/Stakeholder-Engagement-Assessment-Matrix.md` and updating the register.
### 2.4 Collect Requirements — Forms 2.4 · 2.5
- **Inputs:** Charter `[folder: 01-Initiating/Project-Charter.md] [required]`; **SOW** `[folder: 01-Initiating/] [simulate]` — often carries more detail than the Charter needs to; **BRD** `[folder: 02-Planning/] [simulate]`; workshop notes, designs, and discovery-workshop notes `[folder: 02-Planning/] [simulate]` where available; project scope statement `[folder: 02-Planning/Project-Scope-Statement.md] [required]`; Stakeholder Register `[folder: 01-Initiating/Stakeholder-Register.md]`; engagement plan `[folder: 02-Planning/Stakeholder-Management-Plan.md] [simulate]`.
- **Steps:**
  1. Decompose the high-level scope (epics/activities) into detailed requirements, drawing on the Charter, SOW, BRD, workshops, designs, and discovery workshops where available; elicit via interviews, workshops, surveys; document requirements; build a traceability matrix (requirement → source → deliverable → test).
  2. **Call `pm-requirements`** to elicit and produce the requirements artefacts — the BRD, the
     work-package-grouped PRD, the traceability matrix, the Requirements Management Plan, and
     the **Test Plan** (test cases derived from the acceptance criteria). Call it whether or not
     a BRD already exists: with one, it runs in update mode; without one, it elicits from the
     scope statement. In the **PMP**, include a **summary of, and link to, the BRD and PRD**
     rather than duplicating them.
  3. **If reprocessing** (the BRD/PMP already exist), check whether the deliverable is **baselined and accepted**:
     - **Not yet accepted** → update the document in place, recording the edits as **comments / a Document Revisions row**.
     - **Already accepted (a baseline)** → treat the update as a **change**: note explicitly that this is an **update to a baseline document**, reset the deliverable's **status to Pending**, and route it **back through acceptance/approvals via `pm-acceptance`**.
- **Outputs (all via `pm-requirements`):** `Business-Requirements-Document.md`,
  `Product-Requirements-Document.md`, `Requirements-Traceability-Matrix.md`,
  `Requirements-Management-Plan.md`, `Test-Plan.md` (Appendix A test cases, Appendix B defects —
  the source of record `pm-qualityreport` reads). Summarised and linked in the PMP.
- **After requirements are collected, call `pm-stakeholder` (Pass 3 — Requirements & users)** to identify the roles/SMEs who define and accept the product and process requirements, and the users (internal vs external) and how they are engaged in adoption; enrich the register accordingly.
### 2.4a Security Constraints, Goals & Requirements  *(after requirements, before design)*
- **Inputs:** PRD `[folder: 02-Planning/Product-Requirements-Document.md] [required]`; contract, SOW, client security policy `[folder: 01-Initiating/] [connector]`.
- **Steps:** **Call `pm-security`** — ask the security questions and record the constraints, goals and requirements. Summarise and link them in the PMP `## Security` section. Never simulate the answers.
- **Outputs:** `Security-Requirements.md`; PMP `## Security` section updated.

### 2.7a Design the Solution  *(after requirements, before WBS)*
- **Inputs:** the requirements — PRD `[folder: 02-Planning/Product-Requirements-Document.md] [required]`; supporting context: scope statement `[folder: 02-Planning/Project-Scope-Statement.md]`; existing designs and standards `[folder: 00-Design/] [connector]`.
- **Steps:** **Call `pm-design`** — turn the requirements into design documents for systems architecture, data model, user interface, outputs and reports, and security, traced to the requirements. Summarise and link them in the PMP `## Design` section. **On an agile project keep this high level**; detailed design happens each iteration in execution.
- **Outputs:** in `02-Planning/Design/`: `Systems-Architecture.md`, `Data-Model.md`, `User-Interface-Design.md`, `Outputs-and-Reports.md`, `Security-Design.md`, `Design-Index.md`; PMP `## Design` section updated.

### 2.8 Create WBS — Forms 2.8 · 2.9
- **Inputs:** Scope statement `[folder: 02-Planning/Project-Scope-Statement.md] [required]`; requirements docs `[folder: 02-Planning/Product-Requirements-Document.md] [simulate]`.
- **Steps:** Decompose deliverables to work-package level (8–80 hr rule, 100% rule); write the WBS dictionary. **This + scope statement = the Scope Baseline.**
- **Outputs:** `WBS.md`, `WBS-Dictionary.md`.

## Estimation
### 2.9a Estimate Work Items
- **Inputs:** WBS `[folder: 02-Planning/WBS.md] [required]`; WBS dictionary `[folder: 02-Planning/WBS-Dictionary.md]`.
- **Ask the user how to estimate the work items.** Present the WBS work packages, then ask which of these three methods to use — do not proceed until they pick one:
  1. **Uniform factor** — apply the same effort to every work item: **1 day of effort each**. Fast, rough, useful for an early order-of-magnitude pass or a test run. Total effort = number of work items × 1 day.
  2. **Expert estimate sheet** — produce a blank estimate sheet listing every work item and hand it to the user to have the estimators (SMEs / delivery leads) fill in. Do not fill the effort yourself in this mode; wait for the returned sheet, then load the figures back in.
  3. **Model estimate** — Claude uses its own knowledge to estimate each work item, then presents the estimate for the user to review and adjust before it is accepted.
- **Estimate level — item or activity.** An estimate can sit **against the WBS work item** directly, but when a person estimates, one feature or process often breaks into **several activities** — estimate each activity separately and roll them up to the work item. **Split into separate activities whenever a different resource is needed** (a different role/skill on the same feature is its own activity), so effort, resources, and the later schedule line up cleanly. The uniform-factor method stays at work-item level; the expert-sheet and model methods should decompose into activities where it helps.
- **Steps:**
  - **If uniform factor:** write 1 day effort against every work item; total it. (Work-item level only.)
  - **If expert estimate sheet:** emit `Estimate-Sheet.md` — a table of `WBS ID | Work Item | Activity | Resource / Role | Tier | Effort (days) | Basis / Assumptions | Estimator`, with **one row per activity** (a work item may have several rows) and effort left blank for the experts to complete. Tell the user to circulate it and return it, then record the results in `Effort-Estimates.md`, rolled up per work item.
  - **If model estimate:** break each work item into its activities where warranted — **a separate activity for each distinct resource/role** — estimate the effort (days) per activity from the WBS dictionary and comparable work, state the **basis of estimate** and key assumptions, roll up to the work item, and **present the estimate to the user for confirmation** before accepting. Adjust on their feedback.
  - Record the **method used**, the **estimate level** (work item vs. activity), the **resource/role** per activity, and the **basis of estimate** so the schedule and cost steps can trace where durations came from.
- **Estimate every resource's work, and break the totals out by tier.** Estimate not only the internal build effort but also the **client's** effort and any **third-party** effort, then give **separate subtotals and a grand total** for each group (tiers match `pm-resourceplan` / the Roster). Tag every activity with a **Tier** and roll effort up into:
  1. **Core team (management & leadership)** — Account Manager, Project Manager, Technical Lead, Team Lead, Architect (management/leadership/coordination effort). Subtotal.
  2. **Internal team (execution)** — the team members doing the delivery work: developers, designers, data migration, internal QA build/test, trainers, operations. Subtotal.
  3. **Client work** — effort that **belongs to the client**: SME, process owners, users, employees, **client QA/UAT testing activities, acceptance, and test-case / master-data preparation**. Subtotal.
  4. **Others (external)** — third-party partners, consultants, and other external parties. Subtotal.
  - Present the **per-tier subtotals** and the **grand total**. Note that Client and (usually) External effort is **zero cost to the project** (see `pm-costplan`) but is still estimated here so the full effort and the client's commitment are visible for scheduling and the Roster.
- **Outputs:** `Effort-Estimates.md` (chosen method, per-item effort, basis, **per-tier subtotals for Core / Internal / Client / Others, and grand total**); `Estimate-Sheet.md` (expert-sheet method only, with the Tier column). These feed activity duration estimates in Schedule (2.10–2.19) and cost estimates in Cost (2.20–2.23).

### 2.9b Group Work into Work Packages & Plan Iterative Delivery
- **Inputs:** WBS `[folder: 02-Planning/WBS.md] [required]`; effort estimates `[folder: 02-Planning/Effort-Estimates.md] [required]`; PRD work packages / requirement categories `[folder: 02-Planning/Product-Requirements-Document.md] [simulate]`.
- **Steps:**
  - **Group the work items into work packages**, gathering **requirement categories into a logical order** — sequence by dependency (what must come first), technical build order, and value delivered, so each work package is a coherent, deliverable chunk rather than an arbitrary bucket.
  - **For each work package, calculate the total effort** (sum of the item efforts from 2.9a) **and the number of days**. State both the rolled-up effort (person-days) and the elapsed days given the resources assigned.
  - **Recommend the resources** for each work package — the roles and how many of each — and note any specialist skills the package needs.
  - **Recommend the organization for iterative delivery** — how to order and batch the work packages into iterations (sprints / phases), which can run in parallel versus which are gated by dependencies, and a proposed delivery sequence that lands value early and manages risk. Explain the reasoning so the user can adjust.
  - Present the grouping, per-package effort/days, resource recommendation, and iterative-delivery plan to the user for confirmation before it feeds the schedule.
- **Outputs:** `Work-Package-Plan.md` (work packages with grouped requirement categories in delivery order, per-package total effort and days, recommended resources, and the recommended iterative-delivery organization). Feeds Resource (2.27–2.29), Schedule (2.10–2.19), and Cost (2.20–2.23).

## Resource
### 2.27–2.29 Plan Resource Management — Forms 2.27–2.29  *(after WBS & estimation, before cost)*
- **Inputs:** WBS `[folder: 02-Planning/WBS.md] [required]`; effort estimates `[folder: 02-Planning/Effort-Estimates.md]`; work-package plan `[folder: 02-Planning/Work-Package-Plan.md]`; architecture/solution design `[folder: 02-Planning/Design/] [simulate]`; contract/SOW `[folder: 01-Initiating/] [connector] [simulate]`.
- **Steps:** **Call `pm-resourceplan`** — source resources from a procurement contract, SOW, or the expert estimate roles; if none is supplied, derive the team from best practice using the WBS and the architecture. Define the roles (Project Manager, Account Manager, Technical Lead, technical specialists, designers, developers, analysts, quality assurance), the RACI, and the resource management plan. **Run this after WBS/estimation and before Cost** — the schedule and cost baseline depend on the resources.
- **Outputs:** `Resource-Management-Plan.md`, `Roles-and-Responsibilities.md`, `Responsibility-Assignment-Matrix.md`.

## Schedule
### 2.10–2.19 Plan Schedule → Develop Schedule — Forms 2.10–2.19
- **Inputs:** Scope baseline `[folder: 02-Planning/] [required]`; WBS `[folder: 02-Planning/WBS.md] [required]`; resource requirements `[folder: 02-Planning/] [simulate]`.
- **Steps:** **Call `pm-scheduleplan`** — it runs 6.1–6.5: schedule approach and **calendars
  (public holidays, seasonal shutdowns, per-resource and client availability)**, activity
  definition, typed dependency sequencing, **duration derived from effort ÷ resources ×
  availability**, then critical path, float and a **stated schedule contingency**, with an
  acceptance-trigger milestone at every work package end. It builds in the `pm-msproject` data
  model and calls `pm-msproject` to emit the CSVs. **Run after estimation (2.9a/2.9b) and resource
  planning (2.27–2.29)** — durations depend on who is assigned and how available they are. Sets the
  **Schedule Baseline**.
- **Outputs (via `pm-scheduleplan`):** `Schedule-Management-Plan.md`, `Activity-List.md`,
  `Activity-Duration-Estimates.md`, `Project-Schedule.md`, `Milestone-List.md`, plus the
  `MSProject-*` model and CSVs.

## Cost
### 2.20–2.23 Plan Cost → Determine Budget — Forms 2.20–2.23  *(after resource planning)*
- **Inputs:** Resource plan `[folder: 02-Planning/Resource-Management-Plan.md] [required]`; effort estimates `[folder: 02-Planning/Effort-Estimates.md]`; scope baseline `[folder: 02-Planning/]`; schedule `[folder: 02-Planning/Project-Schedule.md] [simulate]`.
- **Steps:** **Call `pm-costplan`** — capture the cost goals and constraints, then assign a cost to each resource using the rate card (**senior & managerial 100/hr, intermediate 50/hr**) or a material-resource monthly-salary factor, add the **non-labour recurring costs** (hosting 200/month, licences 50/month/user — checking whether each is project- or client-borne), compute the planned cost, aggregate into the **Cost Baseline** with contingency reserve, and set the tolerances that `pm-costreport` tracks actuals against. Cost figures are **internal only**.
- **Outputs:** `Cost-Management-Plan.md`, `Cost-Baseline.md`, `Activity-Cost-Estimates.md`.

## Quality
### 2.24–2.26 Plan Quality Management — Forms 2.24–2.26
- **Inputs:** PM plan `[folder: 02-Planning/Project-Management-Plan.md]`; scope baseline `[folder: 02-Planning/]`; requirements `[folder: 02-Planning/Product-Requirements-Document.md]`; risk register `[folder: 04-Monitoring/Risk-Register.md] [simulate]`; stakeholder register `[folder: 01-Initiating/Stakeholder-Register.md]`.
- **Steps:** **Call `pm-qualityplan`** — write the Quality Management Plan per the PMBOK Guide (8.1), assuming an **iterative delivery model**: quality policy/standards, Definition of Done, QA vs QC, test approach, per-iteration quality gates, defect management, metrics, cost of quality, and continuous improvement (retrospectives). Summarise into the PMP `## Quality` section.
- **Outputs:** `Quality-Management-Plan.md`, `Quality-Metrics.md`, `Process-Improvement-Plan.md`;
  PMP `## Quality` section updated. The Definition of Done and metrics set here are what
  `pm-requirements` writes the **Test Plan** against and what `pm-qualityreport` scores against —
  if the Test Plan already exists, tell the user to rerun `pm-requirements` step 6 so it picks
  up the agreed metrics.

## Tools & Technology
### 2.29a Outline Tools & Technology (Operations)
- **Inputs:** Charter/Profile `[folder: 01-Initiating/] [simulate]`; PM plan `[folder: 02-Planning/Project-Management-Plan.md]`.
- **Steps:** **Call `pm-operations`** — outline the **product environment** (hardware, software, facilities) and the **operating environment** (CRM, finance system, quality system: source control/git, test cases, bugs; task/activity tools, meeting platform, email platform, AI agent support, document repository), then summarise it into the PMP `## Tools and Technology` section. **Run this before Communications** — the communications plan depends on the available tools and channels.
- **Outputs:** `Tools-and-Technology.md`; PMP `## Tools and Technology` section updated.

## Communications
### 2.30 Plan Communications Management — Form 2.30
- **Inputs:** Charter `[folder: 01-Initiating/Project-Charter.md]`; stakeholder register `[folder: 01-Initiating/Stakeholder-Register.md] [required]`; PM plan `[folder: 02-Planning/Project-Management-Plan.md]`.
- **Steps:** **Call `pm-communication`** — map stakeholder information needs to method,
  frequency, owner and channel, using the tools confirmed in 2.29a. It also calls
  `pm-stakeholder` (Pass 4 — Engagement strategy) so the strategies are linked to the plan.
- **Output:** `Communications-Management-Plan.md` (via `pm-communication`).

## Risk
### 2.31–2.35 Plan Risk → Plan Risk Responses — Forms 2.31–2.35
- **Inputs:** PM plan `[folder: 02-Planning/Project-Management-Plan.md]`; scope, schedule, cost baselines `[folder: 02-Planning/] [simulate]`; stakeholder register `[folder: 01-Initiating/Stakeholder-Register.md]`.
- **Steps:** Define the risk approach and categories, then **call `pm-riskmanagement`**. It
  completes the setup on the draft register from initiating (or creates one), to identify risks, score them qualitatively (probability × impact), run quantitative
  analysis where warranted, plan responses (avoid/transfer/mitigate/accept; exploit/share/
  enhance for opportunities), and assign owners. **`pm-riskmanagement` owns the Risk Register —
  do not write it here.** Keep the draft entries and their sources.
- **Outputs:** `02-Planning/Risk-Management-Plan.md`, `02-Planning/Probability-and-Impact-Matrix.md`;
  **`04-Monitoring/Risk-Register.md` via `pm-riskmanagement`** (the register lives in
  `04-Monitoring/` because it is maintained through Monitoring & Controlling, not baselined in
  Planning — every other skill reads it there).

## Procurement
### 2.36–2.37 Plan Procurement Management — Forms 2.36–2.37
- **Inputs:** Scope baseline `[folder: 02-Planning/]`; requirements `[folder: 02-Planning/Product-Requirements-Document.md]`; risk register `[folder: 04-Monitoring/Risk-Register.md]`; resource requirements `[folder: 02-Planning/] [simulate]`.
- **Steps:** **Call `pm-procurementplanning`** to run the procurement-strategy interview (make-or-buy, contract types, statements of work, source selection criteria) and produce the Procurement Management Plan. Then **generate a summary of the procurement approach and put it in the PMP** — create/refresh the `## Procurement` section of `02-Planning/Project-Management-Plan.md` (a short summary that points to the full plan; don't duplicate it).
- **Outputs:** `Procurement-Management-Plan.md`, `Source-Selection-Criteria.md`; PMP `## Procurement` section updated.

## Stakeholder & Change
### 2.38 Plan Stakeholder Engagement · 2.39 Change Management Plan — Forms 2.38–2.39
- **Inputs:** Charter `[folder: 01-Initiating/Project-Charter.md]`; stakeholder register/analysis `[folder: 01-Initiating/Stakeholder-Register.md] [required]`; PM plan `[folder: 02-Planning/Project-Management-Plan.md]`.
- **Steps:** Engagement strategies per stakeholder (current vs. desired engagement) are defined by **`pm-stakeholder` (Pass 4 — Engagement strategy)**, called from the Communications step (2.30 / `pm-communication`) so the strategies are linked to the communication plan; summarise them here. Define the integrated change control process and CCB.
- **Outputs:** `Stakeholder-Management-Plan.md`, `Change-Management-Plan.md`.

## Governance — Chained Logs
Set up the governance logs the delivery skills will maintain. Call the relevant skills so each log is created and its approach recorded in the PM plan:
- **Change control** — run `pm-changecontrol` (setup mode): creates `04-Monitoring/Change-Register.md` and writes the `## Change Management` section.
- **Decisions** — run `pm-decisions` (setup mode): creates `03-Executing/Decision-Log.md` and writes the `## Decision Management` section.
- **Project glossary** — extend the one created in initiating, per the section below.

## Project Glossary
Extend the **Project Glossary** that `pm-initiating` created (create it only if it is missing). It is a **living document**, following PMBOK Manage Project Knowledge / lessons-and-terminology practice.

- **Location:** `03-Executing/Project-Glossary.md` — it is consulted and grown throughout delivery, so it lives with the executing artifacts (not the planning baselines).
- **Purpose:** a canonical lookup of the project's terms, acronyms, proper names, and jargon so summaries, reports, and transcripts resolve garbled or ambiguous terms back to one agreed form. `pm-transcripts` and `pm-statusreport` consult it.
- **Add missing terms from:** the Stakeholder Register / team roster (people's full names, nicknames, organizations), company and supplier names, and project-specific acronyms/jargon from the Charter, requirements, and profile.
- **Record the language standard up front** — state the project's written-language variant (e.g. British English) and the concrete spelling/date rules that apply, plus the exceptions (vendor product/field names reproduced exactly; verbatim quotations left as-is).
- **Living document — no approvals needed.** Unlike baselines and plans, the glossary needs **no approval or change control to update**. Any session or team member adds or refines a term as it surfaces; keep it growing rather than treating it as a one-time build. Give it its own Document Revisions row per meaningful update.
- **Removing terms:** during **executing and reporting**, anyone may **request removal of a term that is confusing or misleading** — remove it (or replace it with the clearer canonical form) and note the change in the Document Revisions row. No approval required.

**Project Glossary template (`.md`):**

```markdown
# Project Glossary — <Project Name>

**Language standard:** <e.g. British English throughout — documents, plans, registers, reports, call summaries, client comms.>
**Exceptions:** vendor product/feature/field names reproduced exactly as the vendor spells them; verbatim quotations/transcript excerpts left as spoken.

| Term | Category (Person/Company/Acronym/System/Jargon) | Canonical Form | Definition | Known Variants / Misspellings | Notes |
|------|--------------------------------------------------|----------------|------------|-------------------------------|-------|
| <BC> | Acronym | Business Central | Microsoft's business management (ERP) system | B.C. | Target ERP system |

## Open items requiring verification
- <term / name resting on a single unverified source — flag for confirmation>

## Document Revisions
| Version | Date | Author | Change |
|---------|------|--------|--------|
| 0.1 | <date> | <PM> | Terms added during planning |
```

---

## Completion checklist

- [ ] `pm-runcontroller` called at start; **`_process/pm-planning-run-log.md` written with a row per process** (the evidence `pm-maturityassessment` scores)
- [ ] Project Management Plan integrates all subsidiary plans
- [ ] Scope Baseline (scope statement + WBS + WBS dictionary) set
- [ ] Security constraints, goals and requirements recorded via `pm-security`
- [ ] Design documents saved in `02-Planning/Design/` via `pm-design`, or areas recorded as not applicable
- [ ] Schedule Baseline set
- [ ] Cost Baseline set
- [ ] Risk Register populated with owners and responses — in **`04-Monitoring/Risk-Register.md`** via `pm-riskmanagement`
- [ ] Stakeholder, communications, quality, resource, procurement plans saved (each via its own sub-skill)
- [ ] Requirements artefacts and the **Test Plan** produced via `pm-requirements`
- [ ] Governance logs set up (change register via `pm-changecontrol`, decision log via `pm-decisions`)
- [ ] Project Glossary in `03-Executing/` extended with planning terms and definitions, with language standard (living, no approvals)
- [ ] User informed that Executing (`pm-executing`) is next

Each deliverable ends with `Version | Date | Author | Status` and, for plans, an approval line.
