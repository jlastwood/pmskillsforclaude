---
name: "pm-delivery"
description: "Record a delivery: the team member publishes code, changes or artefacts to a repository, the team presents a presentation, demo or document to the users, and test cases and test results are handed over. Updates requirement, deliverable and test case status, then hands off to pm-acceptance for acceptance or rejection. Use when the user says 'record a delivery', 'we delivered', 'log a delivery', 'we released / published / pushed', 'the demo is done', 'delivery workshop', 're-deliver', or a meeting, email or message reports that work was delivered."
---

# PM Delivery

**Delivery**, in the software development life cycle (SDLC), is the point where finished
work leaves the person who built it and is put in front of the people who will use it,
with the evidence that it works. It sits between *building* and *acceptance*.

A delivery has **three parts**:

| Part | What it means | Evidence |
|---|---|---|
| **1. Publish** | The team member publishes their code, changes or artefacts to the repository | Repository link, branch, commit, tag, release or document version |
| **2. Present** | The team delivers a presentation, demo or document to the users | Date, audience, and the recording, deck, summary or document sent |
| **3. Prove** | The team delivers the test cases and the test results | Test case IDs, result per case, who ran it, when, and any defects |

A delivery **triggers acceptance or rejection**. This skill records the delivery;
`pm-acceptance` asks for the decision and records the answer. *Delivered* is the team's
statement. Only *Accepted* is the client's.

Delivery records live in `03-Executing/Delivery-Log.md`, with evidence in
`03-Executing/Delivery/`.

---

## Inputs

- `02-Planning/Product-Requirements-Document.md` — requirements, acceptance criteria, work packages `[folder] [required]`
- `02-Planning/Test-Plan.md` — Appendix A test cases, Appendix B defects `[folder] [required]`
- `02-Planning/Test-Cases.md` — full test cases from `pm-testing` `[folder]`
- `02-Planning/WBS-Dictionary.md` — deliverables and work packages `[folder] [required]`
- `02-Planning/Requirements-Traceability-Matrix.md` — requirement to work package and test `[folder]`
- `02-Planning/Quality-Management-Plan.md` — Definition of Done `[folder]`
- `02-Planning/Tools-and-Technology.md` — which repository, test and bug tools are used `[folder]`
- `03-Executing/Team-Roster.md` — who published and who presented `[folder]`
- Email, chat, meeting transcripts or the repository — delivery announcements and evidence `[connector]`

**Never simulate delivery evidence.** If a run is unattended, or a prompt times out,
record what is missing and leave every status unchanged.

If a DevOps, test or bug system is configured in Tools & Technology, it is the source of
record for test cases and defects instead of the Test Plan appendices. Update it there,
or list the updates for the user to make if you cannot write to it.

---

## Step 1 — Identify what is being delivered

List the work packages and deliverables that are not yet Delivered or Accepted, and any
that were Rejected and are ready to be delivered again. Ask which one. **One delivery per
record.**

Confirm:

- the deliverable and its work package (WBS ID)
- the requirement IDs it covers
- the test cases that trace to those requirements
- the delivery type: **Code / change**, **Artefact / document**, or both
- who published, who presented, and the delivery date

If only some of a work package's requirements are being delivered, list exactly which.
The others keep their current status.

## Step 2 — Check publication to the repository

Ask for the reference: repository and branch, commit, pull request, tag or release; or,
for a document, its location and version in the document repository.

- If you can open the reference, check that it exists and matches the deliverable.
- If you cannot, record it as **stated by <name>, not verified**.
- Work that exists only on someone's own machine is **not published**.
- Never publish, push, merge or tag on the team's behalf.

## Step 3 — Check the presentation to the users

Record what the users received: a **presentation**, a **demo** or a **document**, with the
date, the audience and a link to the recording, summary, deck or document.

An internal team review is not a delivery to users. If a demo is booked but not yet held,
the delivery is not complete. If there is a transcript, offer to run `pm-transcripts` on it so
feedback, decisions, changes are captured and potential issues flagged.

## Step 4 — Collect test cases and results

For each requirement being delivered:

1. List its test cases from the source of record. A requirement with no test case is a
   gap: name it and offer to add cases.
2. Record the result of each case: **Passed**, **Failed**, **Blocked** or **Not run**, with
   the date and who ran it.
3. For each failure, record a defect (`DEF-NNN`) with severity and owner.

A `Demo`-source case counts as executed on the demo date, and as passed unless a defect
was logged against it at the demo, as the Quality Management Plan sets out. Confirm with
the user that the demo covered the case. `User/UAT` and `Other` cases are **not** passed
by a demo; they stay as they are until their own results arrive.

