---
name: "pm-msproject"
description: "Turn planning artifacts (WBS, task list, resources/roles, estimates) into a Microsoft Project–compatible data structure — Project, Tasks, Resources, Assignments, Calendars, Dependencies — output as a structured Markdown model plus MS Project–importable CSVs. Runs during Planning, after scope and requirements are defined. Produces deliverables in 02-Planning. Use when the user says 'MS Project', 'MSProject', 'build the project schedule', 'export to Project', 'task/resource sheet', or wants a schedule structure from the WBS."
---

# PM — Microsoft Project Structure

Builds a Microsoft Project–compatible plan from the Planning artifacts. It maps the team's WBS, task list, resources/roles, and estimates onto the MS Project data model (Project → Tasks → Resources → Assignments → Calendars, linked by Dependencies) and writes both a **structured Markdown model** and **CSV files that import into Microsoft Project**.

Reference: the Microsoft Project data structure (below); *A Project Manager's Book of Forms* schedule/resource forms (2.8–2.19, 2.27–2.29); Schedule & Resource Management practice.

## Preconditions — run after scope & requirements

This skill runs **during Planning, after scope and requirements are defined**. Before starting, confirm these exist in `02-Planning/` / `01-Initiating/`:
- Project Scope Statement and WBS (scope baseline)
- Requirements documentation

If either is missing, say so and point the user to `pm-planning` (Define Scope / Create WBS / Collect Requirements) first, then stop.

## Inputs (from Planning)

- **Team WBS** — `02-Planning/WBS.md`, `WBS-Dictionary.md` (hierarchy, WBS codes)
- **List of tasks / activities** — `Activity-List.md`, `Milestone-List.md`
- **Team resources / roles** — `Resource-Management-Plan.md`, `Responsibility-Assignment-Matrix.md` (RACI), team directory
- **Task estimates** — `Activity-Duration-Estimates.md`, `Activity-Cost-Estimates.md` (duration, work/effort, rates)
- **Working time** — calendar, holidays, resource availability
- Any of the above may also be supplied inline by the user.

## Show your work

- Announce each build step on its own line, e.g. `▶ Step 3 — Build Tasks (WBS codes, outline levels, dependencies)`.
- Call out the sub-step (e.g. "Now assigning outline levels from the WBS hierarchy…").
- After writing, confirm what was produced, e.g. `✓ Saved 02-Planning/MSProject-Tasks.csv (42 tasks, 6 summary)`, then name the next step.

## How to run this skill

1. **Verify preconditions** (scope + requirements) and gather the inputs above; ask only for what's missing, one topic at a time.
2. Build the model in the order in *Process steps*, announcing each step.
3. **Show each draft (Project header, Tasks, Resources, Assignments, Calendars) for the user to confirm** before saving.
4. Save the outputs to `02-Planning/`.
5. Note that the CSVs import into Microsoft Project, where sequencing and the critical path are computed from the dependencies.

---

## Process steps

1. **Project header** — set Project Name, Start Date (Finish is calculated), and the base Calendar (working/non-working time).
2. **Tasks** — from the WBS and activity list, create tasks with: **WBS Code**, **Outline Level**, summary-vs-subtask nesting, **Duration**, **Work** (effort hrs), **Milestone Flag**, **Constraints** (e.g. must-start-on), and **Dependencies** (predecessor ID, type FS/SS/FF/SF, lag). Mark the **Critical Flag** if known (or leave for the scheduler).
2a. **Work-package acceptance milestones** — for **every work package** in the WBS, add a **zero-duration milestone** at its **planned end date** (in iterative delivery, the **sprint/iteration end date** the work package completes in). Name it for the work package (e.g. `WP 1.2 — <name> · Accepted`), flag **Milestone = Yes** and **Acceptance Trigger = Yes**, and make it depend (FS) on the work package's last task. These milestones are the hand-off points that **trigger an acceptance activity** in `pm-acceptance` — reaching the milestone raises the request for formal acceptance of that work package's deliverable. Every work package gets one; if a work package has no clear deliverable to accept, note it rather than skipping silently.
3. **Resources** — from resources/roles, create the resource sheet: **Type** (Work / Material / Cost), **Max Units** (availability %), **Standard Rate**, Overtime Rate, Cost/Use, resource **Calendar**.
4. **Assignments** — link resources to tasks: **Units** (allocation %), **Work**, and let start/finish/cost derive from the schedule.
5. **Calendars** — define the base calendar plus any resource/task calendar overrides (working days, non-working days, exceptions/holidays).
6. **Baseline & metadata** — note baseline fields (planned duration/work/cost) and any custom fields (Text/Number/Date/Flag/Lookup) and notes the team needs.
7. **Emit outputs** — write the structured Markdown model and the importable CSVs; confirm and save.

## Outputs (to `02-Planning/`)

- `MSProject-Plan.md` — the structured model (sections 1–11 below), the human-readable source of truth.
- `MSProject-Tasks.csv` — importable task sheet.
- `MSProject-Resources.csv` — importable resource sheet.
- `MSProject-Assignments.csv` — task↔resource assignments (optional, for fuller fidelity).

**Task CSV columns** (map on import in MS Project):

```
ID,WBS,Outline Level,Task Name,Duration,Work,Start,Finish,Predecessors,Milestone,Acceptance Trigger,Constraint Type,Constraint Date,Resource Names,Notes
```
- `Predecessors` uses MS Project syntax: `12FS+2d`, `7SS`, `9FF-1d` (ID + type + lag).
- `Duration` like `5d`, `Work` like `40h`. Summary tasks omit Duration (rolled up).
- Each work package has a **milestone** row (`Duration 0d`, `Milestone Yes`) at its planned/sprint end date with **`Acceptance Trigger` = Yes** (import as a custom Flag field) — these fire the acceptance activity in `pm-acceptance`.

