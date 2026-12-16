---
name: "pm-closing"
description: "Run the Closing Process Group interactively — close procurements, obtain final acceptance, close the project or phase, and capture lessons learned. Produces Markdown deliverables in 05-Closing. Use when the user says 'close the project', 'project close-out', 'contract close-out', 'procurement audit', 'lessons learned', or a project/phase is finishing, cancelled, or paused."
---

# PM — Closing Process Group

Facilitates the Closing process with the user: confirming final acceptance, closing contracts, archiving, and capturing lessons, confirming before saving Markdown deliverables to `05-Closing/`.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), Forms 5.1–5.4.

## Purpose of the Closing Process Group

Finalize all activities across all process groups to formally complete the project or phase, transfer the deliverables, release resources, and archive records. There is **1 process** (Close Project or Phase), supported by procurement and contract close-out and a lessons-learned review. Applies equally to a normal finish, a cancellation, or a pause/hold.

## Start — call `pm-runcontroller`

This skill is driven by the **`pm-runcontroller`**. Call it **before any step**. It
**loads or creates the run-log at `_process/pm-closing-run-log.md`, pre-seeded with every step
below as `Pending`, and updates each row to `Done` / `Skipped` / `Failed` with the output path
and timestamp as the run proceeds** — the run-log is written even if the run is abandoned
part-way, and it is the evidence `pm-maturityassessment` scores from. **A process executed
without a run-log row scores as "Manual" no matter how good its output is.**

Each process below is a controller step, reported `▶` at start and `✓`/`⊘` at finish. The **input-sourcing tags** on each Inputs line tell the controller how to source it: `[folder: <path>]` = expected on the shared folder; `[connector]` = pullable from a read connector; `[simulate]` = AI may generate a stand-in if missing; `[required]` = ask before skipping. Default when an input is missing and untagged: ask 30s, then skip.

**The steps the controller drives:** the closing processes listed below.

## Show your work

Narrate the sequence as you go so the user always knows where they are:
- Before each process, announce it on its own line, e.g. `▶ Step 2 of 3 — Close Project or Phase`.
- As you work a process, call out the sub-step you are on (e.g. "Now confirming every deliverable has formal acceptance…") and flag any exception you find.
- After saving a deliverable, state what was produced and where, e.g. `✓ Saved 05-Closing/Lessons-Learned.md`, then name the next step.

## How to run this skill

1. Confirm the **project name** and read the Project Charter (`01-Initiating/`), acceptance records (`04-Monitoring/Formal-Acceptance.md`), and the change/issue/decision logs (`03-Executing/`).
2. Confirm the **closure reason**: completed, cancelled, or paused — this changes emphasis (a cancelled project still needs commercial close-out and lessons).
3. Work the processes below **in order**, announcing each step as described in *Show your work*; for each, gather inputs, draft, **show the draft and confirm/edit**, then save to `05-Closing/`.
4. Verify that all deliverables were formally accepted before final close — if any are outstanding, flag them.
5. Close by confirming the archive location and that organizational process assets (lessons learned) have been updated. The `project-closure` skill can be used for a fuller close-out package.

For every process: **Inputs → Process steps → Outputs.**

---

## Procurement
### Close Procurements — Forms 5.1, 5.2
- **Inputs:** Procurement Management Plan `[folder: 02-Planning/Procurement-Management-Plan.md] [required]`; agreements `[folder: 03-Executing/] [connector] [required]`; contractor status reports `[folder: 04-Monitoring/Contractor-Status-Report.md] [simulate]`; deliverable acceptance `[folder: 04-Monitoring/Formal-Acceptance.md]`.
- **Steps:** Audit the procurement process for lessons; confirm all contract obligations met; settle open claims; formally close each contract.
- **Outputs:** `Procurement-Audit.md`, `Contract-Close-Out.md`.

## Integration
### Close Project or Phase — Form 5.3
- **Inputs:** Project Charter `[folder: 01-Initiating/Project-Charter.md] [required]`; Project Management Plan `[folder: 02-Planning/Project-Management-Plan.md] [required]`; accepted deliverables `[folder: 03-Executing/] [simulate]`; formal acceptance records `[folder: 04-Monitoring/Formal-Acceptance.md] [required]`; business documents (business case, benefits plan) `[folder: 01-Initiating/] [simulate]`; OPAs `[folder: 01-Initiating/] [simulate]`.
- **Steps:**
  1. Confirm work is complete and all deliverables are **formally accepted** (or document what is not, and why, for a cancellation/pause).
  2. Confirm exit/completion criteria from the charter are met.
  3. Transfer the final product/service/result to operations or the customer.
  4. Release project resources.
  5. Finalize financial closure (final costs, close budget).
  6. Archive all project documents to the agreed repository.
  7. Record final project status and sponsor sign-off.
- **Output:** `Project-or-Phase-Close-Out.md`.

## Lessons & Knowledge
### Capture Lessons Learned — Form 5.4
- **Inputs:** All logs (change, issue, decision, risk) `[folder: 03-Executing/] [folder: 04-Monitoring/] [simulate]`; performance reports `[folder: 04-Monitoring/Project-Performance-Report.md] [simulate]`; team input `[connector] [simulate]`.
- **Steps:** Run a retrospective across what went well, what didn't, and what to do differently; categorize by knowledge area; record recommendations as organizational process assets for future projects.
- **Output:** `Lessons-Learned.md`.

---

## Completion checklist

- [ ] `pm-runcontroller` called at start; `_process/pm-closing-run-log.md` written with a row per process
- [ ] Closure reason confirmed (completed / cancelled / paused)
- [ ] All deliverables formally accepted (or exceptions documented)
- [ ] Contracts and procurements closed; procurement audit done
- [ ] Final costs reconciled and budget closed
- [ ] Deliverables transferred; resources released
- [ ] Documents archived to the agreed repository
- [ ] Lessons learned captured and stored as an organizational process asset
- [ ] Final sponsor sign-off recorded

Each deliverable ends with `Version | Date | Author | Status` and a final sign-off block.
