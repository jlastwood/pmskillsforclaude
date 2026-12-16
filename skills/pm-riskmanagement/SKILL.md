---
name: "pm-riskmanagement"
description: "Scheduled project risk management. Runs ONLY when scheduled as a recurring task, when explicitly invoked by name ('run pm-riskmanagement'), or when called by pm-initiating (first draft register) or pm-planning. Do NOT trigger on casual phrases like 'assess risk', 'what are the risks', 'what could go wrong', or 'risk review'. First run establishes the Risk Register, assesses stakeholder risk appetite, ranks the cost/time/scope/quality constraints, summarises the risk process into the Project Management Plan, and produces an initial report to discuss with key stakeholders. Each weekly run scans project knowledge (documents, processes, communications, decisions) for new risks, reassesses every open risk for changed probability and possible closure (timing/seasonal factors), classifies impact against scope/quality/time/cost, recommends mitigations, updates the register, and outputs a weekly risk report with an open-risk summary and important risks to monitor. All risk outputs (register and reports) live in 04-Monitoring."
---

# PM Risk Management

Risk management runs **on a schedule**. The **first run** stands the process up; every
**weekly run** thereafter scans the project's knowledge, reassesses the risks as conditions
change, and produces a weekly risk report.

**PMBOK processes owned:** **11.1 Plan Risk Management** (the risk approach, categories and
scoring scheme, set on the first run), **11.2 Identify Risks**, **11.3 Perform Qualitative Risk
Analysis**, **11.4 Perform Quantitative Risk Analysis**, **11.5 Plan Risk Responses** and
**11.7 Monitor Risks** (the scheduled reassessment). **11.6 Implement Risk Responses** is carried
out by the response owners and tracked in `03-Executing/Issue-Log.md`.

**The Risk Register lives at `04-Monitoring/Risk-Register.md`** — maintained through Monitoring &
Controlling, not baselined in Planning. Every other skill reads it there.

