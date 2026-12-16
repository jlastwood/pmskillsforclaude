---
name: "pm-changecontrol"
description: "Run Integrated Change Control interactively — set up the change register and change-management approach during planning, then log, assess, decide, and close change requests as they arise from communications (meetings, calls, emails). Change register lives in 04-Monitoring. Use when the user says 'raise a change request', 'change control', 'log a change', 'change register', 'CCB', 'impact assessment', 'is this a change?', or a meeting/call/email surfaces a possible scope change."
---

# PM — Change Control (Integrated Change Control)

A **chained skill**. It is normally invoked in two ways:

1. **From Planning (setup)** — called by `pm-planning` to stand up the change register and record the change-management approach in the Project Management Plan.
2. **From communications (run-time)** — called later when a **meeting, call, or email** surfaces a possible change; it logs the request, assesses impact, routes it for a decision, and records the outcome.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), Forms 2.39 Change Management Plan, 3.2 Change Request, 3.3 Change Log. Process: Perform Integrated Change Control (Monitoring & Controlling / Integration Management).

**Where things live:** the authoritative change register is `04-Monitoring/Change-Register.md` — Integrated Change Control belongs to Monitoring & Controlling. The change-management *approach* is described in `02-Planning/`.

## Always first — ensure the register exists

At the **start of every run**, check whether `04-Monitoring/Change-Register.md` is present. If it is missing, create it from the **Change Register template** below before doing anything else, and tell the user you created it.

## Show your work

Narrate the sequence as you go so the user always knows where they are:
- Announce the mode and step on its own line, e.g. `▶ Run-time — Step 2: Impact assessment (CR-004)`.
- As you work, call out the sub-step (e.g. "Now scoring schedule impact against the baseline…").
- After writing, confirm what changed and where, e.g. `✓ Logged CR-004 in 04-Monitoring/Change-Register.md (status: Submitted)`, and name the next step or hand-off.

---

## Decision timeline & outcomes

**Every change is time-boxed to a decision — a change is never paused or left open indefinitely.**

**Timeline (normally 2 weeks / 10 business days from logging to decision):**
- **Impact analysis & proposal — 2–3 business days.** The team completes the impact assessment
  and the proposed options, **running a workshop if needed** to work them through.
- **Client decision — 5 business days.** The client is then given **5 business days** to make
  the decision.
- If no decision is reached by the deadline, **escalate** (PM → CCB → Sponsor) to force a
  disposition — do not leave the change open past its window.

**Outcomes (a change resolves to exactly one):**
- **Accepted** → the change is approved; we **replan** (update the affected baselines/documents
  via `pm-monitoring`) and implement it.
- **Closed** → not proceeding now, for one of these reasons:
  - **Future improvement** — parked on the improvements list (add to
    `03-Executing/Process-Improvement-Log.md`).
  - **Not needed** — no longer required / withdrawn.
  - **Rejected** — declined (a reason is required).
- **Reopened** — a **Closed** change can be **reopened at a later time**, which starts a fresh
  assessment/decision cycle.

**Not allowed:** *Paused* or *Deferred-indefinitely*. A change is either progressing to a
decision inside its window, **Accepted**, **Closed**, or later **Reopened** — never parked open.

---

## Mode A — Setup (chained from Planning)

**Purpose:** Make the project ready to control change: create the register and document how change will be handled.

**Inputs**
- Project Management Plan and baselines (scope, schedule, cost) from `02-Planning/`
- Stakeholder Register (`01-Initiating/`) — to name the people and the decision authority
- Governance / delegation thresholds (who can approve what)

**Process steps**
1. **Ensure the register** `04-Monitoring/Change-Register.md` exists (create from template if not).
2. **Define the people** — Requester, Project Manager (owns the process), Change Control Board (CCB) / approver(s), Sponsor (for threshold breaches), and impacted leads consulted (technical / commercial).
3. **Define thresholds** — what can the PM approve vs. what must go to the CCB / sponsor (e.g. by cost, schedule days, or scope impact).
4. **Write the change-management overview into the plan** — add or update a **`## Change Management`** section in `02-Planning/Project-Management-Plan.md` (or `02-Planning/Change-Management-Plan.md` if that is where subsidiary plans live) using the **Change Management overview** block below. It must state: an overview of the skill's steps, the people and their roles, the process, and the **location of the change register**.
5. Show both artifacts for the user to confirm; on confirmation, save.

