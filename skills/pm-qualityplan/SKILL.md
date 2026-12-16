---
name: "pm-qualityplan"
description: "Write the Quality Management Plan following the PMBOK Guide (process 8.1 Plan Quality Management), assuming an iterative delivery model. A chained sub-skill of pm-planning. Defines the quality policy, standards and metrics, quality assurance vs quality control, the Definition of Done and acceptance criteria per increment, the test approach and reviews/audits, per-iteration quality gates, defect management, cost of quality, and continuous improvement via retrospectives. Produces the Quality Management Plan, Quality Metrics, and Process Improvement Plan, and summarises into the PMP. Produces Markdown deliverables in 02-Planning. Use when the user says 'quality plan', 'quality management plan', 'plan quality', 'quality metrics', 'definition of done', 'test approach', or when pm-planning reaches the Quality knowledge area."
---

# PM Quality Plan — Plan Quality Management (PMBOK 8.1)

Writes the **Quality Management Plan** following the **PMBOK Guide, process 8.1 Plan Quality
Management**, for an **iterative delivery model** — quality is built in each iteration, not
inspected in at the end. A chained sub-skill of `pm-planning`.

**Outputs (in `02-Planning/`):** `Quality-Management-Plan.md`, `Quality-Metrics.md`,
`Process-Improvement-Plan.md`; plus a `## Quality` summary in the Project Management Plan.

**Inputs:** PMP, scope baseline (WBS), requirements (PRD/RTM — acceptance criteria), risk
register, stakeholder register, and the delivery approach (iterative). Read what exists;
mark gaps *to be confirmed* rather than inventing.

---

## What "quality" means here (PMBOK)
- **Quality** = conformance to requirements and fitness for use — the product meets the
  acceptance criteria and is usable.
- **Quality Assurance (QA)** = auditing the **process** (are we following the standards and
  the Definition of Done?). **Quality Control (QC)** = inspecting the **product** (testing,
  reviews, defect detection).
- **Prevention over inspection**, and **quality built into each increment** — in an iterative
  model, testing and review happen inside every iteration, and each increment must meet the
  Definition of Done before it's called done.

## Build the plan — the sections

Draft each with the user, then save.

1. **Quality policy & objectives** — the standards the product must meet (organisational,
   client, regulatory) and the quality objectives for this project, tied to the ranked
   constraints (scope/quality/time/cost).
2. **Quality standards & acceptance criteria** — the standards applied (coding standards,
   accessibility, security, performance, UX) and how acceptance criteria are set per
   requirement (from the PRD/RTM).
3. **Definition of Done (DoD)** — **Done = the delivery workshop, and Done ends there.** A work
   package's features are delivered in a **live, recorded demo** (the delivery workshop); at
   that point the team has built and demonstrated the increment against its acceptance criteria.
   *Done does not mean accepted.* DoD checklist: code reviewed, unit + integration tests pass,
   acceptance criteria met, docs updated, and **demoed in the delivery workshop**.
   - **Definition of Accepted** — **Accepted = the client has formally accepted** the work
     package, **with or without conditions**, via `pm-acceptance`. Only *Accepted* closes the
     work package; *Done* alone does not.
