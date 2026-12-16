---
name: "pm-testing"
description: "Run the team testing process: at the start of execution create the test plan (environments, test stages, people, tools), collect the client acceptance criteria, optionally recommend test cases from the requirements, then run a weekly test cycle of preparation, execution, defects, retest and reporting. Use when the user says 'testing', 'test plan', 'write test cases', 'recommend test cases', 'weekly testing', 'test cycle', 'test results', 'log a defect', 'UAT', or 'run pm-testing'."
---

# PM Testing

The team's testing process. It has a **set-up** run once at the beginning of execution and a
**weekly cycle** that repeats until closing.

| Mode | When | Steps |
|---|---|---|
| **Set-up** | First two weeks of execution, or when no execution-ready test plan exists | 1–5 |
| **Weekly cycle** | Every week after set-up | 6–10 |

Work out which mode applies from what exists, say which, and let the user override.

## Records

| File | Holds |
|---|---|
| `02-Planning/Test-Plan.md` | The plan, **Appendix A** (test case index and state) and **Appendix B** (defects) |
| `02-Planning/Test-Cases.md` | The full description of each test case |
| `03-Executing/Testing/Client-Acceptance-Criteria.md` | The client's acceptance criteria |
| `03-Executing/Testing/Test-Week-NN.md` | One record per testing week |

`pm-requirements` may already have drafted the Test Plan during planning. **Update it; never
start a second one**, and keep its test case IDs. If a test or bug system is configured in
Tools & Technology, it is the source of record for cases, results and defects.

## Inputs

- `02-Planning/Product-Requirements-Document.md` — requirements and acceptance criteria `[folder] [required]`
- Client acceptance criteria document — asked for in Step 2 `[folder] [connector]`
- `02-Planning/Test-Plan.md` — the planning draft, if any `[folder]`
- `02-Planning/Quality-Management-Plan.md` — Definition of Done, quality gates, defect rules `[folder]`
- `02-Planning/Tools-and-Technology.md` — environments and tools `[folder]`
- `02-Planning/Project-Schedule.md`, `WBS-Dictionary.md` — work packages and demo dates `[folder]`
- `03-Executing/Team-Roster.md` — who does what `[folder]`
- `03-Executing/Delivery-Log.md` — what has been delivered (`pm-delivery`) `[folder]`

**Never invent** a test result, environment, person, date or client criterion. Mark unknowns
**TBC** with an owner. In an unattended run, do not add recommended cases or change any state.

---

# PART ONE — SET-UP

## Step 1 — Create the test plan

Read the inputs, show what is already known, and ask only for what is missing. Cover four
things.

**Environments**

| Environment | Purpose | Test data | Access | Owner | Ready by |
|---|---|---|---|---|---|

**Stages of testing** — confirm which apply, and why any are dropped.

| Stage | Who runs it | Where | Entry criteria | Exit criteria |
|---|---|---|---|---|
| Unit | Developer | Build | Code complete | Tests pass |
| Integration and system | Team | Test | Unit tests pass | No open Critical/Sev-1 |
| Delivery demo | Team, with users | Demo | Definition of Done met | Demo held, feedback logged |
| Team test window (2 weeks) | Team | Team live environment | Demo held | Cases run, defects triaged |
| Client UAT | Client users | Client UAT | Team window exit met | Client results recorded |
| Pre-go-live integrated and regression | Client and team | Pre-production | Work packages accepted | Go-live readiness agreed |

Where the Quality Management Plan or the existing Test Plan says otherwise, follow it and
point out the difference.

**People**

| Role | Name | Writes cases | Runs tests | Raises defects | Triages | Signs off |
|---|---|---|---|---|---|---|

**Tools** — test case management, defect tracking, automation, test data, repository,
screen capture and reporting. Name the tool, or say the Markdown files are the record.

Also record scope (and what is not tested), defect severities, the weekly test day, and
risks. Show the plan and **wait for confirmation** before saving.

## Step 2 — Ask for the client acceptance criteria

Always ask:

> Please share the document with the client's acceptance criteria (upload it, give the path,
> or tell me which email or file it is in).

- Offer `pm-redact` first if it holds commercial or personal details.
- Save a copy of the criteria to `03-Executing/Testing/`, number them `AC-001…`, quote them
  as written, and note the document name, version and date.
- Match each one to a requirement ID. List criteria with no requirement (possible scope
  change, route to `pm-changecontrol`) and requirements with no criterion.
- If criteria are vague or cannot be tested, list questions for the client. Do not rewrite them.
- **If there is no document**, use the PRD acceptance criteria, state this in the Test Plan,
  and keep "obtain client acceptance criteria" as an open action.

## Step 3 — Ask whether AI should recommend test cases

Always ask:

> Would you like me to build a set of recommended test cases from the requirements?
> (1) All requirements (2) Selected work packages (3) No, we will write our own

For **No**, give them the template in Step 4 to fill in.

