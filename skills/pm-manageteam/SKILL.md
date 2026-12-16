---
name: "pm-manageteam"
description: "Runs the team-management cadence for the next delivery phase: checks the Team Roster and Project Profile, offering pm-onboarding/pm-offboarding for joiners and leavers; reads the Communications Management Plan and Tools & Technology for the team's interaction rhythm, common task system, testing/bug comms, and meeting toolset; schedules standup, planning, and delivery/demo meetings (Core required, External optional); and schedules pm-statusreport (day before/after planning) and pm-qualityreport (day before/after demo). With a calendar connector live, also offers a call reminder + agenda, transcript import via pm-transcripts, and a resource-changes check. Produces the Team Events Calendar. Runs in 03-Executing under pm-runcontroller."
---

# PM — Manage Team (pm-manageteam)

Runs the **recurring team-management cadence**: confirm who's on the team, confirm how the
team actually works together, then **schedule the next phase's meetings** and the
**status/quality reporting** that brackets them. It is the skill that turns the
Communications Management Plan's *rhythm* into **actual dated calendar entries** for the
next phase, and keeps `pm-statusreport` / `pm-qualityreport` running on a schedule tied to
real meeting dates rather than a fixed calendar rule.

Deliverable lives in `03-Executing/Team-Events-Calendar.md`.

## Show your work

Narrate each step, e.g. `▶ Step 3 — Schedule phase meetings`, and confirm what changed
before moving on, e.g. `✓ Step 3 — Schedule phase meetings · 6 meetings added to
03-Executing/Team-Events-Calendar.md`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It loads/creates the run-log at
`_process/pm-manageteam-run-log.md`, decides the run mode (only-not-done / from-first /
from-step N), narrates step start/finish, and resolves each step's declared inputs
(folder → connector → simulate → ask-30s → skip) so this can run start-to-finish
unattended (e.g. on a schedule at the start of every phase). Honor any run parameter
passed in (e.g. "rerun step 3"). The four steps below are the ordered step list the
controller drives.

---

## Step 1 — Roster & Profile check; offer onboarding/offboarding

**Purpose:** Make sure the team this skill schedules for is actually current before
booking anything against it.

**Inputs**
- `03-Executing/Team-Roster.md` `[folder: 03-Executing/Team-Roster.md] [required]`
- `01-Initiating/Project-Profile.md` `[folder: 01-Initiating/Project-Profile.md] [required]`

**Process steps**
1. Read the **Team Roster** — every row, their Team tier (Core/Internal/External/Client/
   Other), Status (Active/Inactive), commitment dates, time zone, and vacation calendar.
2. Read the **Project Profile** — delivery approach, reporting cadence, and any resourcing
   notes (e.g. "Partial" resourcing, names still TBD).
3. Compare the two: flag anyone in the Profile's known-resources list who has **no Roster
   row** (a likely joiner not yet onboarded), anyone Roster-**Active** whose commitment
   **end date** has passed or falls inside the next phase (a likely leaver), and anyone
   **Inactive** who still appears in Profile resourcing notes (stale).
4. **Ask the user:** "Before I schedule the next phase, do you want to run **pm-onboarding**
   for anyone joining, or **pm-offboarding** for anyone leaving?" If yes, hand off to that
   skill, then return here once the Roster is updated. If no changes are needed, say so and
   continue.

**Output:** confirmed, current Roster and Profile in hand for Steps 2–4 (no file written by
this step).

---

## Step 2 — How the team works: comms, task system, verification, meeting tools

**Purpose:** Ground the next phase's schedule in how this project actually communicates,
not a generic default — read it rather than assume it.

**Inputs**
- `02-Planning/Communications-Management-Plan.md` `[folder: 02-Planning/Communications-Management-Plan.md] [required]`
- `02-Planning/Tools-and-Technology.md` `[folder: 02-Planning/Tools-and-Technology.md] [required]`

