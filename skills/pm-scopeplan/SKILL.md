---
name: "pm-scopeplan"
description: "Run Plan Scope Management interactively — turn the Project Charter, BRD, SOW, and discovery-workshop notes into a Scope Management Plan, then summarize it into the Project Management Plan's Scope section and enrich the Assumption & Constraint Log. Produces Markdown deliverables in 02-Planning. Use when the user says 'plan scope management', 'scope management plan', 'how will we manage scope', 'scope plan', or when pm-planning reaches the Scope knowledge area."
---

# PM — Plan Scope Management (pm-scopeplan)

A **chained sub-skill of `pm-planning`**. It runs the PMBOK process **5.1 Plan Scope Management** — producing the *Scope Management Plan* that defines **how** the project's scope will be defined, validated, and controlled (it does not define the scope itself; the Scope Statement and WBS remain with `pm-planning`).

It is invoked in two ways:

1. **From Planning (chained)** — `pm-planning` calls it when work reaches the **Scope** knowledge area, before Define Scope and Create WBS.
2. **Directly** — the user asks for a scope management plan for an already-initiated project.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), **Form 2.2 Scope Management Plan** (with Form 2.3 Requirements Management Plan alongside). Process: **5.1 Plan Scope Management** (Planning / Scope Management), aligned to the PMBOK® Guide.

**Where things live:** the plan is saved to `02-Planning/Scope-Management-Plan.md`. Its summary is written into the **`## Scope`** section of `02-Planning/Project-Management-Plan.md`. Assumptions and constraints surfaced along the way are appended to `02-Planning/Assumption-and-Constraint-Log.md`.

## Show your work

Narrate the sequence so the user always knows where they are:
- Announce each step on its own line, e.g. `▶ Step 2 — Draft the Scope Management Plan`.
- As you work, call out the sub-step (e.g. "Now defining how deliverables will be formally accepted…").
- After writing, confirm what changed and where, e.g. `✓ Saved 02-Planning/Scope-Management-Plan.md`, then name the next step or hand-off.

---

## Inputs

Gather these before drafting. Offer to pull any of them from the read connector (email / Teams / SharePoint) rather than asking the user to retype, and confirm the **project name** first.

- **Project Charter** — `01-Initiating/Project-Charter.md` (high-level scope, boundaries, objectives, acceptance requirements). Read it if present.
- **Business Requirements Document (BRD)** — the business needs, objectives, and requirement categories the scope must satisfy.
- **Statement of Work (SOW)** — contracted deliverables, boundaries, and acceptance terms (especially for fixed-scope / contracted phases).
- **Discovery / requirements workshop notes** — decisions, open questions, assumptions, and constraints raised in workshops (offer to pull from the read connector, or process via `pm-transcripts` first if it was a Teams call).
- **Project Charter's assumptions & constraints**, plus the enterprise environmental factors and organizational process assets (scope-management templates, prior plans).

If the Charter, BRD, or SOW is missing, note the gap and proceed with what exists — mark any resulting field as *To be confirmed* rather than inventing it.

---

## How to run this skill

1. **Confirm the project name** and check whether `02-Planning/Scope-Management-Plan.md` already exists — never overwrite silently; offer to update instead.
2. **Read the inputs** above. Analyse the Charter, BRD, SOW, and workshop notes together; where they disagree on scope boundaries, surface the conflict rather than picking one silently.
3. **Draft the Scope Management Plan** (Step 1) — how scope statement, WBS, acceptance, and control will be handled. Show the draft and **ask the user to confirm or edit** before saving.
4. **Summarize into the PMP** (Step 2) — write/refresh the `## Scope` section of the Project Management Plan.
5. **Enrich the Assumption & Constraint Log** (Step 3) — append assumptions and constraints found in the inputs.
6. **Close** — confirm the three artifacts and hand back to `pm-planning` for Collect Requirements → Define Scope → Create WBS (which set the Scope Baseline).

For the process: **Inputs → Process steps → Outputs.**

---

## Step 1 — Draft the Scope Management Plan

