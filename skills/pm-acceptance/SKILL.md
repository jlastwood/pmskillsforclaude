---
name: "pm-acceptance"
description: "Request and manage acceptance of a deliverable — a document, a feature, or a milestone. This process outlines the steps to request formal client acceptance and to record the response. Triggered by completion: whenever a phase, sprint/iteration, work package, or document reaches a status of Done / Delivered / Complete, raise an acceptance request. Use for acceptance requests, sign-off, phase or milestone closure, a completed/delivered work package or document, or logging an Accept / Accept with conditions / Q&A / Reject reply."
---

# PM Acceptance

Acceptance is where stakeholders review a deliverable against their goals and
requirements and give a **formal response**. It is the difference between *Done* (the
team built it) and *Accepted* (the client signed it off). Only the second closes
anything.

The process runs **by email**. The **account manager** sends an acceptance request with
a due date; the client replies with one of four responses:

| Response | Meaning |
|---|---|
| **Accept** | Signed off. Nothing outstanding. |
| **Accept with conditions** | Signed off subject to named conditions. Not complete until every condition closes. |
| **Q&A** | Not a decision yet. The approver is requesting a time to have a **direct conversation about their feedback** before responding. Schedule the call, keep the request open, and a formal Accept / Accept with conditions / Reject still follows from it. |
| **Reject** | Not accepted. **A reason is required** — a rejection without one is not a valid response. Go back and ask. |

**Q&A is not a verdict.** It neither accepts nor rejects — it pauses for dialogue. Treat
it as a scheduling action plus an expectation that a formal response comes after the
conversation. Never let a Q&A request stand in for sign-off, and never close a
deliverable on the strength of a good call.

---

## What triggers acceptance

Acceptance is **triggered by completion**. Whenever any of the following reaches a
status of **Done / Delivered / Complete**, raise an acceptance request for it (go to
Step 1 → Request):

- **A phase** completing or closing.
- **A sprint / iteration** completing.
- **A work package** completing — including its **acceptance-trigger milestone** in the
  schedule (`pm-msproject`), placed at the work package's planned/sprint end date.
- **A document** being completed — a finished document (spec, plan, design, report, guide)
  is a deliverable and needs sign-off just like a feature.

The trigger is the **status change to Done/Delivered/Complete**, wherever it is recorded —
the schedule/milestone, the task board, the PRD, a meeting or email saying a deliverable is
finished. *Done* is the team's statement that it's built; acceptance turns *Done* into
*Accepted*. Don't let a completed phase, sprint, work package, or document sit without an
acceptance request — completion is the cue to request it.

### Documents: major versions trigger acceptance, minor versions do not

Read each document's version from its **Document Revisions** table, or failing that its
footer (`Version X.Y | date | …`). Treat it as `MAJOR.MINOR`:

- **Major version** — `MINOR` is 0 and `MAJOR` is 1 or more (1.0, 2.0, 3.0). A major
  version is a completed, agreed-content release and **is the acceptance trigger** for a
  document. A new major version after an earlier one was accepted (e.g. 2.0 after 1.0 was
  accepted) **needs re-acceptance** — raise a new request that references the earlier ACC ID.
- **Minor version** — `MINOR` is above 0 (1.1, 1.2, 2.3). A minor update is a correction,
  clarification, or housekeeping edit within the same major release. **Ignore it**: don't
  raise a new request, don't list it as open, and don't reopen an acceptance already given.
  An acceptance of major version N covers every N.x minor update after it.
- **0.x** — a working draft. Never ready for acceptance, whatever its status text says.

Key the acceptance to the **major version**. If a document's major version has never been
accepted, the request covers the current file (e.g. 1.2) as the state of major version 1,
and the log records both (`1.2, major 1`).

**Watch for mislabelled minors.** If a "minor" update actually changes agreed content —
scope, requirements, dates, cost, or acceptance criteria — it should have been a major
version bump. Flag it to the user rather than ignoring it silently; a baseline change also
goes through `pm-changecontrol`.

---

## Step 0 — Load the glossary and the WBS; confirm planning is finished

Read `03-Executing/Project-Glossary.md` and locate the **WBS** — the scope
baseline (WBS + WBS Dictionary produced in planning); resolve its path from the directory
map rather than assuming. Both are prerequisites for acceptance.

