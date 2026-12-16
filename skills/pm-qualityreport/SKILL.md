---
name: "pm-qualityreport"
description: "Monitor and launch project quality during Executing and Monitoring & Controlling. Two jobs: (1) a REPORT scoring three deliverable types — project processes (QA), work-package delivery (QC), and delivered documents — against the Quality Management Plan and its metrics; and (2) an EXECUTION LAUNCHER opening the quality activities that are due (audit findings, test execution, defect/rework actions, retrospectives, and acceptance handed to pm-acceptance). Test cases and defects come from the Test Plan appendix by default; a DevOps/bug system is used only where one is configured. Run the day before and after each delivery/demo, or on demand. Produces a report in 04-Monitoring. Runs under pm-runcontroller."
---

# PM — Quality Report (pm-qualityreport)

Scores the project's quality position against the **Quality Management Plan** and, in the
same run, **launches the quality activities that are due**. It is a Monitoring & Controlling
process that also directs Executing work — it reports the position *and* opens the next
quality actions.

**Deliverable:** `04-Monitoring/quality-week{NN}.html`

**Owner / operator:** the **quality lead** named in the Quality Management Plan §10 (on a
small project, the PM). Scheduled by **`pm-manageteam`** for the **day before and the day
after each delivery/demo**; also runs on demand.

**Authority:** this skill is the **authority on the Quality RAG**. `pm-monitoring` (Quality
dimension) and `pm-statusreport` point at the RAG produced here — the two must agree, and
where they differ, this one wins.

## Show your work

Narrate each step, e.g. `▶ Step 3 — Score work-package delivery`, and confirm what changed
before moving on, e.g. `✓ Step 3 — Score work-package delivery · QC sub-RAG 🟡 · 2 metrics
Grey (no data in the Test Plan yet)`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It loads/creates the run-log at
`_process/pm-qualityreport-run-log.md`, decides the run mode (only-not-done / from-first /
from-step N / rerun N), narrates step start/finish, and resolves each step's declared inputs
(folder → connector → simulate → ask-30s → skip) so this can run start-to-finish unattended
on its scheduled dates. Honor any run parameter passed in (e.g. "rerun step 5"). The ten
steps below are the ordered step list the controller drives.

---

## Guardrails

- **No client or supplier company names** anywhere in the output — use role labels
  ("Client", "Supplier", "External Consultant"), matching `pm-monitoring`.
- **No commercial figures** (rates, prices, margin, contract values, budget or day numbers).
  Cost of quality is expressed **categorically** — prevention / appraisal / internal failure
  / external failure — never in currency. If a source carries a commercial detail, cite its
  record ID (e.g. `CR-003`, `DEC-026`) followed by **"see commercials"** in place of the
  figure.
- **Mask sensitive content** in any defect or bug text you quote.
- **Report what exists — never invent a number.** If testing has not happened, say
  "not yet reported"; do not synthesise a pass rate. **A metric with no source data is
  Grey, not Green**, and Grey is never upgraded to Green to make a report look finished.
  **Grey means the data does not exist** — not that the project lacks a DevOps tool. Test
  cases read from the Test Plan appendix are a full source; score them normally.
- **Never handle credentials.** Do not create, request, revoke, or accept an API token,
  Personal Access Token, or password for a DevOps or bug system — not in the chat, not in
  a file. Where such a tool is configured, read it through a **connector** or through the
  operator's **already signed-in browser**; if neither works, fall back to the Test Plan
  appendix. This never arises on a project that has no such tool, which is the default.

---

## What this skill reports on — three deliverable types

Quality is scored separately for each, because each has a different definition of "good":

1. **Project processes** — are we running the *right processes correctly*? (PMBOK *Manage
   Quality* / QA.) Definition-of-Done adherence, quality-system hygiene, correction-SLA
   adherence, standards conformance, retrospective-action closure.
2. **Work-package delivery** — are the *built increments correct*? (PMBOK *Control Quality*
   / QC.) Test pass rate, open defects by severity, escaped defects, rework, data-migration
   reconciliation, and the per-iteration quality gate for each increment.
3. **Delivered documents** — are the *documents fit for purpose*? Requirements (PRD), user
   guides, plans — reviewed by their named reviewer, under revision discipline, current
   (not stale), and accepted where acceptance is required.