**Knowledge area:** Scope Management. **Process:** 5.1 Plan Scope Management. **Form:** 2.2.

**Purpose:** Document the *how* — the processes and roles that will produce and control the project scope, so Define Scope, Create WBS, Validate Scope, and Control Scope all run to an agreed method.

**Process steps** — decide and record each of these with the user:
1. **Process for preparing the Project Scope Statement** — sources (Charter, BRD, SOW, workshops), who drafts it, and how detailed deliverables and acceptance criteria will be captured.
2. **Process for creating the WBS** — decomposition approach (deliverable-oriented), the 100% rule, the 8–80 hour work-package heuristic, and how the WBS dictionary is written.
3. **Scope baseline maintenance** — how the baseline (Scope Statement + WBS + WBS dictionary) is set, versioned, and re-baselined only through Integrated Change Control (`pm-changecontrol`).
4. **Deliverable acceptance / Validate Scope** — how completed deliverables are formally accepted, by whom (name the acceptor from the Stakeholder Register), and the evidence required. Note where `pm-acceptance` handles sign-off.
5. **Control Scope / scope-creep prevention** — how work is checked against the baseline, how out-of-scope requests are routed to change control, and any **fixed-scope phases** from the SOW.
6. **Roles & responsibilities** — who owns scope definition, who approves the baseline, who accepts deliverables.
7. Show the draft; on confirmation, save to `02-Planning/Scope-Management-Plan.md`.

**Output:** `02-Planning/Scope-Management-Plan.md`.

**Scope Management Plan template (`.md`):**

```markdown
# Scope Management Plan — <Project Name>

**Process:** 5.1 Plan Scope Management · **Delivery approach:** <Waterfall / Agile / Hybrid — from Project Profile>
**Sources:** Project Charter · BRD · SOW · Discovery workshop(s) <dates>

## 1. Purpose
How the scope of this project will be defined, developed, monitored, controlled, and validated.

## 2. Preparing the Project Scope Statement
- Inputs used: <Charter §4 boundaries; BRD requirement categories; SOW deliverables>
- Who drafts it and how deliverables, acceptance criteria, and exclusions are captured.

## 3. Creating & Maintaining the WBS
- Decomposition approach (deliverable-oriented, 100% rule, 8–80 hr work packages).
- WBS dictionary content; how the WBS is kept current.

## 4. Scope Baseline
- Baseline = Project Scope Statement + WBS + WBS Dictionary.
- Set at: <milestone>. Changed only via Integrated Change Control (`pm-changecontrol`).

## 5. Validate Scope (Deliverable Acceptance)
- How completed deliverables are formally accepted; acceptor(s): <name / role>.
- Evidence required; where sign-off is recorded (`pm-acceptance`).

## 6. Control Scope
- How work is checked against the baseline; how out-of-scope requests are routed to change control.
- Fixed-scope phases (from SOW): <list or "none">.

## 7. Roles & Responsibilities
| Activity | Owner | Approver / Acceptor |
|----------|-------|---------------------|
| Scope Statement | <name> | <name> |
| WBS & baseline | <name> | <name> |
| Deliverable acceptance | <name> | <name> |

## 8. Assumptions & Constraints (scope-relevant)
- Summarized here; the authoritative list is `02-Planning/Assumption-and-Constraint-Log.md`.

*Version | Date | Author | Status*
```

---

## Step 2 — Summarize into the Project Management Plan

**Purpose:** Keep the integrating document current, per PMBOK — the PM plan references each subsidiary plan.

**Process steps**
1. Open `02-Planning/Project-Management-Plan.md` (if it does not yet exist, note that `pm-planning` owns it and either create a stub with a `## Scope` heading or hold the summary until it exists — ask the user).
2. Add or refresh a **`## Scope`** section using the block below. Keep it to a short summary that **points to** the full plan — do not duplicate it.
3. Show the change and save.

**Output:** `## Scope` section added/updated in `02-Planning/Project-Management-Plan.md`.

**Scope summary block (paste into the PMP):**