**If either the glossary or the WBS is missing, stop and tell the user they need to
finish planning first.** Acceptance runs against the deliverables and work packages
defined in the WBS, under the canonical names fixed by the glossary — without them there
is nothing authoritative to accept. Point them at pm-initiating for the glossary and pm-planning for the
WBS, then come back.

Honour the glossary's **language standard** (spelling variant, date format) and any terms
the project deliberately does not carry. Acceptance requests go to the client and are the
one artefact a stakeholder is asked to put their name to — canonical names and correct
spelling matter more here than anywhere else.

Check `CLAUDE.md` / `SHARING-POLICY.md` for access tiers. Acceptance records are
client-facing; the *commercial* consequences (payment milestones, invoice triggers,
contract clauses) are not — keep those out of the client-facing record entirely.

---

## Step 1 — Which mode: requesting, or recording?

Two distinct jobs. Work out which, and ask if it isn't clear:

- **Request acceptance** — a deliverable is ready and needs to go out for sign-off. → Steps 2–8.
- **Record a response** — the client has replied and the outcome needs capturing. → Steps 9–13.

---

# PART ONE — REQUESTING ACCEPTANCE

## Step 2 — List the open deliverables and ask which one

**Always start here.** Don't ask the user to name a deliverable from memory — show them
what's open and let them pick.

Gather open deliverables from wherever this workspace tracks them, resolving paths from
the directory map rather than assuming:

- **The WBS** — the scope baseline's deliverables and work packages; anything completed
  but not yet accepted
- **PRD** — requirements marked built/done but not accepted
- **`_gantt/`** — completed tasks and milestones with an unclosed UAT-acceptance
  counterpart, and any phase nearing closure