The metrics behind these are the ones **defined in `02-Planning/Quality-Metrics.md`** by
`pm-qualityplan`. This skill **computes** them; it does not invent new ones. If that file
is missing, or a metric has no data in the source of record established in Step 1.1,
report the metric Grey and name the blocker.

---

## Step 1 — Gather inputs

**Inputs**
- `02-Planning/Quality-Management-Plan.md` `[folder: 02-Planning/Quality-Management-Plan.md] [required]`
- `02-Planning/Quality-Metrics.md` `[folder: 02-Planning/Quality-Metrics.md] [required]`
- `02-Planning/WBS.md` `[folder: 02-Planning/WBS.md]`
- `02-Planning/Product-Requirements-Document.md` `[folder: 02-Planning/Product-Requirements-Document.md]`
- `02-Planning/Requirements-Traceability-Matrix.md` `[folder: 02-Planning/Requirements-Traceability-Matrix.md]`
- `02-Planning/Tools-and-Technology.md` `[folder: 02-Planning/Tools-and-Technology.md] [required]`
- `03-Executing/Acceptance-Log.md` `[folder: 03-Executing/Acceptance-Log.md]`
- `03-Executing/Process-Improvement-Log.md` `[folder: 03-Executing/Process-Improvement-Log.md]`
- `03-Executing/Team-Roster.md` `[folder: 03-Executing/Team-Roster.md]`
- `03-Executing/Team-Events-Calendar.md` `[folder: 03-Executing/Team-Events-Calendar.md]`
- `04-Monitoring/Change-Register.md` `[folder: 04-Monitoring/Change-Register.md]`
- `02-Planning/Test-Plan.md` — **Appendix A (test cases) is the default source** `[folder: 02-Planning/Test-Plan.md] [required]`
- Test cases and defects from a DevOps/bug system — **only if one is configured** `[connector]`

| Input | Where it lives | What to extract |
|---|---|---|
| **Quality Management Plan** — the yardstick | `02-Planning/Quality-Management-Plan.md` | The Definition of Done and Definition of Accepted (§3), the QA cycle (§4), test approach (§5), per-iteration quality gates (§6), defect management and routing (§7), cost of quality (§9), roles (§10). |
| **Quality Metrics** | `02-Planning/Quality-Metrics.md` | The live metric list with **definitions and targets**. This is the metrics table's source — read it, don't assume the defaults. |
| **Work packages** | `02-Planning/WBS.md`, `02-Planning/Project-Schedule.md`, `02-Planning/WBS-Dictionary.md`, `03-Executing/Delivery-Log.md` | Work packages/increments, their status (Done / Delivered / Accepted), phase, and the acceptance-trigger milestone dates. Source for deliverable-type 2. |
| **Requirements** | `02-Planning/Product-Requirements-Document.md`, `Requirements-Traceability-Matrix.md` | Requirement categories and acceptance criteria; the RTM gives first-pass acceptance and traceability of tests to requirements. |
| **Acceptance Log** | `03-Executing/Acceptance-Log.md` | `ACC-NNN` records — what is formally **Accepted**, and any conditions still open. Confirms the Accepted gate for both documents and work packages. |
| **Change Register** | `04-Monitoring/Change-Register.md` | Open/closed change requests — separates a genuine **change** from a **defect**, and flags any requirement whose acceptance is blocked by an open CR. |
| **Process Improvement Log** | `03-Executing/Process-Improvement-Log.md` | Open improvement actions and whether prior retrospective actions were closed. |
| **Test Plan — Appendix A (test cases)** · **the default source** | `02-Planning/Test-Plan.md` | The planned test cases with their state, source, and work package — plus planned counts and coverage by requirement category, and the plan's version/status. **This is where test cases are read from unless a DevOps/bug system is configured.** |
| **Test Plan — Appendix B (defects)** · **the default source** | `02-Planning/Test-Plan.md` | Logged defects with severity, state, owner, and raised date. Feeds the open-severity, escape-rate and correction-SLA metrics when there is no bug system. |
| **DevOps / bug system** · **only if configured** | The tools named in `02-Planning/Tools-and-Technology.md` (rows *Quality — Test cases*, *Quality — Bugs / defects*, *Quality — Source control*) | Test cases and state; defects by severity, state, and age. Used **in place of** the Test Plan appendices when the project has actually set a tool up. |
| **Team Roster** | `03-Executing/Team-Roster.md` | Who owns which deliverable, who reviews, who the quality lead is — for assigning the actions Step 8 opens. |
| **Delivery/demo dates** | `03-Executing/Team-Events-Calendar.md` | Which demos have been held this period — the execution trigger in Step 3. |