**Outputs**
- `04-Monitoring/Change-Register.md` (created if missing)
- `## Change Management` section added/updated in the Project Management Plan

**Change Management overview (paste into the plan):**

```markdown
## Change Management

**Purpose.** All changes to the agreed scope, schedule, cost, or quality baselines are controlled through Integrated Change Control. <Note fixed-scope phases, e.g. "Phase 1 is fixed scope.">

**Process (run via the `pm-changecontrol` skill).**
1. **Identify** — a requester raises a possible change (via meeting, call, or email).
2. **Log** — the PM records it in the change register with a unique ID.
3. **Assess impact** — on scope, schedule, cost, quality, resources, and risk. Analysis and a proposal are completed in **2–3 business days** (with a workshop if needed).
4. **Recommend** — the PM recommends Accept or Close (future improvement / not needed / rejected).
5. **Decide** — the decision authority (per thresholds below) dispositions it; the client has **5 business days** to decide. Total window normally **2 weeks**; escalate if it lapses. Changes are never paused or left open indefinitely.
6. **Update on Accept** — on acceptance, we **replan**: affected baselines and documents are updated (Integrated Change Control, `pm-monitoring`).
7. **Communicate & close** — the outcome is communicated to stakeholders and the register updated. A **Closed** change may be **Reopened** later, starting a fresh cycle.

**People.**
| Role | Who | Responsibility |
|------|-----|----------------|
| Requester | <any stakeholder / SME> | Raises the request |
| Project Manager | <name> | Logs, assesses, recommends, coordinates |
| Change Control Board (CCB) | <names> | Approves / rejects within authority |
| Sponsor | <name> | Approves threshold breaches |
| Impacted leads | <technical / commercial> | Consulted on impact |

**Decision thresholds.** PM may approve up to <e.g. £X / N days / no scope change>; above that goes to the CCB; <threshold> goes to the Sponsor.

**Change register location:** `04-Monitoring/Change-Register.md`.
```

---

## Mode B — Process a change (chained from communications)

**Trigger:** a meeting, call, or email raises something that may sit outside the agreed baselines. (When the source is a Teams meeting, `pm-transcripts` can extract it first.)

**Inputs**
- The triggering communication (meeting note, call summary, or email) — offer to pull from the read connector
- The change register and the baselines it is measured against