**Process steps** — read both documents and answer, in the user's words, each of:
1. **How are we interacting with the team?** — pull the per-cycle communication rhythm and
   the Communication Matrix (audience → channel → frequency) from the Communications
   Management Plan: what's async (Cowork/shared store) vs. synchronous (live meetings), and
   at what cadence.
2. **What is our common task system?** — the "Task / activity tools" row of the Operating
   Environment in Tools & Technology (the work-tracking board/backlog everyone uses).
3. **How are we communicating verification activities (testing and bugs)?** — the
   "Quality — Test cases" and "Quality — Bugs / defects" rows of the Operating Environment
   (where tests are tracked, where the defect tracker lives, and the triage/reporting
   channel from the Quality Management Plan's Defect Management section, if that plan
   exists).
4. **What is our meeting toolset?** — the "Meeting platform" row of the Operating
   Environment (where meetings/demos run and are recorded/transcribed) — this is the
   platform Step 3's invites are booked on.

Play back a short **Team Operating Snapshot** (4 bullets, one per question above) for the
user to confirm before scheduling. If either source document is missing, note the gap,
proceed with what's known, and mark the affected snapshot line *To be confirmed*.

**Output:** the confirmed Team Operating Snapshot (carried into Step 3; not saved as its
own file — it is recorded as the header of the Team Events Calendar in Step 3's output).

---

## Step 3 — Schedule the next phase's meetings

**Purpose:** Turn the confirmed rhythm into dated, attendee-correct calendar entries for
the upcoming phase/cycle.

**Inputs**
- Step 1's confirmed Roster (for attendees, tiers, time zones, vacations)
- Step 2's Team Operating Snapshot (for cadence and meeting platform)
- `02-Planning/WBS.md` or `_gantt/` schedule, if present `[folder] [simulate]` — for the next
  phase's date range and the current work-package reference
- `01-Initiating/Project-Profile.md` — Planned Start/End Date and Reporting Cadence, used
  when no WBS/Gantt is available

**Process steps**
1. **Establish the next phase's date range.** Prefer the next work package/cycle's start
   and end dates from the WBS or Gantt schedule; if neither exists, derive a phase window
   from the Project Profile's planned dates and reporting cadence (e.g. the next 2–4 weeks).
2. **Determine the meeting set and cadence**, from the Team Operating Snapshot / Communications
   Management Plan's per-cycle rhythm:
   - **Standup** — recurring at the project's team-update cadence (from the Comms Plan or
     the Profile's reporting cadence, e.g. "twice-weekly"); one entry per occurrence in the
     phase window.
   - **Planning** — at the start of the phase/cycle (cycle kickoff).
   - **Delivery / Demo** — at the end of the phase/cycle (cycle review/demo).
3. **Resolve attendees per meeting** from the Roster:
   - **Core team → Required.**
   - **Internal team → Required** (same organisation as Core, unless the Roster/Comms Plan
     says otherwise).
   - **External team → Optional.**
   - **Client team** → follow the Communications Management Plan's Communication Matrix for
     that meeting type (typically Required for Planning/Demo, not invited to internal
     Standup) — state the assumption if the matrix doesn't say explicitly.
   - Exclude anyone **Inactive**, and flag (don't silently drop) anyone whose **vacation
     calendar** in the Roster covers the proposed date — offer to reschedule that person's
     invite or note them as "Required — on vacation, needs reschedule."
4. **Book or log each meeting.** If a calendar connector for the meeting platform (Step 2)
   is connected, offer to create the real calendar event and capture the **join link** it
   returns. If no connector is connected, or the user declines booking, record the entry in
   the Team Events Calendar with the join link marked *TBD — book in <meeting platform>*.
5. **Number each meeting in series** — prefixed by the current **work package reference**
   if one exists (e.g. `WP-03`), otherwise by **week number** (e.g. `W37`) — per meeting
   type, e.g. `WP-03 · Standup #1`, `W37 · Planning #1`, `WP-03 · Demo #1`.
6. **Write a brief agenda** per meeting from its purpose (Standup: done/doing/blocked per
   person; Planning: next work packages, capacity, iteration goal; Demo: what was built,
   feedback, decisions/sign-off needed).
7. Show the proposed schedule for the user to confirm before saving.

**If a calendar connector is live for the meeting platform**, after scheduling/logging this
phase's meetings, ask the user three more things (each is a separate yes/no — don't bundle
them into one question):

8. **Send a reminder + agenda now?** For an upcoming call — one just scheduled in this run,
   or any other call already on the connected calendar — offer to send attendees a reminder
   with that meeting's agenda right now, rather than waiting for the platform's own
   reminder. If yes, send it through the connector (email, or a calendar-invite update/
   description edit, whichever the platform supports) using the agenda drafted for that
   meeting; confirm what was sent and to whom.
9. **Import the transcript from a previous call?** Ask whether there's a transcript from a
   recent past call to bring into the project. If yes, **call `pm-transcripts`**, passing the
   call's transcript file — it processes the call into
   tasks, questions, decisions and changes, flags potential issues, and drafts the meeting-summary
   circulation email. Resume this skill's remaining steps once `pm-transcripts` finishes.
10. **Any resource changes, this period or next period?** Ask directly whether anyone is
    joining or leaving this period or next — a verbal heads-up that wouldn't show up in the
    Roster/Profile comparison Step 1 already ran. If yes, hand off to `pm-onboarding` or
    `pm-offboarding`, then return here; if it affects meetings already scheduled in this
    run, revisit the attendee list for those meetings.

If no calendar connector is live, skip these three prompts — note in the summary that they
were skipped for lack of a connector, don't ask them anyway.

**Output:** `03-Executing/Team-Events-Calendar.md` (created or appended — see template).

---

> **At the start of an execution phase, check mobilisation first.** If this is the first delivery
> phase, or new procurement is due in it, schedule **`pm-procurement`** before the phase's
> first delivery activity — environments, licences and contracted people must be in place, and its
> readiness check is the go/no-go for starting work.

## Step 4 — Schedule pm-statusreport and pm-qualityreport against this phase's dates

**Purpose:** Keep status and quality reporting anchored to *this phase's actual meeting
dates*, not a fixed weekday, so the report always lands right before stakeholders need it
and right after to capture the outcome.

**Inputs**
- Step 3's confirmed Planning and Delivery/Demo dates for this phase

**Process steps**
1. For **every Planning meeting** date `P` scheduled in Step 3, compute two run dates for
   **`pm-statusreport`**: `P − 1 day` and `P + 1 day`.
2. For **every Delivery/Demo meeting** date `D` scheduled in Step 3, compute two run dates
   for **`pm-qualityreport`**: `D − 1 day` and `D + 1 day`.
3. If a scheduling/trigger tool is available in this environment, offer to create a
   scheduled run for each date (one run per date, not a recurring rule — dates are
   phase-specific and will be recomputed next time this skill runs). If no scheduling tool
   is available, or the user declines, record the planned run dates in the Team Events
   Calendar's report-schedule table instead, so the PM (or `pm-runcontroller` on a manual
   trigger) knows when to run them.