### Step 1.1 — Establish the source of record for test cases and defects

**The Test Plan appendix is the default.** Most projects do not run a DevOps or bug system,
and a Markdown appendix in `02-Planning/Test-Plan.md` is a perfectly legitimate source — it
is **not** a degraded fallback and metrics computed from it are **not Grey**.

Decide the source once, at the top of the run:

1. **Read the *Quality — Test cases* and *Quality — Bugs / defects* rows in
   `02-Planning/Tools-and-Technology.md`.**
2. **If both rows are empty, "N/A", "none", or "the Test Plan"** — the project has not set a
   tool up. **Use `02-Planning/Test-Plan.md` Appendix A (test cases) and Appendix B
   (defects).** This is the normal case. Do not ask the user to connect anything, and do not
   mark anything Grey on account of there being no tool.
3. **If a tool *is* named**, use it in place of the appendices, reaching it by:
   - **a connected MCP connector** for that tool — the preferred path; or
   - **the operator's already signed-in browser**, reading the rendered board/list pages
     (ask which browser if more than one is connected). Read the numbers off the rendered
     page; an in-page API fetch is blocked by design. **No token is needed and none may be
     handled** (see Guardrails).
   - **If the named tool cannot be reached this run**, fall back to the Test Plan appendices
     and say so — the numbers are then as of the appendix, which may lag the tool. Mark a
     metric Grey only where **neither** source carries the data.

**If `02-Planning/Test-Plan.md` does not exist and no tool is configured**, there is no
source of record. Say so plainly, mark the affected metrics **Grey**, and **offer to create
the Test Plan with the appendix structure below** so the next run has somewhere to read from.
Do not invent test counts to fill the gap.

#### Appendix A — Test Cases (the structure this skill reads)

| Field | Notes |
|---|---|
| **ID** | `TC-NNN` |
| **Title** | what the case verifies |
| **Work package** | the WBS work package / PRD category it belongs to — drives Step 6 |
| **Requirement** | the PRD/RTM requirement ID it traces to |
| **Source** | **Demo** (generated from a delivery workshop) · **User/UAT** · **Other** — drives the execution rule in Step 3 |
| **State** | Draft / Ready / Executed — Passed / Executed — Failed / Blocked |
| **Executed on** | the date; for a demo-source case, the **demo date** |
| **Defect** | `DEF-NNN` if one was raised against it |

#### Appendix B — Defects

| Field | Notes |
|---|---|
| **ID** | `DEF-NNN` |
| **Title** | masked in any report output |
| **Severity** | Critical/Sev-1 · Sev-2 · Sev-3 · Sev-4 |
| **Work package** | for Step 6 |
| **Found in** | Demo / Team test window / Client UAT / Post-acceptance — drives escaped-defect rate |
| **State** | Open / In progress / Fixed / Verified / Closed / Rejected |
| **Owner** · **Raised** · **Closed** | owner from the Team Roster; dates drive the correction-SLA metric |

Record which source was used; it goes in the Data Sources appendix so the report is honest
about where its numbers came from. Note the last-modified timestamp of every file you read —
**a stale Test Plan is itself a finding** (Step 4) when it is the source of record.

**Output:** all sources loaded, source of record for test cases and defects established (no
file written by this step, unless the user accepted the offer to create the Test Plan).

---

## Step 2 — Score deliverable-type 1: Project processes (QA)

A **process audit**, not a product inspection. Check and rate each:

- **DoD adherence** — sample the work packages marked Done/Delivered this period. Were they
  genuinely peer-reviewed, tested, documented, and **demoed in the delivery workshop** (the
  QMP §3 Definition of Done)? A work package called Done without a demo is a finding.
