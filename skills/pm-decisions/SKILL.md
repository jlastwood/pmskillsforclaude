---
name: "pm-decisions"
description: "Run the project Decision Log interactively — set it up during planning, then capture team decisions through their short life cycle (initiation → analysis → conclusion) as they arise from communications. Decision log lives in 03-Executing. Use when the user says 'log a decision', 'record a decision', 'decision log', 'we decided', 'capture this decision', or a meeting/call/email records a choice the team made."
---

# PM — Decisions (Decision Log)

A **chained skill** that records the history of decisions the team makes throughout the project. It is normally invoked in two ways:

1. **From Planning (setup)** — called by `pm-planning` to create the decision log and record the decision-management approach in the Project Management Plan.
2. **From communications (run-time)** — called when a **meeting, call, or email** records a decision the team has made; it captures the decision through its short life cycle and closes it.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), Form 3.4 Decision Log. Related process: Manage Project Knowledge (Executing / Integration Management).

**Where it lives:** the decision log is `03-Executing/Decision-Log.md` — decisions are captured during delivery.

## What a decision is (and isn't)

A **decision** is a choice the team makes **within its own authority** — it does not move a baseline. Typical decisions:
- Change the **schedule order** (sequence work differently within the plan)
- How to **implement a requirement** (design / approach choice)
- How to **allocate resources** (who works on what)
- A response chosen from a **risk mitigation plan**

If the choice would change the agreed scope, schedule, cost, or quality **baseline**, it is **not** a decision — route it to `pm-changecontrol` instead. If it is an unplanned problem needing tracking, that is an **issue** (issue log). Decisions have a **short life cycle** — from initiation through analysis to conclusion, usually a few days.

## Always first — ensure the log exists

At the **start of every run**, check whether `03-Executing/Decision-Log.md` is present. If it is missing, create it from the **Decision Log template** below before doing anything else, and tell the user you created it.

## Show your work

- Announce the mode and step on its own line, e.g. `▶ Run-time — Step 3: Conclusion (DEC-012)`.
- As you work, call out the sub-step (e.g. "Now recording the options considered…").
- After writing, confirm what changed and where, e.g. `✓ Logged DEC-012 in 03-Executing/Decision-Log.md (status: Concluded)`, and name the next step or hand-off.

---

## Mode A — Setup (chained from Planning)

**Purpose:** Make the project ready to record decisions: create the log and document how decisions are handled and where they live.

**Inputs**
- Project Management Plan and RACI / roles (`02-Planning/`) — who has authority to decide what
- Stakeholder Register / Team directory — the deciders

**Process steps**
1. **Ensure the log** `03-Executing/Decision-Log.md` exists (create from template if not).
2. **Confirm authority** — which roles may decide schedule order, requirement approach, resource allocation, and risk responses (from the RACI). Anything beyond authority is a change (→ `pm-changecontrol`).
3. **Write the decision-management overview into the plan** — add or update a **`## Decision Management`** section in `02-Planning/Project-Management-Plan.md` using the **Decision Management overview** block below. It must state: the process (initiation → analysis → conclusion), the people and their authority, that recent decisions feed the weekly status report, and the **location of the decision log**.
4. Show both artifacts for the user to confirm; on confirmation, save.

**Outputs**
- `03-Executing/Decision-Log.md` (created if missing)
- `## Decision Management` section added/updated in the Project Management Plan

**Decision Management overview (paste into the plan):**

```markdown
## Decision Management

**Purpose.** The decision log records the history of decisions the team makes within its authority throughout the project — so choices and their rationale are traceable.

**Life cycle (a few days).**
1. **Initiation** — a decision is needed; the topic/question is logged with its source.
2. **Analysis** — options are considered by the responsible role(s).
3. **Conclusion** — the decision is made and recorded with rationale and decider.

**What is logged here.** Decisions within team authority — e.g. schedule ordering, how to implement a requirement, resource allocation, or a response chosen from a risk mitigation plan. Choices that move a baseline are **changes** (see Change Management → `pm-changecontrol`), not decisions.

**People & authority.**
| Role | May decide | 
|------|------------|
| Project Manager | Schedule order, resource allocation within plan |
| Technical Lead | How to implement a requirement, technical approach |
| Risk owner | Response from the agreed risk mitigation plan |
| <role> | <authority> |

**Reporting.** The most recent decisions (last ~7 days) are reported in the **weekly status report** (`pm-statusreport`).

**Decision log location:** `03-Executing/Decision-Log.md`.
```

---

## Mode B — Record a decision (chained from communications)

**Trigger:** a meeting, call, or email records that the team has decided something (or needs to). (When the source is a Teams meeting, `pm-transcripts` can extract decisions first.)

**Inputs**
- The triggering communication (meeting note, call summary, or email) — offer to pull from the read connector
- The decision log and, if relevant, the risk register (for risk-response decisions)

**Process steps**
1. **Initiation** — confirm this is a **decision within authority** (not a baseline change → `pm-changecontrol`, not an issue → issue log). Log the topic with a new ID (DEC-###), date, source, and the decision needed; status **Initiated**.
2. **Analysis** — record the options considered and the reasoning; note who is deciding and their authority; status **Under analysis**.
3. **Conclusion** — record the decision made, the rationale, the decider, and the category (**Schedule order / Requirement implementation / Resource allocation / Risk response / Other**); link to any related risk, requirement, or change; set status **Concluded** with the conclusion date.
4. **Report** — flag it for the next **weekly status report** if concluded within the reporting window.
5. Show the entry for the user to confirm; on confirmation, save.

**Output**
- Updated `03-Executing/Decision-Log.md`

**Decision Log template (`.md`)** — one row per decision:

```markdown
# Decision Log — <Project Name>

History of decisions made by the team within their authority.

| ID | Date Raised | Source (Meeting/Call/Email) | Decision Needed / Topic | Options Considered | Decision Made | Rationale | Category (Schedule/Requirement/Resource/Risk response/Other) | Decided By | Authority | Status (Initiated/Under analysis/Concluded) | Date Concluded | Related (Risk/Change/Req ID) | Notes |
|----|-------------|-----------------------------|-------------------------|--------------------|---------------|-----------|--------------------------------------------------------------|------------|-----------|---------------------------------------------|----------------|------------------------------|-------|
| DEC-001 | | | | | | | | | | Initiated | | | |

*Version | Date | Author | Status*
```

---

## Chaining summary

- **Planning → here:** `pm-planning` calls Mode A to create the log and document the approach.
- **Communications → here:** a meeting (`pm-transcripts`), call, or email calls Mode B to record a decision.
- **Here → Reporting:** recent concluded decisions feed the weekly status report (`pm-statusreport`).
- **Boundary:** baseline-moving choices go to `pm-changecontrol`; unplanned problems go to the issue log (`pm-executing`).

## Completion checklist

- [ ] `03-Executing/Decision-Log.md` exists
- [ ] Decision-management approach recorded in the Project Management Plan (process, authority, reporting, location)
- [ ] Each decision logged with a unique ID and source
- [ ] Life cycle captured: initiation → analysis → conclusion
- [ ] Decider and authority recorded; confirmed it is within authority (not a change)
- [ ] Recent decisions flagged for the weekly status report

Each deliverable ends with `Version | Date | Author | Status`. The log is a living document — append and re-date rather than replacing.

---

## Run log

Every run appends a row to **`_process/pm-decisions-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-decisions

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

`pm-maturityassessment` scores **4.4 Manage Project Knowledge** from these rows — a run with no row counts as manual work, however good its output.