**Invocation is deliberate, not conversational.** This skill runs **only** when it is
**scheduled** (a recurring weekly task), when the user **explicitly names it** ("run
pm-riskmanagement"), or when `pm-initiating` or `pm-planning` calls it. It must **not** be launched because someone said "assess risk", "what
are the risks", "what could go wrong", or similar in passing. If risk comes up in
conversation, answer normally — do not start this skill.

**Spine:** the Risk Register at `04-Monitoring/Risk-Register.md` (established on the first run,
maintained live thereafter). Resolve its path from the workspace; **enrich** it — never
silently replace prior entries. An **opportunity** is an upside risk; treat it the same way.

**Decide which run this is:**
- **Called by `pm-initiating`:** run the *Initiating draft* below.
- **No register, or the register header has no risk appetite or constraint ranking** (including
  an initiating draft): run **Part A** (keeping any existing entries), then the weekly cycle.
- **Otherwise:** go straight to **Part B — Weekly run**.

---

# INITIATING DRAFT — first high-level register

Produce the **first draft** of `04-Monitoring/Risk-Register.md` as an output of initiating.
Work top down from the Charter's objectives, success criteria and constraints, then the
stakeholders, project profile and all other available project knowledge. Keep to
**high-level risks**. Use the Step 4 template, always with a **Source**. Present them as
**Proposed**; those the user accepts become **Open**, and rejected ones become **Closed**
(reason: rejected). Mark the header *Draft — appetite and constraint ranking to be set in
planning*. Skip the PMP summary and weekly report until then.

---

# PART A — FIRST RUN (setup, once)

## A1 — Establish the Risk Register
Create `04-Monitoring/Risk-Register.md` with the entry template (Part B, Step 4) and a header
recording the project, the owner of the risk process, and the review cadence (weekly).

## A2 — Assess the stakeholders' approach to risk and set the goals
Before scoring anything, learn how this project's stakeholders **feel about risk** — their
**risk appetite/tolerance** (risk-averse, neutral, or risk-seeking) and what they most want
protected. Capture it from the Stakeholder Register / charter, or ask the key stakeholders.
Set the **risk-management goals** for the project accordingly (e.g. "protect the go-live
date above all", "no cost overrun", "quality is non-negotiable").

## A3 — Rank the constraints (the risk triangle: cost, time, scope, quality)
Risk is judged against four project constraints — **cost, time, scope, quality**. With the
stakeholders, **rank these in order of importance** for this project. The ranking sets how
impact is weighted: a risk that hits the top-ranked constraint is more serious than one that
hits the lowest. Record the ranking in the register header and the PMP — it is the yardstick
every impact assessment uses.

## A4 — Summarise the risk process into the Project Management Plan
Write a short **Risk Management** summary into `02-Planning/Project-Management-Plan.md`
(create/refresh a `## Risk Management` section): the process (weekly scan + reassessment via
this skill), the risk owner, the stakeholders' risk appetite and goals (A2), the ranked
constraints (A3), the scoring scale, and how mitigations are agreed and funded. Keep it a
summary that points to the register, not a duplicate.

## A5 — Build the initial register and discuss with key stakeholders
Run the weekly cycle (Part B) once to populate the register, then **present the initial risk
report to the key stakeholders** for discussion — walk them through the top risks, the impact
classification, and the proposed mitigations, and record their input and any decisions
(route decisions to `pm-decisions`). The first report is a conversation, not just a document.

---

# PART B — WEEKLY RUN (every week)

Risks are monitored and updated **weekly, based on all inputs**.

## B1 — Load the register and set the run date
Read the register and note the **last run date**, so probability changes can be measured
against it. Load the ranked constraints and risk goals from the header/PMP.

## B2 — Scan all available project knowledge: update, close and propose

**Only this skill identifies risks, and only from the top down. It cannot be done bottom up.**
Start with the project's objectives, success criteria and ranked constraints (cost, time,
scope, quality), then work down through scope and deliverables, WBS and work packages, and
schedule, cost, resources and procurement. At each level ask what could stop the level above
from being met. Potential issues raised by other skills are evidence to weigh in this review;
never convert one into a risk on its own.
Scan **all available project knowledge**: every project folder (`00-Sales` to `05-Closing`,
`ClientFolder`, `_process`) and any connected mail, drive or meeting sources. For each scan,
**update** existing risks, **close** those no longer live, and **propose** new ones. At minimum
read across these four sources, resolving paths from the directory map. Where a source is
external or client/supplier-confidential (a contract, SOW, invoice, incoming email), read it
through **`pm-redact`** first.

- **Documents** — Charter, scope statement, requirements (BRD/PRD), WBS, schedule, cost
  baseline, quality plan, procurement, contracts/SOWs. *Signals:* assumptions/constraints,
  single-source dependencies, aggressive dates, thin acceptance criteria, unpriced scope,
  unresolved TBCs, fixed-price scope that keeps growing.
- **Processes** — how the work runs (hand-offs, environments, release, testing). *Signals:*
  manual steps, missing owners, no rollback, weak hand-offs, key-person dependencies,
  capacity gaps.
- **Communications** — meeting transcripts/summaries, status reports, emails. *Signals:*
  slipping dates, repeated blockers, unanswered questions, low sentiment, missing required
  decision-makers, stakeholder resistance.
- **Decisions** — Decision Log (`03-Executing/Decision-Log.md`) and change register
  (`04-Monitoring/Change-Register.md`). *Signals:* thin-evidence or reversed decisions,
  scope-expanding changes, deferred decisions blocking the critical path.

Add each **new** risk with status **Proposed** (Step 4 template); it becomes **Open** when the
user accepts it. In an unattended run it stays Proposed. Check for duplicates first — one risk,
one ID. **Keep the source:** never overwrite or delete a **Source**; add further sources with
their date.

## B3 — Reassess every open risk (risks do not stay the same)
Walk every **open** risk and re-judge it against current conditions:

- **Is it now closed?** Its window passed, cause removed, threatened work done, or mitigation
  fully effective → **Status: Closed**, record why and when.
- **Has the probability changed?** State the direction — **more likely / less likely /
  unchanged** — with the reason:
  - **Timing / phase** — a risk on a finishing phase gets less likely; one on an upcoming
    phase gets more likely as it nears.
  - **Seasonal / calendar factors** — conditions shift with the calendar. *Example: a
    weather/snow-disruption risk is lower in summer and rises going into winter.* Score to
    the time of year, not the original value.
  - **New information** — a decision, change, mitigation progress, or event since last run.
- **Re-score.** Update probability × impact → priority. Set **Last reviewed** to this run.
  A risk that has **occurred** becomes an **issue** — route it to the issue log and, if it
  forces a plan change, to `pm-changecontrol`.

## B4 — Classify the impact (scope / quality / time / cost — or multiple)
For every risk, classify **which constraint(s) the impact lands on: scope, quality, time,
cost, or multiple.** Weight the severity using the **ranked constraints** (A3) — a risk on
the top-ranked constraint scores higher. Record the constraint(s) hit against the entry.

## B5 — Recommend mitigations (and, if agreed, add them to the plan)
For each significant risk, propose a **response** and concrete **mitigations to reduce the
impact**, matched to the constraint hit. Discuss them with the stakeholders; **if they agree,
add the mitigation to the plan** (schedule/cost/resource/scope as relevant) and route the
change through `pm-changecontrol` where it moves a baseline. The mitigation menu:

- **Cost impact** → **budget contingency** (contingency reserve sized to the exposure).
- **Any impact, transferable** → **insurance** or contractual transfer.
- **Quality impact** → **peer review**, **quality checks**, and **more-skilled resources**.
- **Resource/key-person impact** → **additional resources** and **skilled backup resources**.
- **Time impact** → **schedule buffers** on the affected path.
- **Scope impact** → confirm whether **scope is firm and fixed** or whether there are
  **optional requirements** that can be dropped or deferred to absorb the risk (MoSCoW).

Record the chosen response, owner, trigger (early-warning sign), and any reserve/buffer.

## Step 4 — Register / update entry template
```markdown
### R-NNN: <short title>

* **Statement:** Because <cause>, <risk event> may occur, leading to <effect on objective>.
* **Type:** Threat | Opportunity
* **Category:** Scope | Schedule | Cost | Quality | Resource | Procurement | Technical | External | Stakeholder | Governance
* **Source:** <document / process / communication / decision it was found in, with date — kept; add, never overwrite>
* **Probability:** Very Low | Low | Medium | High | Very High
* **Probability trend:** ↑ more likely | ↓ less likely | → unchanged  (vs last run — with reason)
* **Impact:** Very Low | Low | Medium | High | Very High
* **Impact on constraints:** Scope | Quality | Time | Cost | Multiple  (weighted by the ranked constraints)
* **Score / Priority:** <P×I score> → Critical | High | Medium | Low
* **Response strategy:** Avoid | Transfer | Mitigate | Accept  (Opportunity: Exploit | Share | Enhance | Accept)
* **Mitigation:** <e.g. budget contingency / insurance / peer review / added or skilled resources / schedule buffer / drop-optional-scope> · **Trigger:** <early warning sign>
* **Response approved:** Yes (who, date) | No
* **Added to plan?:** Yes (ref) | No
* **Owner:** <named risk owner>
* **Status:** Proposed | Open | Mitigating | Closed | Occurred (→ issue)
* **Raised:** YYYY-MM-DD | **Last reviewed:** YYYY-MM-DD | **Closed:** YYYY-MM-DD + reason
```

**Probability–impact matrix (for scoring):**

| P \ I | Very Low | Low | Medium | High | Very High |
|-------|----------|-----|--------|------|-----------|
| **Very High** | Medium | High | High | Critical | Critical |
| **High** | Medium | Medium | High | High | Critical |
| **Medium** | Low | Medium | Medium | High | High |
| **Low** | Low | Low | Medium | Medium | High |
| **Very Low** | Low | Low | Low | Medium | Medium |

## B6 — Produce the weekly risk report
Write the week's report (e.g. `04-Monitoring/Risk-Report-YYYY-Www.md`) in three parts:

1. **Risk report** — what changed this week: new risks, risks closed (with reason),
   probability moves (↑/↓ with reason), constraint impacts, and any risk that became an issue.
2. **Summary of open risks** — the full open register, sorted by priority (Critical → Low),
   each with probability, impact, constraint(s) hit, score, trend, mitigation, owner, status.
3. **Important risks to monitor** — the watch-list: Critical/High risks and any whose
   probability is **rising**, each with its trigger and the owner watching it.

## B7 — Report back
State: risks proposed (awaiting acceptance), risks updated, risks closed, probability moves with reasons, constraint impacts, any new
issue, mitigations agreed/added to the plan, and where the report and register were saved.
Feed the **important risks to monitor** into `pm-statusreport` and `pm-monitoring`; route
changes to `pm-changecontrol` and decisions to `pm-decisions`.

---

## Run log

Every run appends a row to **`_process/pm-riskmanagement-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-riskmanagement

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

`pm-maturityassessment` scores **11.1 Plan Risk Management; 11.2 Identify Risks; 11.3 Perform Qualitative Risk Analysis; 11.4 Perform Quantitative Risk Analysis; 11.5 Plan Risk Responses; 11.6 Implement Risk Responses; 11.7 Monitor Risks** from these rows — a run with no row counts as manual work, however good its output.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.

---

## Notes on judgement

- **Runs on a schedule, not on a phrase.** Only a scheduled run or an explicit
  "run pm-riskmanagement" starts this skill.
- **Set the appetite and the ranking first.** How stakeholders weigh cost, time, scope, and
  quality decides what "high impact" means — do it on the first run and honour it every week.
- **Risks are not static.** Every weekly run re-judges probability up or down and closes what
  is no longer probable — timing and seasonal factors move the numbers.
- **Classify the impact.** Always name the constraint(s) hit — scope, quality, time, cost, or
  multiple — not just a severity.
- **Mitigations are agreed, then funded.** A mitigation the stakeholders accept goes into the
  plan (contingency, buffer, resource, or scope decision); one they don't is not pretended.
- **A risk that occurred is an issue.** Move it; don't leave it as "high probability" forever.
- **Every risk has one owner. Opportunities count too.**