## Step 5 — Decide the delivery status

Check the three parts, and the Definition of Done if the Quality Management Plan exists.

| Delivery status | When |
|---|---|
| **Delivered** | Published, presented, and test cases and results provided. No open Critical/Sev-1 defect |
| **Delivered with open defects** | All three parts present, with failed cases or open defects below Critical. The user confirms it should still go to acceptance |
| **Incomplete** | A part is missing, or a Critical/Sev-1 defect is open |

A part may be marked **not applicable** only with a reason the user confirms (for example,
no test cases for a discovery report that is verified by review). Record the reason.

For an **Incomplete** delivery, say what is missing and who owns it. Do not mark any
requirement or deliverable Delivered.

## Step 6 — Show the status changes, then update

Show a before-and-after table of every change and **wait for the user to confirm**.

| Record | Where | Change |
|---|---|---|
| **Requirement status** | PRD `Status` column and RTM `Status` column | → `Delivered` |
| **Deliverable status** | WBS Dictionary `Status` column (add the column if missing; others start as `Not started`) | → `Delivered`; `In progress` if only part of the work package was delivered |
| **Test case status** | Test Plan Appendix A `State`, `Executed on`, `Defect` | → `Executed — Passed`, `Executed — Failed` or `Blocked`. Cases not run keep their state |
| **Defects** | Test Plan Appendix B | Add each new `DEF-NNN` |

Requirement status runs: Draft → Approved → In build → Delivered → Accepted. Never set
`Accepted` here. If a requirement was never Approved, flag it before changing it.

Update status fields only. Do not edit requirement wording, acceptance criteria, scope or
baseline dates; a change to those goes to `pm-changecontrol`. Bump each document's minor
version and add a revision line.

## Step 7 — Write the delivery record

Add to `03-Executing/Delivery-Log.md` (create it if missing; check for an existing record
first):

```markdown
### DEL-NNN: <short title>

* **Status:** Delivered | Delivered with open defects | Incomplete | Accepted | Rejected
* **Delivery date:** YYYY-MM-DD
* **Work package / deliverable:** <WBS ID, name>
* **Requirements:** <REQ IDs>
* **Published by:** <name> — <repository reference> (verified | not verified)
* **Presented as:** Presentation | Demo | Document — <date, audience, link>
* **Test cases:** <TC IDs> — <n passed / n failed / n blocked / n not run>
* **Open defects:** <DEF IDs and severity> | None
* **Missing or not applicable:** <detail and reason> | None
* **Acceptance:** <ACC ID> | Not yet requested
* **Replaces:** <earlier DEL ID> | —
```

Save copies or links of results, summaries and documents in `03-Executing/Delivery/`.

## Step 8 — Trigger acceptance

For **Delivered**, or **Delivered with open defects** that the user confirmed, offer to run
**`pm-acceptance`** now. Pass it the deliverable, requirement IDs, demo or document link,
repository reference, test results and open defects. Record the `ACC` ID in the delivery
record. If the user declines, leave it as `Not yet requested` and say acceptance is due.

The decision then flows back:

| Response (recorded by `pm-acceptance`) | Delivery record | Requirement | Deliverable |
|---|---|---|---|
| **Accept** | Accepted | Accepted | Accepted |
| **Accept with conditions** | Delivered until all conditions close, then Accepted | Delivered | Delivered |
| **Q&A** | No change | Delivered | Delivered |
| **Reject** | Rejected, with the reason | In build | Rejected |

Test results are history: a rejection does not erase them. A rejected delivery is
delivered again as a **new** `DEL` record that names the one it replaces. A rejection for
something outside scope goes to `pm-changecontrol`.

**Record the run.** Append a row to `_process/pm-delivery-run-log.md` (create it with the standard
run-log table if missing: Step · Name · Status · Run mode · Inputs (source) · Output · Timestamp ·
Notes). Use `Done` only when the delivery record in `03-Executing/Delivery-Log.md` was written; otherwise `Skipped` or `Failed` with the reason.
`pm-maturityassessment` scores this skill's processes from these rows.

## Step 9 — Report back

State what was recorded, which statuses changed, what is missing or not verified, open
defects, and whether acceptance has been requested.

---

## Notes on judgement

- **Three parts or it is not delivered.** A merged commit nobody has seen, or a demo of
  code that was never published, is incomplete.
- **Evidence over assertion.** Say what you checked and what you were only told.
- **Never mark a test passed without a result** or the demo rule above.
- **Delivered is not accepted.** Keep the two apart in every record and report.
- **Never send or publish on the user's behalf.** Prepare, show, wait.