- **The acceptance log** — anything already out for acceptance (so it isn't sent twice),
  and anything rejected or conditionally accepted that is now ready to reissue
- **Documents** — each document's current **major** version against the major version last
  accepted (see *Documents: major versions trigger acceptance*). List a document only when
  its current major version has not been accepted; skip minor-only updates and 0.x drafts

Present them as a numbered list, grouped by acceptance type, with enough context to
choose: what it is, its current status, when it was completed or demonstrated, and
whether it has been out for acceptance before. Mark anything **already awaiting a
response** clearly — that needs chasing, not reissuing.

Then ask which one they want to take to acceptance. **One deliverable per request** —
bundling produces answers you can't act on, because you can't tell which part was
rejected.

If nothing is open, say so plainly rather than manufacturing a candidate.

## Step 3 — Confirm the acceptance type: exactly one of three

### Type A — Feature

A capability built and **presented to the client in a workshop or demo call**. Acceptance
means it does what the requirement said, as demonstrated.

The request must include:
- **A link to the requirement** — the PRD requirement ID(s) it satisfies
- **A link to the workshop or demo** where it was presented — recording, summary, or both
- **Optionally, links to user documentation or guides**

If it hasn't been demonstrated to the client, it isn't ready. Demo first, then request.

### Type B — Document

A project document: BRD, test plan, user guide, change request, contract. Acceptance
means the content is agreed and the document is final.

The request must include:
- **The document itself**, at its permanent filename
- **The revision process** — how to submit changes. **Two revision rounds are normally
  included within the 10 business days.** State this explicitly, so the client knows
  what's on offer and doesn't assume unlimited iteration
- **Optionally, a link to a Q&A call** to walk through it

Check the document carries a current **Document Revisions** table before sending. A
document going out for sign-off with no revision history can't be audited later.

### Type C — Phase or major milestone closure

Closing out planning, execution, an MVP, or a design/requirements phase.

The request must include:
- **A description of the phase** — what it covered
- **A copy of the plan and the goals of the phase** — what was committed
- **What the next phase is** — the client is accepting a transition, not just an ending

Phase closure should reference the individual acceptances that rolled up into it. If
features or documents within the phase were never individually accepted, say so in the
request rather than letting phase closure silently absorb them.

## Step 4 — Check it is actually ready

A premature request burns goodwill and returns a rejection that means nothing.

- **Feature** — Definition of Done met; demonstrated to the client; test cases passed
  with the evidence trail available (which case, run by whom, when, with what result)
- **Document** — permanent filename, current revisions table, at a major version (1.0 or
  later — not a 0.x draft), internally reviewed, no `_v2`-style forks on disk
- **Phase** — deliverables complete or their status explicitly stated; plan and goals
  are the current baselined versions

If it isn't ready, say so and stop. Offer to raise the gap as a task.

## Step 5 — Set the response deadline

**Default: 10 business days (two weeks) from the date sent.**

The account manager may adjust for client holidays, a named approver's absence, or a
late Q&A call. Two hard rules:

1. **Never set a due date past the project end date.** Check the schedule baseline.
2. **State the due date as an explicit date**, not "in two weeks". Ambiguity here is
   what produces disputes.

Record any adjustment and why — that's the audit trail if the timeline is questioned.

## Step 6 — Identify the approver

Read the **Stakeholder Register** and pick the person who can actually sign off — usually
the sponsor or the named owner of that area, not simply the day-to-day contact. Name
**one** approver; copy others for visibility. If the register doesn't make it obvious,
ask. Sending sign-off to someone without authority wastes the whole window.

## Step 7 — Register the request before it goes out

The acceptance log lives in the **high-level executing folder**: `03-Executing/Acceptance-Log.md`.
**Search by purpose, not filename**: a house convention may already call it an acceptance
register or sign-off log. Use an existing equivalent if there is one; create it only if
nothing does, and say it is newly established.

Keep the log itself at the top of `03-Executing/`. Every **acceptance detail record** it
points to — the filed client emails and per-request evidence (Step 10) — goes in the
`03-Executing/Acceptance/` subfolder, not next to the log. Create that subfolder if it
does not exist.

```markdown
### ACC-NNN: <short title>

* **Type:** Feature | Document | Phase/Milestone Closure
* **Status:** ⏳ Awaiting response | ✅ Accepted | ⚠️ Accepted with conditions | 💬 Q&A — call requested | ❌ Rejected | 🔁 Reissued | ⏰ Overdue
* **Requested by:** <account manager>
* **Approver:** <named stakeholder, role>
* **Date sent:** YYYY-MM-DD
* **Response due:** YYYY-MM-DD  (<N> business days — note any adjustment and why)
* **Covers:** <requirement IDs / document name / phase>
* **Document version:** <X.Y, major X> | n/a (feature or phase)
* **Evidence:** <workshop or demo reference, test results, document path>
* **Cost/invoice attached:** Yes — <reference> | No
* **Response received:** YYYY-MM-DD | —
* **Response filed at:** <path to the stored client email> | —
* **Outcome:** <Accept / Accept with conditions / Q&A / Reject, plus conditions, Q&A call details, or reason verbatim>
* **Follow-on:** <TASK-xxx, or "None">
```

**Record whether the deliverable has a cost or invoice associated with it** — that
determines whether Step 13 fires on acceptance.

Open a **task for the account manager** to carry the request to a response. Acceptance
requests nobody owns get forgotten inside the window.

**Check for duplicates first.** Grep the log and task files — a deliverable already out
for acceptance must not go out twice under two IDs.

## Step 8 — Draft the email and open it in the web client

The request goes out from the **account manager's** mailbox. Draft it; **never send it.**

Structure, in order:

1. **What is being accepted** — one clear sentence
2. **Why it's being sent now** — what was completed or demonstrated
3. **What to review** — the links and attachments the type requires (Step 3)
4. **The four response options**, stated plainly: Accept, Accept with conditions, Q&A
   (they can ask for a time to talk their feedback through before deciding), and Reject —
   noting that **a rejection needs a reason**
5. **The response deadline, as an explicit date**
6. **For documents: the revision process**, including the two rounds within the window
7. **Who to reply to**, and the offer to set up a Q&A call if they want to discuss before responding

Plain readable prose — no Markdown, which renders as literal syntax characters in a mail
client. Keep the body under roughly 2,000 characters.

Build a **one-click Outlook web deep link**:

```
https://outlook.office.com/mail/deeplink/compose?subject=<encoded>&body=<encoded>
```

Percent-encode both values. Report the finished URL length; if it exceeds ~6,000
characters, shorten the body rather than shipping a link Outlook silently truncates.
Deliver it as a small clickable HTML launcher, not a pasted multi-thousand-character URL.

Pre-fill `&to=` with the approver only if the user confirms it. Otherwise leave
recipients blank — where one person owns client communication, a pre-filled recipient
invites an accidental send from the wrong mailbox.

**Sending is the user's decision, never yours.** Drafting unprompted is fine; clicking
Send requires their explicit go-ahead. The deep link exists so that decision stays theirs.

---

# PART TWO — RECORDING A RESPONSE

## Step 9 — Offer to find the reply

Ask first: **"Would you like me to search your email for the client's reply?"**

- **If yes** — search their mailbox for the response: sender, subject line of the original
  request, and the window between the date sent and now. Present what you find and
  confirm it's the right message before recording anything from it.
- **If no** — ask them to **upload the email**, or paste its content.

Either way, the client's own words are the source. Never record an acceptance outcome
from someone's recollection of what the client said — this is the one record that may
have to stand up commercially.

## Step 10 — File the client's email with the deliverable

**The response email is the acceptance evidence.** Store it in the acceptance detail
folder, not just referenced in a log.

- Save the email into `03-Executing/Acceptance/` (name it by ACC ID, e.g.
  `ACC-NNN-<short-title>.md`), creating the folder if it does not exist
- Capture the **date and time** of the response
- Capture any **comments** the client made, verbatim
- Record the stored path in the acceptance log's **Response filed at** field — the log
  itself stays at `03-Executing/Acceptance-Log.md`

A filed email with a timestamp is what makes an acceptance defensible months later. A log
entry saying "accepted" with nothing behind it is not.

## Step 11 — Record the outcome

Update the acceptance log entry.

**Accept.** Record the date, the filed email path, and close.

**Accept with conditions.** Record the conditions **verbatim** — never paraphrase what a
client made their sign-off contingent on. Open a task per condition with an owner. The
acceptance is **not complete** until every condition closes; hold the status at ⚠️ and
report it that way rather than as accepted.

**Q&A — the approver wants to talk before deciding.** This is not an outcome; it is a
request for a direct conversation about their feedback. Do not record it as an accept, a
rejection, or a condition, and do not close anything.

- Set the status to **💬 Q&A — call requested** and keep the request **open**.
- Capture, verbatim, the **feedback or questions** the approver raised, and any topics
  they want the call to cover — this is what the conversation must address.
- **Schedule the call.** Offer to find times (check availability / propose slots) and
  draft the invite from the account manager's mailbox — draft, never send. Name the
  attendees who can actually resolve the feedback.
- **Protect the clock.** The request is still unanswered, so the deadline stands unless
  the call forces it out. If the conversation can't happen before the due date, extend it
  per Step 5 and **record the new date and the reason** (a Q&A call is an allowed
  adjustment). Silence dressed up as "waiting for the call" is still not acceptance.
- After the call, capture what was discussed and **request the formal response** — the
  approver still returns Accept / Accept with conditions / Reject, which you then record
  as its own outcome against the same ACC ID. If the call surfaces scope they never
  agreed, treat it like a Reject-for-scope: route it to the change register, don't absorb
  it silently.

**Reject.** A reason is required. If none was given, go back and ask before doing anything
else. Then classify what the reason actually is:

- **Doesn't meet an agreed requirement** → rework. Open task(s), fix, reissue as a new
  acceptance request referencing the original ACC ID.
- **Wants something never in scope** → this is a **change request**, not rework. Route it
  to the change register and say so explicitly. Do not absorb out-of-scope rework
  silently under an acceptance failure — that is how fixed-price scope quietly expands.
- **Disagreement about what was agreed** → escalate to the PM and sponsor. A requirements
  dispute needs the contract and PRD looked at, not a code change.

**No response by the due date.** **Silence is not acceptance.** Check the contract or SOW
for a deemed-acceptance clause and follow it exactly if one exists. If none exists, never
infer sign-off. Mark ⏰ Overdue, notify the account manager and PM, escalate to the
sponsor, and record chase attempts with dates. An unanswered request becomes a schedule
issue long before it becomes a dispute.

## Step 12 — Close the deliverable with a note to file

On a clean acceptance, or once all conditions have closed:

- Mark the deliverable **closed/accepted** against its WBS work package (in the scope
  baseline / WBS Dictionary)
- Add a **note to the file** recording the acceptance: the ACC ID, who accepted, the date
  and time, and where the response email is stored
- Update the **PRD** — mark the requirement IDs accepted with the ACC ID and date
- Update the **Gantt** — complete the UAT-acceptance task or phase-closure milestone.
  Never edit `baseline.json` directly
- Update the **decisions log** where the acceptance carried a decision
- **pm-statusreport** draws its Product Roadmap **Accepted** column from this. Keep the
  Done vs. Accepted distinction consistent with the PMP and the status report — the three
  documents must not contradict each other
- For phase closure, record which individual acceptances rolled into it

A **Q&A request does not reach this step** — the deliverable stays open until the formal
response arrives after the call. Only close on the Accept (or fully-closed conditions)
that follows.

State clearly what was already covered versus newly recorded.

**Keep the delivery record in step.** If `03-Executing/Delivery-Log.md` (from `pm-delivery`) holds
a record for this deliverable, update it with the ACC ID and outcome. On a clean acceptance set the
delivery record, the requirement status and the WBS Dictionary status to Accepted. On a **Reject**
(Step 11), set the delivery record and deliverable to Rejected and the requirements to In build.

## Step 13 — If there is a cost or invoice: notify the account managers

**When an accepted deliverable has a cost or invoice associated with it, acceptance is
the trigger to bill.** Notify **all account managers on file** — read them from
`03-Executing/Team-Roster.md` (the project Roster from `pm-onboarding`) and the Stakeholder Register; there may be more than one, and the
commercial owner may not be the person who requested acceptance.

The notification states: the deliverable, the ACC ID, that acceptance is complete, the
acceptance date, where the response email is filed, and that **invoicing can proceed**.

- **Internal recipients** — draft the notification for them and route it per the
  workspace's access tiers, keeping it internal (not in a client-shared folder).
- **External recipients** (flagged External in the roster) — draft an email instead, and
  leave it for the user to send.

Keep the amount out of any client-facing artefact. The notification is internal —
route it per the workspace's access tiers, not into a client-shared folder.

If conditions are still open on a conditional acceptance, **do not send this
notification.** Acceptance is not complete, so the invoice trigger has not fired. The same
applies to an open **Q&A** request — no acceptance, no invoice trigger.

---

## Step 14 — Report back

Summarise: what was sent or recorded, to whom, due when, what remains open. Call out
specifically:

- Any **conditions** still open on a conditional acceptance
- Any **Q&A call requested** — what feedback it needs to address, when it's scheduled, and
  that a formal response is still outstanding
- Any request now **overdue**
- Any rejection that is really a **change request** rather than rework — that has
  commercial consequences and needs naming as such
- Whether an **invoice notification** was issued, and to whom

---

## Run log

Every run appends a row to **`_process/pm-acceptance-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-acceptance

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

`pm-maturityassessment` scores **5.5 Validate Scope** from these rows — a run with no row counts as manual work, however good its output.

---

## Notes on judgement

- **One deliverable, one request.** Bundling produces answers you can't act on.
- **Accept major versions, not every edit.** A document's major version is what gets
  signed off; minor updates ride on the existing acceptance. Don't flood the client with
  requests for typo fixes, and don't let a real content change hide behind a minor number.
- **Never treat silence as acceptance** unless a contract clause says so in writing.
- **A Q&A request is a conversation, not a verdict.** Schedule it, keep the request open,
  and get the formal Accept / Accept with conditions / Reject after the call — don't let a
  good conversation stand in for sign-off.
- **Never send on the user's behalf.** Draft, hand over, stop.
- **The client's email is the evidence.** File it; don't summarise it away.
- **A rejection is information, not a failure.** Record the reason verbatim and classify
  it honestly — the most expensive mistake here is quietly reworking something that was
  actually a scope change.
- **Don't inflate a conditional acceptance into a clean one.** If conditions are open,
  the deliverable is not accepted, the status report should say so, and no invoice
  notification goes out.