- **Quality-system hygiene** — defects vs clarifications correctly tagged; test cases linked
  to requirements; work items reflecting real state.
- **Correction-SLA adherence** — corrections closed inside the SLA set in QMP §7.
- **Standards conformance** — spot-check build/config/data against the QMP §2 standards list.
- **Routing discipline** (QMP §7) — did demo and UAT feedback go into the **next available
  sprint**, and **critical items and blockers into the current open sprint**? Feedback
  parked with no sprint is a finding.
- **Retrospective-action closure** — are improvement actions in
  `03-Executing/Process-Improvement-Log.md` tracked to done, not just raised?

Produce a short factual finding per check and a **QA sub-RAG**.

**Output:** QA findings + sub-RAG, held for the report.

---

## Step 3 — Score deliverable-type 2: Work-package delivery (QC)

For the increments in flight or delivered this period, compute from **the source of record
established in Step 1.1** — the Test Plan appendices by default, or the configured DevOps/bug
system — plus the RTM and any reconciliation evidence:

- **Test pass rate** (passed ÷ executed). State whether counts are scenario-level or
  requirement-level.
- **Open defects by severity** at acceptance — Critical/Sev-1 open (target 0) and Sev-2 open
  without an approved workaround (target 0).
- **Escaped defects** — found in UAT or after acceptance ÷ total for the increment.
- **Rework rate** and **first-pass acceptance rate** (from the RTM and the Acceptance Log).
- **Data-migration reconciliation**, where the project has a migration — control totals
  matched, record-level exceptions against tolerance.
- **Quality-gate status per increment** (QMP §6): does each Delivered/Accepted item actually
  pass its entry/exit gate — in-iteration test/review → delivery workshop → the team test
  window → formal acceptance?

### The delivery-workshop execution rule

Per the Quality Management Plan, **Done = the delivery workshop** — a live, recorded demo of
the work package against its acceptance criteria. So:

- **A test case whose source is that live demo counts as _executed_ on the demo date**, and
  as **passed** unless a defect was logged against it at the demo. The demo *is* the first
  execution.
- **Do not read such a case as "not executed" just because the record still shows it as
  Draft/Ready** — Appendix A (or the board, where a tool is used) lags until the quality lead
  updates it after the demo. If demo-executed cases are not yet written up, **flag the
  reconciliation gap** rather than reporting a pass rate of zero, and raise updating the
  appendix as a Step 8 action.
- **Only cases whose source is that demo are executed by it.** User/UAT cases and cases from
  any other source (ad-hoc, internal smoke, later UAT scripts) are **not** run by the demo
  and stay pending. Keep them out of the executed denominator and report them as separate,
  still-pending coverage layers — not as failures.

Produce per-metric **value · target · pass/miss**, plus a **QC sub-RAG**.

**Output:** QC metric values + sub-RAG, held for the report.

---

## Step 4 — Score deliverable-type 3: Delivered documents

From the project folder, the Acceptance Log, and the files themselves:

- **Reviewed?** — has the named reviewer actually reviewed it?
- **Revision discipline** — one permanent filename plus a current revisions table. Flag any
  `_v2`-style fork of a document that should have been revised in place.
- **Current, not stale** — compare last-modified against the cadence the document should be
  maintained at. A stale PRD understates progress; say so.
- **Accepted where required** — is there an `ACC-NNN` for deliverables needing sign-off?
  Distinguish **"not requested yet"** from **genuinely overdue**.

Produce a per-document line (Reviewed / Revisioned / Current / Accepted) and a **documents
sub-RAG**.

**Output:** document scorecard + sub-RAG, held for the report.

---

## Step 5 — Metrics table

Render the metrics table **from `02-Planning/Quality-Metrics.md`** with **live value ·
target · RAG** for each metric. This table is the spine of the report. Any metric whose
source carries no data is **Grey**, naming the reason — "not yet tested", "appendix not
updated since the demo", or, where a tool is configured, "tool not reachable this run".
Never Green.

If `Quality-Metrics.md` does not exist yet, say so plainly, run against the
`pm-qualityplan` defaults below as a stand-in, and **flag that the plan needs writing** —
do not silently adopt the defaults as if they were agreed targets.