```markdown
## Scope

**Approach.** Project scope is defined, validated, and controlled per the Scope Management Plan (process 5.1). Scope is derived from the Project Charter, BRD, SOW, and discovery workshops.

**Scope baseline.** Project Scope Statement + WBS + WBS Dictionary; set at <milestone> and changed only through Integrated Change Control.

**Acceptance.** Deliverables are formally accepted by <acceptor> against documented acceptance criteria (Validate Scope).

**Control.** Work is checked against the baseline; out-of-scope requests are routed to change control (`pm-changecontrol`). Fixed-scope phases: <list / none>.

**Full plan:** `02-Planning/Scope-Management-Plan.md`.
```

---

## Step 3 — Enrich the Assumption & Constraint Log

**Purpose:** Capture the assumptions and constraints surfaced from the Charter, BRD, SOW, and workshops so scope, schedule, cost, and risk planning inherit them.

**Process steps**
1. Check whether `02-Planning/Assumption-and-Constraint-Log.md` exists; if missing, create it from the template below and tell the user.
2. **Scan the inputs** for:
   - **Assumptions** — things taken as true without proof (e.g. "client SME available 30% from week 3", "test data supplied by the vendor").
   - **Constraints** — fixed limits on scope/time/cost/quality/resources (e.g. SOW fixed-scope phase, go-live date, contracted budget, mandated platform).
3. **Append** each as a new row with a unique ID, type, source (which document/workshop), and owner. **Do not delete or rewrite existing rows** — the log is a living document; add and re-date.
4. Show the added rows for confirmation; on approval, save.

**Output:** appended `02-Planning/Assumption-and-Constraint-Log.md` (created if missing).

**Assumption & Constraint Log template (`.md`):**

```markdown
# Assumption & Constraint Log — <Project Name>

| ID | Type (Assumption/Constraint) | Description | Category (Scope/Schedule/Cost/Quality/Resource/Technical) | Source (Charter/BRD/SOW/Workshop) | Owner | Status (Open/Validated/Invalid/Closed) | Impact if Wrong | Notes |
|----|------------------------------|-------------|-----------------------------------------------------------|-----------------------------------|-------|----------------------------------------|-----------------|-------|
| A-01 | Assumption | | | | | Open | | |
| C-01 | Constraint | | | | | Open | | |

## Document Revisions
| Version | Date | Author | Change |
|---------|------|--------|--------|
| 0.1 | <date> | <PM> | Initial log; assumptions & constraints from scope planning |
```

---

## Chaining summary

- **Planning → here:** `pm-planning` calls this skill at the Scope knowledge area, before Collect Requirements / Define Scope / Create WBS.
- **Here → Planning:** hands back so `pm-planning` produces the Scope Statement, WBS, and WBS Dictionary that **set the Scope Baseline**.
- **Here → Change control:** the Scope Management Plan names `pm-changecontrol` as the route for any baseline change.
- **Here → Acceptance:** the plan names `pm-acceptance` for deliverable sign-off (Validate Scope).

## Completion checklist

- [ ] Project name confirmed; existing files checked (no silent overwrite)
- [ ] Charter, BRD, SOW, and workshop notes read (gaps flagged, not invented)
- [ ] `02-Planning/Scope-Management-Plan.md` drafted, confirmed, and saved
- [ ] `## Scope` summary added/updated in `02-Planning/Project-Management-Plan.md` (points to the full plan, no duplication)
- [ ] `02-Planning/Assumption-and-Constraint-Log.md` enriched with assumptions and constraints (created if missing; existing rows preserved)
- [ ] Fixed-scope phases from the SOW captured
- [ ] User handed back to `pm-planning` for Define Scope → Create WBS (Scope Baseline)

Each deliverable ends with `Version | Date | Author | Status`. The Assumption & Constraint Log is a living document — append and re-date rather than replacing.

---

## Run log

Every run appends a row to **`_process/pm-scopeplan-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-scopeplan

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

`pm-maturityassessment` scores **5.1 Plan Scope Management** from these rows — a run with no row counts as manual work, however good its output.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.