**Resource CSV columns:**

```
ID,Resource Name,Type,Max Units,Std Rate,Ovt Rate,Cost/Use,Base Calendar,Notes
```
- `Type` = Work | Material | Cost. `Max Units` like `100%` or `0.5`. `Std Rate` like `75/h`.

**Assignment CSV columns:**

```
Assignment ID,Task ID,Resource ID,Units,Work,Actual Work,Remaining Work
```

> **`Actual Work` is written by `pm-timerecord`, not by hand.** It posts delivery and
> management hours from `03-Executing/Timesheet-Register.csv`; overhead hours are held out
> deliberately. `Remaining Work = Work − Actual Work`. This column is the ACWP source for
> `pm-costreport` and `pm-statusreport`.

---

## Microsoft Project data structure (reference model)

Use this as the schema for `MSProject-Plan.md`.

**1. Project** — top-level container: Project ID, Name, Start/Finish, Calendar, Resources, Tasks, Assignments, Custom Fields.

**2. Tasks** — Task ID, Name, Duration, Start/Finish, Work, % Complete, Dependencies, Constraints, Calendar, **WBS Code**, **Outline Level**, **Milestone Flag**, **Critical Flag**, Custom Fields. Hierarchy: **Summary Tasks** (parents) → **Subtasks** (children).

**3. Resources** — types: **Work** (people/machines), **Material** (consumables), **Cost** (budget items). Attributes: Resource ID, Name, Type, Max Units, Standard Rate, Overtime Rate, Cost/Use, Calendar, Custom Fields.

**4. Assignments** — link resource↔task: Assignment ID, Task ID, Resource ID, Units, Work, Start/Finish, Cost, Actual/Remaining Work.

**5. Calendars** — **Base** (Standard, 24-hour), **Resource** overrides, **Task** overrides. Attributes: Working Days, Non-working Days, Exceptions.

**6. Dependencies (Links)** — types **FS** (finish-to-start, default), **SS**, **FF**, **SF**. Attributes: Predecessor ID, Successor ID, Lag, Type.

**7. WBS** — WBS Code (e.g. `1.2.3`), Outline Level, Outline Number.

**8. Custom Fields** — Text, Number, Date, Flag, Lookup Tables — applied to tasks/resources/assignments.

**9. Reporting & Metadata** — Baseline Data, Actuals, Earned Value (BCWS/BCWP/ACWP), Notes, Attachments.

**10. Relationships**

```
Project
├── Tasks
│   ├── Subtasks
│   ├── Dependencies
│   └── Calendars
├── Resources
│   └── Calendars
├── Assignments
│   ├── Task ↔ Resource
│   └── Work / Cost
└── Calendars
```

**11. Summary** — a hierarchical + relational structure connecting projects, tasks, resources, assignments, and calendars, enabling scheduling, cost tracking, resource management, and reporting.

**`MSProject-Plan.md` skeleton:**

```markdown
# MS Project Plan — <Project Name>

## 1. Project
- Project ID: · Name: · Start: · Finish (calculated): · Base Calendar:

## 2. Tasks
| ID | WBS | Outline | Task | Duration | Work | Predecessors | Milestone | Acceptance Trigger | Constraint | Resources |
|----|-----|---------|------|----------|------|--------------|-----------|--------------------|------------|-----------|

## 3. Resources
| ID | Name | Type | Max Units | Std Rate | Ovt Rate | Cost/Use | Calendar |
|----|------|------|-----------|----------|----------|----------|----------|

## 4. Assignments
| ID | Task ID | Resource ID | Units | Work |
|----|---------|-------------|-------|------|

## 5. Calendars
- Base: <Standard, Mon–Fri, holidays…> · Resource overrides: · Task overrides:

## 9. Baseline & Metadata
- Baseline captured: <date> · Notes:

*Version | Date | Author | Status*
```

---

## Chaining & handoffs

- **From Planning:** run after Create WBS / Define Activities / Estimate (in `pm-planning`).
- **To scheduling:** import the CSVs into Microsoft Project; sequencing, critical path, and the timeline are computed there from the dependencies.
- **To Acceptance:** each work-package **acceptance-trigger milestone** (at its planned/sprint end date) raises a formal acceptance activity in `pm-acceptance` when reached.
- **To Monitoring:** the baseline fields feed Earned Value in `pm-monitoring` (PV/EV/AC).
- **Import:** the CSVs import into Microsoft Project (Task Sheet / Resource Sheet); for full fidelity an MS Project XML (MSPDI) export can be produced on request.

## Completion checklist

- [ ] Scope statement and requirements confirmed present (precondition)
- [ ] Project header set (name, start, base calendar)
- [ ] Tasks built with WBS codes, outline levels, durations/work, dependencies, milestones
- [ ] Every work package has an acceptance-trigger milestone at its planned/sprint end date (linked to `pm-acceptance`)
- [ ] Resource sheet built (type, max units, rates, calendars)
- [ ] Assignments linked (units, work)
- [ ] Calendars defined (base + overrides, holidays)
- [ ] `MSProject-Plan.md` + task/resource CSVs saved to `02-Planning/`
- [ ] Noted CSV import into Microsoft Project for sequencing / critical path

Each deliverable ends with `Version | Date | Author | Status`.

---

## Run log

Every run appends a row to **`_process/pm-msproject-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-msproject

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

`pm-maturityassessment` reads these rows as evidence that the skill is in use.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.