| Ref | Metric | Definition | Default target |
|---|---|---|---|
| Q1 | DoD adherence | % of increments meeting the full Definition of Done at demo | ≥ 95% |
| Q2 | Test pass rate | tests passed ÷ tests run per iteration | ≥ 95% |
| Q3 | Automated coverage | % of tests automated (especially regression) | grow each iteration |
| Q4 | Defect density | defects ÷ size (features / story points) | trending down |
| Q5 | Escaped defects | defects found after the increment was accepted | → 0 |
| Q6 | Rework | effort re-doing accepted work | trending down |
| Q7 | Retro actions closed | improvement actions closed ÷ raised | ≥ 80% |

**Output:** metrics table, held for the report.

---

## Step 6 — Quality by work package

Render a **Quality by work package** table so quality is visible per delivery area, not just
in aggregate. One row per work package (read the current list from `02-Planning/WBS.md`;
where the PRD groups requirements into categories, use those as the grouping), with:

- **Test cases** — total for the work package, all sources.
- **From demo** — how many are demo-source (generated from the delivery workshop).
- **Run** — how many have been executed (demo-source cases count as run on their demo date,
  per Step 3; user/other cases only when actually executed).
- **% exec** — Run ÷ Test cases (leave blank when there are no cases yet).
- **Defects** — open defects tied to that work package (mask the text; a placeholder or
  test-of-the-tool item is not a defect).
- **Status** — by the demo/coverage rule:
  - **⬜ Not started** — the work package's delivery workshop has not happened yet.
  - **🟡 Demo done** — the workshop has been held, so its demo-source cases are done;
    user/other cases may still be pending.
  - **🟢 Full coverage** — every test case in the work package (demo + user + other) has run.
  - **✂️ Out of scope** — de-scoped by a decision or change request; cite the ID. Not
    "Not started".

Add a one-line **defects-by-work-package** summary beneath the table.

**Output:** per-work-package quality table, held for the report.

---

## Step 7 — Overall Quality RAG

Roll the three sub-RAGs and the metrics into one Quality RAG, using the QMP thresholds where
they are set, otherwise:

- 🔴 **Red** — any open Critical/Sev-1 defect on an item being accepted; **or** a hard-target
  metric failing on a delivery due this period.
- 🟡 **Amber** — more than 3 open defects (none Critical); **or** no tests run or recorded
  yet; **or** a stale document driving a reported figure; **or** an open process-audit finding.
- 🟢 **Green** — tests running and recorded, ≤ 3 open issues none Critical, gates passing,
  documents current.
- ■ **Grey** — the data does not exist in the source of record yet. Grey is honest.
  **Do not upgrade it to Green** — and do not mark something Grey merely because the project
  has no DevOps tool.

This is the RAG that `pm-monitoring`'s Quality dimension and `pm-statusreport` must
reference. If either already carries a different Quality RAG for this period, say so
explicitly in the run summary so the mismatch gets corrected rather than quietly diverging.

**Output:** overall Quality RAG + the one-line reason for it.

---

## Step 8 — Launch the quality activities that are due

This is the half that makes it more than a report. After scoring, **open the next quality
actions** so the findings turn into work. For each, create or refresh the artefact and
record what you did:

| Finding | Action to launch |
|---|---|
| **Quality audit finding** (Step 2) | Append to `03-Executing/Process-Improvement-Log.md` as an improvement action with an **owner** and a due date. |
| **Test execution due** | Where a Delivered increment has test cases unexecuted, raise a task to run them — assignee from the Team Roster. Note the blocker if the test approach or environment isn't ready. |
| **Defect / rework** | Ensure every open Critical/Sev-1 and Sev-2 has an **owner** and sits inside the QMP §7 correction SLA; flag any breaching it, and confirm routing (critical → current sprint; the rest → next available sprint). |
| **A "defect" that is really a change** | Hand to **`pm-changecontrol`** to be raised as a change request — do not let scope enter through the defect queue. |
| **Retrospective trigger** | If an increment came in late or below its quality gate, schedule an improvement retrospective and log the trigger. |
| **Acceptance ready** | Where a work package or document **meets its Definition of Done and passes its quality gate** but has no `ACC-NNN`, hand off to **`pm-acceptance`** to raise the request. **This skill launches acceptance; it never grants it.** |