**Process steps**
1. **Identify & triage** — confirm this is a *change* (outside agreed scope/baseline), not clarification or defect. If not a change, note it and stop.
2. **Log** — add a row to `04-Monitoring/Change-Register.md` with a new ID (CR-###), source, requester, date, description, reason, and the **decision-due date** (default **2 weeks** out); status **Submitted**.
3. **Assess impact** — evaluate impact on **scope, schedule, cost, quality, resources, and risk**, and the impact of *not* doing it. Complete the assessment and a proposal in **2–3 business days**, running a **workshop if needed**; status **Under assessment**.
4. **Recommend** — PM recommends **Accept** or **Close** (future improvement / not needed / rejected), with rationale.
5. **Decide** — route to the authority per the thresholds in the plan (PM / CCB / Sponsor); the **client has 5 business days** to decide. Record who decided and when; status **Awaiting decision** until then. If the window lapses, **escalate** — never leave it open or paused.
6. **Update on Accept** — set status **Accepted** and **replan**: hand to `pm-monitoring` (Perform Integrated Change Control) to update the affected baselines and documents; note the linkage in the register; **Implemented** once done.
7. **Close & communicate** — if not accepted, set status **Closed** with a **close reason** (Future improvement → add to `03-Executing/Process-Improvement-Log.md`; Not needed; or Rejected). Communicate the outcome to stakeholders (offer to draft the reply/email). A Closed change can later be **Reopened**, which restarts the cycle with a new decision-due date.

**Outputs**
- Updated `04-Monitoring/Change-Register.md`
- Optional per-change record `04-Monitoring/Change-Requests/CR-###.md` (use the Change Request template) for anything needing full detail

**Change Register template (`.md`)** — one row per change:

```markdown
# Change Register — <Project Name>

Location of record for all change requests under Integrated Change Control.

| ID | Date Raised | Decision Due (≈2 wks) | Source (Meeting/Call/Email) | Requester | Description | Reason | Category (Scope/Schedule/Cost/Quality) | Scope Impact | Schedule Impact | Cost Impact | Quality/Risk Impact | Priority | Recommendation (Accept/Close) | Decision Authority | Status (Submitted/Under assessment/Awaiting decision/Accepted/Implemented/Closed/Reopened) | Close Reason (Future improvement/Not needed/Rejected) | Decided By | Decision Date | Baseline Updated? | Notes |
|----|-------------|-----------------------|-----------------------------|-----------|-------------|--------|----------------------------------------|--------------|-----------------|-------------|---------------------|----------|-------------------------------|--------------------|-------------------------------------------------------------------------------------------|-------------------------------------------------------|------------|---------------|-------------------|-------|
| CR-001 | | | | | | | | | | | | | | | Submitted | | | | No | |

*Version | Date | Author | Status*
```

**Change Request template (`.md`)** — for a full single record when needed:

```markdown
# Change Request CR-### — <Project Name>

- **Raised:** <date> · **Decision due:** <date, ≈2 weeks> · **Source:** <meeting / call / email> · **Requester:** <name>
- **Category:** Scope | Schedule | Cost | Quality | Other

## Description
<what is being requested>

## Reason / Justification
<why — and the impact of NOT doing it>

## Impact Assessment
- **Scope:** <…>
- **Schedule:** <days / milestones affected>
- **Cost:** <amount>
- **Quality:** <…>
- **Resources:** <…>
- **Existing risks:** <effect on registered risks, by R-### ID; do not add risks>

## Recommendation
<Accept / Close (Future improvement | Not needed | Rejected)> — <rationale>

## Decision
- **Analysis & proposal:** <2–3 business days, workshop if needed> · **Client decision window:** <5 business days> · **Decision due:** <date>
- **Authority:** <PM / CCB / Sponsor> · **Decision:** <Accepted / Closed — reason> · **Date:** <date>
- **On Accept — replan:** <scope / schedule / cost baselines updated via pm-monitoring> · **On Close (Future improvement):** <added to Process-Improvement-Log> · **Communicated:** <to whom, when>
- **Reopened:** <date, if applicable — restarts the cycle>

*Version | Date | Author | Status*
```

---

## Chaining summary

- **Planning → here:** `pm-planning` calls Mode A to create the register and document the approach.
- **Communications → here:** a meeting (`pm-transcripts`), call, or email calls Mode B to process a specific change.
- **Here → Monitoring:** approved changes hand to `pm-monitoring` (Perform Integrated Change Control) to update baselines.

## Completion checklist

- [ ] `04-Monitoring/Change-Register.md` exists
- [ ] Change-management approach recorded in the Project Management Plan (people, process, thresholds, register location)
- [ ] Each change logged with a unique ID and source
- [ ] Impact assessed across scope/schedule/cost/quality/resources/risk (analysis & proposal in 2–3 days, workshop if needed)
- [ ] Decision-due date set (≈2 weeks); client given 5 business days; escalated if the window lapses — never left paused/open
- [ ] Decision recorded with authority and date; outcome is Accepted or Closed (Future improvement / Not needed / Rejected)
- [ ] Accepted changes trigger a replan and route to `pm-monitoring` for baseline update; Future-improvement closes route to the Process Improvement Log
- [ ] Outcome communicated and status set; reopened changes restart the cycle

Each deliverable ends with `Version | Date | Author | Status`. The register is a living document — append and re-date rather than replacing.

---

## Run log

Every run appends a row to **`_process/pm-changecontrol-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-changecontrol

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

`pm-maturityassessment` scores **13.3 Manage Stakeholder Engagement; 4.6 Perform Integrated Change Control** from these rows — a run with no row counts as manual work, however good its output.