4. Show the computed date list for confirmation before saving/scheduling.

**Output:** scheduled runs (where supported) and/or the **Report Schedule** table appended
to `03-Executing/Team-Events-Calendar.md`.

---

## Team Events Calendar template (`03-Executing/Team-Events-Calendar.md`)

```markdown
# Team Events Calendar — <Project Name>

**Phase / cycle:** <phase or work-package reference> · **Window:** <start date> – <end date>
**Team Operating Snapshot** (from Step 2):
- Interaction rhythm: <async/sync summary from Communications Management Plan>
- Common task system: <tool, from Tools & Technology>
- Verification (testing/bugs) communication: <test-case tool + defect tracker + triage channel>
- Meeting toolset: <meeting platform, from Tools & Technology>

## Meetings

| # | Type | Date | Time (TZ) | Title | Required | Optional | Join link | Agenda |
|---|------|------|-----------|-------|----------|----------|-----------|--------|
| WP-03 · Standup #1 | Standup | 2026-09-01 | 09:00 (UK) | WP-03 Standup #1 | Core, Internal | External | TBD — book in <platform> | Done / doing / blocked per person |
| WP-03 · Planning #1 | Planning | 2026-09-02 | 10:00 (UK) | WP-03 Planning #1 | Core, Internal, Client | External | TBD | Next work packages, capacity, iteration goal |
| WP-03 · Demo #1 | Delivery/Demo | 2026-09-12 | 15:00 (UK) | WP-03 Demo #1 | Core, Internal, Client | External | TBD | What was built, feedback, decisions/sign-off |

## Meeting Change Log

Add a row whenever a meeting is cancelled or rebooked. Never delete the original meeting.
`pm-statusreport` reads this to score Engagement.

| Date recorded | Meeting # | Change (Cancelled / Rebooked) | Original date | New date | Initiated by (Team / Client) | Reason |
|---|---|---|---|---|---|---|

## Report Schedule (derived from meeting dates above)

| Report | Anchor meeting | Anchor date | Run date | Status |
|--------|-----------------|-------------|----------|--------|
| pm-statusreport | WP-03 · Planning #1 | 2026-09-02 | 2026-09-01 | Scheduled / Logged |
| pm-statusreport | WP-03 · Planning #1 | 2026-09-02 | 2026-09-03 | Scheduled / Logged |
| pm-qualityreport | WP-03 · Demo #1 | 2026-09-12 | 2026-09-11 | Scheduled / Logged |
| pm-qualityreport | WP-03 · Demo #1 | 2026-09-12 | 2026-09-13 | Scheduled / Logged |

*Version | Date | Author | Status*
```