For **yes**, cover for each requirement:

- the normal path (it works as intended)
- at least one negative or error path, where the requirement can fail
- boundaries, permissions and data validation where relevant
- non-functional needs the requirements state (performance, security, accessibility, devices)
- a `Demo` case and a `User/UAT` case for each acceptance criterion

Mark every one **Recommended by AI — not reviewed**, with State `Draft`. Where the
requirements do not give a detail (a field, a limit, a screen name), write `TBC` and list the
question. Do not guess. Present a summary by work package for the user to accept, edit or
reject **before** anything is added. Only a named reviewer moves a case to `Ready`.

## Step 4 — Write each test case from the template

The template follows common practice for test case documentation (ISO/IEC/IEEE 29119-3
fields: identifier, objective, preconditions, inputs, steps, expected results,
postconditions, environment, traceability). Every case, whoever writes it, uses it.

```markdown
## TC-NNN: <short title that says what is checked>

**Description:** Plain language, two or three sentences: who is doing what, why it matters,
and what success looks like. A client user must be able to understand it.

| Field | Value |
|---|---|
| Requirement | REQ-NNN |
| Acceptance criterion | AC-NNN |
| Work package | WP-N |
| Source | Demo / User/UAT / Other |
| Stage | <stage from the plan> |
| Type | Functional / Negative / Boundary / Security / Performance / Accessibility / Regression |
| Priority | High / Medium / Low |
| Environment | <environment> |
| Author · Reviewer | <name> · <name> |

**Prerequisites**
- <access, role, configuration, earlier cases or builds needed>

**Test data**
| Data item | Value or rule | Where it comes from | Set up by | Reset after |
|---|---|---|---|---|

**Steps**
| # | Action | Expected result |
|---|---|---|
| 1 | <one action, naming the screen, button or input> | <what should be seen> |

**Pass criteria:** <what must be true overall>
**After the test:** <end state and clean-up>
```

Rules: one objective per case; one action per step; every step has an observable expected
result; a tester who did not write it can run it; write "None" rather than leaving
prerequisites or data blank. Use made-up or masked test data, never real personal data or
passwords.

## Step 5 — Save and check coverage

1. Save full cases to `02-Planning/Test-Cases.md`.
2. Add one row per case to Test Plan **Appendix A**, keeping its columns:
   `TC ID | Title | Work package | Requirement | Source | State | Executed on | Defect`
3. Update the RTM verification column.
4. Report requirements and criteria with no case, cases with no requirement, and test data
   or environments not yet available, each with an owner.

---

# PART TWO — WEEKLY CYCLE

The record is for the week ending Sunday. A second run in the same week updates the same
`Test-Week-NN.md`.

## Step 6 — Plan the week

Pick the cases due from demo dates, the team test window, UAT, new deliveries and fixed
defects waiting for retest. Assign a tester to each. Check last week's carry-over.

## Step 7 — Check readiness

For each planned case, check environment, access, prerequisites and test data. A case that
cannot start is `Blocked`, with the reason and an owner.

## Step 8 — Record results

Ask for results from the testers or the test tool. For each case record the state
(`Executed — Passed`, `Executed — Failed`, `Blocked`), date, tester, build or version, and
evidence. A case with no result keeps its state. The demo rule in the Quality Management
Plan applies to `Demo` cases only.

## Step 9 — Defects and retest

Log each failure in Appendix B with `DEF-NNN`, severity, work package, where found, owner
and date, plus steps to reproduce in the week record. Critical items and blockers go to the
current sprint; the rest to the next available sprint. Retest fixed defects: `Verified` or
reopened. Choose regression cases for anything the fix touched.

## Step 10 — Report

Write the week record and summarise: planned, run, passed, failed, blocked; coverage by work
package; defects opened, closed and open by severity; exit criteria met or not; actions and
owners; next week's plan. Then offer the next hand-off:

- work ready to hand over → `pm-delivery`
- quality scoring → `pm-qualityreport`
- a defect that is really new scope → `pm-changecontrol`
- a threat to dates → raise as a potential issue

If no weekly reminder exists, offer to set one on the agreed test day.

**Record the run.** Append a row to `_process/pm-testing-run-log.md` (create it with the standard
run-log table if missing: Step · Name · Status · Run mode · Inputs (source) · Output · Timestamp ·
Notes). Use `Done` only when the Test Plan, the client acceptance criteria or the week's `Test-Week-NN.md` record was written; otherwise `Skipped` or `Failed` with the reason.
`pm-maturityassessment` scores this skill's processes from these rows.

---

## Notes on judgement

- **A passed test needs evidence.** "It worked" without who, when and which build is not a result.
- **AI cases are suggestions** until a person reviews them.
- **Blocked is not passed, and not run is not passed.**
- **Testing is not acceptance.** Only `pm-acceptance` records the client's decision.
- **Never send anything on the user's behalf.**