**Tasks go where the team's tasks live** — the task tool named in the *Task / activity
tools* row of `02-Planning/Tools-and-Technology.md`, or the assignee's `TASKS.md` via the
`pm-collaborate` setup. Do not invent a parallel task register inside this report.

Everything opened here is **initial-assignee-only** where the real owner sits elsewhere:
name the owner and let them take it. Log every action launched, with its ID and owner.

**Output:** actions launched, each with ID and owner, held for the report's "Quality actions
launched this run" section.

---

## Step 9 — Build and save the report

- **Week metadata matches `pm-monitoring`** — the reporting week runs **Monday to Sunday,
  ending Sunday**. Derive the zero-padded week number `{NN}` from the schedule baseline
  start, so the same calendar week always resolves to the same file.
- Save to **`04-Monitoring/quality-week{NN}.html`**. **Re-running in the same week
  overwrites that week's file — never a second report.**
- Sections, in order:
  1. Header — project name, week N of total, period, report date, **overall Quality RAG**.
  2. The three deliverable-type panels — **Processes** / **Work-package delivery** /
     **Documents** — each with its sub-RAG and findings.
  3. The **metrics table** (Step 5).
  4. **Quality by work package** (Step 6) + the defects-by-work-package line.
  5. **Cost of quality** — categorical summary (prevention / appraisal / internal failure /
     external failure), per QMP §9. **No currency.**
  6. **Quality actions launched this run** (Step 8) — with IDs and owners.
  7. **Data Sources appendix** — one row per file read with its last-modified time, plus
     the connector state recorded in Step 1.1.

Follow the HTML report style used by `pm-monitoring` (`04-Monitoring/week{NN}.html`) so the
two sit side by side: a single self-contained file, inline CSS, RAG chips, plain tables.

**Output:** `04-Monitoring/quality-week{NN}.html`.

---

## Step 10 — Log the run

- Confirm `pm-runcontroller` has closed out `_process/pm-qualityreport-run-log.md` with each
  step's result.
- Append the improvement actions raised in Step 8 to
  `03-Executing/Process-Improvement-Log.md` if not already written.
- Update the Acceptance Log or document status **only where this run established a fact**
  (e.g. a document confirmed reviewed) — in place, no forks.
- If this run was scheduled by `pm-manageteam`, mark that occurrence in
  `03-Executing/Team-Events-Calendar.md` as run.
- In the chat summary, call out: the **overall RAG and why**, any metric that is **Grey and
  the blocker**, the **actions launched with owners**, and anything **ready for acceptance**.

---

## Completion checklist

- [ ] Quality Management Plan and Quality Metrics read; metrics computed from the live file,
      not assumed
- [ ] Source of record established in Step 1.1 — **Test Plan Appendix A/B by default**, a
      DevOps/bug system only where one is configured — and recorded in the appendix;
      **no credential handled**
- [ ] All three deliverable types scored, each with a sub-RAG and factual findings
- [ ] Demo-source test cases counted as executed on their demo date; user/other cases
      reported as separate pending coverage
- [ ] Every metric with no data in the source of record marked **Grey**, never Green —
      and nothing marked Grey just for lacking a DevOps tool
- [ ] Overall Quality RAG set, and any disagreement with `pm-monitoring` / `pm-statusreport`
      flagged
- [ ] Due quality activities **launched** — improvement actions, test execution, defect
      ownership, retrospective triggers, and `pm-acceptance` handoffs
- [ ] Report saved to `04-Monitoring/quality-week{NN}.html`, overwriting the same week
- [ ] No client/supplier names, no commercial figures, defect text masked
- [ ] Run logged in `_process/pm-qualityreport-run-log.md`

## Notes on judgement

- **Grey is a real answer.** A report that turns unmeasured things Green to look complete is
  worse than one that names its blind spots — the blind spots are what get fixed.
- **Done is not Accepted.** The delivery workshop closes Done. Only `pm-acceptance` closes
  the work package. Never let a good demo stand in for sign-off.
- **A defect is not a change.** Scope arriving through the defect queue is how baselines
  quietly move — route it to `pm-changecontrol`.
- **Findings without owners are theatre.** Every action this run opens gets a named owner
  from the Roster and a date, or it hasn't been launched.