4. **Quality Assurance (process)** — the QA process runs in a mobilisation phase and then a
   repeating per-work-package cycle:
   - **Phase 1 — Mobilisation.** Identify the **acceptance criteria** (from the PRD/RTM). The
     normal strategy is to **request test data and test cases from the client through a
     template/sheet — the "master data"** — a task assigned to the **Client SME or Business
     PM**. The master data supplies client scenarios and examples that are used three ways: (a)
     the team's **internal testing**, (b) the **delivery demo / workshops**, and (c) **seeding
     the client UAT environment**.
   - **Per-work-package cycle.** The team delivers the features of **one work package** in a
     **live, recorded demo** (the delivery workshop); the **SME and the team** use this demo to
     provide feedback. The team then has its **own live environment for two weeks** to run its
     own testing — **UAT, black-box, and exploratory**. The **end of the two-week window
     triggers the formal acceptance** for that work package (via `pm-acceptance`, matching the
     work package's acceptance-trigger milestone in `pm-msproject`).
   - **Phase — Pre-go-live client testing.** Before go-live there is a dedicated period for the
     **client to execute integrated testing** — **regression and other cross-feature testing**
     across the whole solution (end-to-end business processes spanning multiple work packages,
     not one feature at a time). This is the client's confidence check that the assembled
     product works together before it goes live; issues found here follow the feedback/error
     routing (critical/blockers in the current sprint, the rest into the next available sprint)
     and feed go-live readiness / transfer to operations.
   - Plus the standing QA activities: reviews, audits, and standard checks each iteration, and
     how conformance to the DoD and standards is assured and improvements fed back.
5. **Quality Control (product)** — the **test approach**: test levels (unit, integration,
   system, UAT), automated vs manual, regression each iteration, and where results are
   recorded (the quality system / test cases / bugs from `pm-operations`). Client scenarios
   come from the **master data**; UAT runs in the client environment seeded from it.
6. **Per-iteration quality gates** — quality events on the cadence: in-iteration testing/reviews
   → **delivery workshop (live recorded demo = Done)** → **2-week team test window** (UAT,
   black-box, exploratory) → **formal acceptance** (via `pm-acceptance`) → **retrospective**.
   Nothing exits as *Accepted* without meeting the DoD, passing the test window, and client
   acceptance. Then a **project-level gate before go-live**: the client's **integrated /
   regression / cross-feature testing** across the whole solution, feeding go-live readiness.
7. **Defect management, feedback & errors** — how defects are logged, triaged
   (severity/priority), fixed, and verified; the bug workflow and where it lives (the quality
   system). **Routing:** feedback, changes, and errors from the **live demo** and the **Client
   UAT** are planned into the **next available sprint**; **critical items and blockers are
   resolved in the current open sprint**.
8. **Metrics** — the quality metrics tracked (see `Quality-Metrics.md`).
9. **Cost of quality** — the effort in prevention/appraisal (reviews, testing, automation)
   vs the cost of failure (rework, escaped defects); keep prevention/appraisal weighted.
10. **Roles** — QA/quality lead, testers, reviewers/approvers, and who accepts (product
    owner/client via `pm-acceptance`).
11. **Continuous improvement** — the `Process-Improvement-Plan.md`: retrospectives each
    iteration feed improvement actions with owners, tracked to closure.

## Quality metrics (defaults for iterative delivery)

Put these in `Quality-Metrics.md` (set targets with the user):

| Metric | Definition | Target |
|--------|------------|--------|
| DoD adherence | % of increments meeting the full Definition of Done at demo | ≥ 95% |
| Test pass rate | tests passed ÷ tests run per iteration | ≥ 95% |
| Automated coverage | % of tests automated (esp. regression) | grow each iteration |
| Defect density | defects ÷ size (features / story points) | trending down |
| Escaped defects | defects found after the increment was accepted | → 0 |
| Rework | effort re-doing accepted work | trending down |
| Retro actions closed | improvement actions closed ÷ raised | ≥ 80% |

## Quality Management Plan template (`.md`)

```markdown
# Quality Management Plan — <Project Name>

**Process:** PMBOK 8.1 Plan Quality Management · **Delivery model:** Iterative (quality built in each increment)

## 1. Quality Policy & Objectives
## 2. Quality Standards & Acceptance Criteria
## 3. Definition of Done & Definition of Accepted
- **Done = the delivery workshop (live recorded demo); Done ends there.** DoD: [ ] Code reviewed · [ ] Unit + integration tests pass · [ ] Acceptance criteria met · [ ] Docs updated · [ ] Demoed in the delivery workshop
- **Accepted = client formally accepts (with or without conditions) via pm-acceptance.** Only *Accepted* closes the work package.
## 4. Quality Assurance (process)
- **Phase 1 — Mobilisation:** identify acceptance criteria; request client test data & test cases via the **master data** template/sheet — owned by the **Client SME / Business PM**; used for internal testing, the delivery demo/workshops, and to seed the client UAT environment.
- **Per-work-package cycle:** deliver one work package in a **live recorded demo** (SME + team feedback) → team's **own live environment for 2 weeks** (UAT, black-box, exploratory) → **end of 2 weeks triggers formal acceptance**.
- **Pre-go-live client testing:** a period before go-live for the **client to run integrated/regression/cross-feature testing** across the whole solution (end-to-end), feeding go-live readiness.
- Standing QA: reviews, audits, DoD/standards conformance, improvement feedback.
## 5. Quality Control (product) — test approach (unit/integration/system/UAT), automation, regression; client scenarios from master data; UAT in the seeded client environment
## 6. Per-Iteration Quality Gates — in-iteration test/review → delivery workshop (demo = Done) → 2-week team test window → formal acceptance → retrospective
## 7. Defect Management, Feedback & Errors — logging, triage (severity/priority), fix, verify. Demo/UAT feedback, changes, errors → next available sprint; critical & blockers → current open sprint
## 8. Metrics — see Quality-Metrics.md
## 9. Cost of Quality — prevention/appraisal vs failure
## 10. Roles — QA lead, testers, reviewers, acceptance owner
## 11. Continuous Improvement — see Process-Improvement-Plan.md (retrospectives)

*Version | Date | Author | Status*
```

## How to run
1. Confirm the **project name**; read the PMP, scope/requirements, and confirm the delivery
   model is iterative (default). Read the quality system tooling from `pm-operations`.
2. Draft the eleven sections with the user; set the DoD and the metric targets explicitly.
3. Save `Quality-Management-Plan.md`, `Quality-Metrics.md`, `Process-Improvement-Plan.md`;
   write/refresh the PMP `## Quality` summary (pointer, not a duplicate).
4. Hand back to `pm-planning`. The DoD, metrics, and test approach feed `pm-executing`
   (quality activities), `pm-monitoring` (Quality RAG), and `pm-acceptance` (the quality bar).

## Run log

Every run appends a row to **`_process/pm-qualityplan-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-qualityplan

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

`pm-maturityassessment` scores **8.1 Plan Quality Management** from these rows — a run with no row counts as manual work, however good its output.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.

---

## Notes on judgement
- **Quality is built in, not inspected in.** In an iterative model the DoD and per-iteration
  gates are where quality lives — a plan that defers all testing to the end isn't this plan.
- **QA ≠ QC.** Keep the process (QA) and product (QC) activities distinct; both are needed.
- **Metrics have targets.** A metric without a target isn't managed — set them with the user.
- **Improvement is owned.** Retrospective actions get an owner and are closed, or they're theatre.