---

## Completion checklist

- [ ] `pm-runcontroller` called; run-log written at `_process/pm-manageteam-run-log.md`
- [ ] Roster and Project Profile read; onboarding/offboarding offered if a gap was found
- [ ] Communications Management Plan and Tools & Technology read; Team Operating Snapshot
      confirmed (interaction rhythm, task system, verification comms, meeting toolset)
- [ ] Next phase's Standup / Planning / Delivery-Demo meetings scheduled or logged, with
      Core+Internal Required and External Optional (Client per the Communication Matrix),
      numbered by work-package reference or week number, each with a brief agenda
- [ ] If a calendar connector is live: reminder + agenda offered for an upcoming call,
      transcript import offered (handed to `pm-transcripts` if accepted), and a resource-changes
      check-in asked for this period/next (handed to `pm-onboarding`/`pm-offboarding` if
      needed) — or, if no connector, noted as skipped
- [ ] `pm-statusreport` runs scheduled/logged for the day before and after each Planning
      meeting; `pm-qualityreport` runs scheduled/logged for the day before and after each
      Delivery/Demo meeting
- [ ] `03-Executing/Team-Events-Calendar.md` saved

## Notes on judgement

- **Roster is the source of truth for attendees.** Never invite someone Inactive; flag,
  don't silently skip, a Required person whose vacation covers the date.
- **Core/Internal required, External optional** is the rule as given; Client attendance
  follows the Communications Management Plan's matrix — state the assumption if it isn't
  explicit there.
- **Dates are phase-specific, not a recurring rule.** Re-run this skill at the start of
  each new phase/cycle to schedule the next one — don't project a single cadence across the
  whole project, since work-package boundaries shift.
- **Booking is offered, not forced.** If no calendar connector is live for the meeting
  platform, still produce the full Team Events Calendar with join links marked TBD — the
  schedule itself is the useful artefact even before it's booked.
