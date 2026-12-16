---
name: "pm-scheduleplan"
description: "Plan Schedule Management through Develop Schedule (PMBOK 6.1-6.5) — a chained sub-skill of pm-planning, run after the WBS, effort estimates and resource plan exist. Defines the schedule approach and calendars (working days, holidays, resource availability), decomposes work packages into activities, sequences them with typed dependencies and lag, converts effort into elapsed duration through assigned resource units, then develops the schedule: critical path, float, schedule contingency, and an acceptance-trigger milestone at every work package end. Builds the plan directly in the pm-msproject data model (Project, Tasks, Resources, Assignments, Calendars, Dependencies) and hands off to pm-msproject to emit the importable CSVs. Produces the Schedule Management Plan, Activity List, Duration Estimates, Milestone List and the schedule baseline in 02-Planning. Runs under pm-runcontroller."
---

# PM — Schedule Plan (pm-scheduleplan)

Runs the **schedule planning processes — PMBOK 6.1 Plan Schedule Management, 6.2 Define
Activities, 6.3 Sequence Activities, 6.4 Estimate Activity Durations, 6.5 Develop Schedule** —
and **sets the schedule baseline**. A chained sub-skill of `pm-planning`.

**It builds the plan in the `pm-msproject` data model.** Activities, dependencies, resource
assignments and calendars are constructed as MS Project structures from the outset — `WBS Code`,
`Outline Level`, `Duration`, `Work`, `Predecessors`, `Milestone`, `Acceptance Trigger`,
`Constraint Type` — so the hand-off to `pm-msproject` is a straight emit, not a translation.
**`pm-msproject` owns the file format; this skill owns the schedule logic.**

**Outputs (in `02-Planning/`):** `Schedule-Management-Plan.md`, `Activity-List.md`,
`Activity-Duration-Estimates.md`, `Project-Schedule.md`, `Milestone-List.md`, and the
`MSProject-*` model and CSVs via `pm-msproject`.

**Note.** 6.6 Control Schedule is a Monitoring & Controlling process and stays with
`pm-monitoring` / `pm-statusreport`. This skill sets the baseline they measure against.

## Preconditions — run after WBS, estimates and resources

Confirm these exist before starting. If any is missing, say which and point the user at the skill
that produces it, then stop rather than inventing the input:

| Needed | From |
|---|---|
| `02-Planning/WBS.md`, `WBS-Dictionary.md` | `pm-planning` (Create WBS) |
| `02-Planning/Effort-Estimates.md` | `pm-planning` step 2.9a |
| `02-Planning/Work-Package-Plan.md` | `pm-planning` step 2.9b |
| `02-Planning/Resource-Management-Plan.md`, `Responsibility-Assignment-Matrix.md` | `pm-resourceplan` |

**A schedule built without effort estimates is a guess with dates on it.** If `Effort-Estimates.md`
does not exist, you can still produce the Schedule Management Plan (Step 2) and the calendar
(Step 3), but stop before durations and say plainly that the schedule cannot be developed yet.

## Show your work

Narrate each step, e.g. `▶ Step 5 — Sequence activities`, and confirm what changed, e.g.
`✓ Step 7 — Schedule developed · critical path 96 working days · 4 days total float · go-live 2027-02-01`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It **loads or creates the run-log at
`_process/pm-scheduleplan-run-log.md`, pre-seeded with every step below as `Pending`, and updates
each row to `Done` / `Skipped` / `Failed` with the output path and timestamp as the run
proceeds** — written even if the run is abandoned part-way, and the evidence
`pm-maturityassessment` scores from. **A process executed without a run-log row scores as
"Manual" no matter how good its output is.** It also decides the run mode (only-not-done /
from-first / from-step N / rerun N).

**The steps the controller drives:** Step 1 Gather inputs · Step 2 Plan Schedule Management ·
Step 3 Calendars & working time · Step 4 Define Activities · Step 5 Sequence Activities ·
Step 6 Estimate Durations · Step 7 Develop Schedule · Step 8 Emit the MS Project model ·
Step 9 Baseline & hand back.

---

## Step 1 — Gather inputs

**Inputs**
- `02-Planning/WBS.md` `[folder: 02-Planning/WBS.md] [required]`
- `02-Planning/WBS-Dictionary.md` `[folder: 02-Planning/WBS-Dictionary.md]`
- `02-Planning/Effort-Estimates.md` `[folder: 02-Planning/Effort-Estimates.md] [required]`
- `02-Planning/Work-Package-Plan.md` `[folder: 02-Planning/Work-Package-Plan.md]`
- `02-Planning/Resource-Management-Plan.md` `[folder: 02-Planning/Resource-Management-Plan.md] [required]`
- `02-Planning/Responsibility-Assignment-Matrix.md` `[folder: 02-Planning/Responsibility-Assignment-Matrix.md]`
- `01-Initiating/Project-Charter.md` — milestone commitments, go-live date, fixed constraints `[folder: 01-Initiating/Project-Charter.md] [required]`
- `01-Initiating/Project-Profile.md` — **delivery approach**, planned start/end `[folder: 01-Initiating/Project-Profile.md] [required]`
- `03-Executing/Team-Roster.md` — real availability, commitment dates, vacation `[folder: 03-Executing/Team-Roster.md] [simulate]`
- `04-Monitoring/Risk-Register.md` — risks that should shape contingency `[folder: 04-Monitoring/Risk-Register.md]`

Extract: work packages and their WBS codes; effort per work item **by tier** (Core / Internal /
Client / External); resources, roles and availability; the committed dates and any hard
constraints; and the **delivery approach**, which changes how the schedule is shaped (see Step 7).

**Output:** inputs loaded, preconditions confirmed (no file written).

---

## Step 2 — Plan Schedule Management (6.1)

Agree and record **how the schedule will be built, maintained and controlled**:

- **Units and granularity** — activities in days (default); the smallest activity worth tracking
  (default: **half a day**; anything smaller is noise in a project of this size).
- **Scheduling method** — critical path method (default), and the tool (`pm-msproject` → MS Project).
- **Level of detail** — activity-level inside a work package, milestone-level for reporting.
- **Variance thresholds** — what counts as a slip worth reporting (default: any activity on the
  critical path late by ≥ 1 day; any milestone at risk).
- **Baseline & re-baseline rules** — the baseline is set at Step 9; it changes **only** through
  `pm-changecontrol` and CAB approval. Re-forecasting inside the baseline is not a re-baseline.
- **Update cadence** — who updates progress and how often, tied to the Profile's reporting cadence.
- **Who owns the schedule** — normally the Delivery PM.

**Output:** `02-Planning/Schedule-Management-Plan.md`.

---

## Step 3 — Calendars & working time

**Do this before any duration is calculated.** A schedule built on an unstated calendar is the
most common cause of a plan that is wrong the day it is approved.

**The base calendar comes from `01-Initiating/Project-Profile.md`** — the **Country** and
**Time zone** in its Project Header. Read them from there rather than asking; confirm rather than
re-elicit.

1. **Base calendar** — working days and hours (default Mon–Fri, 8h/day), the **project time zone**
   from the Profile, and the **public holidays of the Profile's Country**.

   > **All parties work to the client's holiday schedule.** The base calendar is built on the
   > **client's country holidays** — the Country in the Project Profile — and **every tier follows
   > it: internal, external/contracted and client alike.** A supplier resource in another country
   > works the client's calendar, not their own. This gives one project calendar rather than a
   > patchwork, so a date means the same thing to everyone.

2. **Derive the holiday list from the Profile's Country and confirm it with the user.** Name each
   non-working day and its date. **Do not skip this** — an unnamed holiday list is an assumption,
   not a calendar. If the Profile has no Country or Time zone, say so and have it added there
   (`pm-initiating` Step 3) rather than holding the value only in the schedule.
3. **Seasonal shutdowns** — ask directly whether the **client** closes over Christmas/New Year,
   summer, or any other period. A shutdown inside a delivery phase is not a holiday detail, it is
   a schedule constraint.
4. **Individual variances live in the Team Roster, not in the base calendar.** Anything that makes
   one person's working time differ from the project calendar — their own national holidays where
   genuinely observed, booked vacation, a part-time pattern, a different time zone, a commitment
   start or end date — is recorded against their row in `03-Executing/Team-Roster.md` (columns
   *Time zone*, *Vacation calendar*, *Commitment %*, *Start*, *End*, *Availability notes*) and
   applied as a **resource calendar exception** over the base calendar. **The Roster is the source
   of truth for individual availability; the Profile is the source of truth for the project
   calendar.** Never fork one into the other.
5. **Client availability** — Client SMEs and users are usually **part-time on the project**.
   Record their availability separately; client-side activities (UAT, training, acceptance) are
   paced by it, and treating client resources as fully available is a standard way to build an
   undeliverable plan.

> **Flag it loudly if the calendar is unconfirmed.** State in the schedule that durations assume
> an unconfirmed calendar and that dates will move once it is set — and raise it as a potential issue rather
> than letting an approved baseline rest on an assumption.

**Output:** calendar section of `Project-Schedule.md`; resource calendars into the MS Project model.

---

## Step 4 — Define Activities (6.2)

Decompose each **work package** into the **activities** needed to produce it.

1. Work through the WBS bottom level. For each work package, list the activities that produce its
   deliverable — verb-led and discrete ("Configure chart of accounts", not "Financials").
2. **Split whenever the resource changes.** A different role on the same feature is its own
   activity — this is what makes effort, assignment and duration line up later. (Same rule as
   `pm-planning` step 2.9a.)
3. **Include the work that is not build work** — reviews, approvals, client sign-off waits,
   environment provisioning, data extracts, workshop preparation. These consume elapsed time and
   are the usual reason a "finished" plan runs late.
4. Carry each activity's **WBS code**, **work package**, **tier** (Core/Internal/Client/External)
   and **effort** from `Effort-Estimates.md`.
5. Add **milestones** (zero duration): phase gates from the Charter, plus — per `pm-msproject`
   step 2a — an **acceptance-trigger milestone at every work package end**, flagged
   `Acceptance Trigger = Yes`, which raises the acceptance request in `pm-acceptance`.

**Output:** `02-Planning/Activity-List.md` — `Activity ID | WBS | Work package | Activity | Tier | Role | Effort (d) | Milestone | Acceptance Trigger`.

---

## Step 5 — Sequence Activities (6.3)

Build the dependency network in MS Project syntax so it emits directly.

- **Dependency types:** `FS` finish-to-start (default), `SS` start-to-start, `FF` finish-to-finish,
  `SF` (rare — question any use of it). Record **lag** (`+2d`) and **lead** (`-1d`) explicitly.
- **Predecessor format:** `12FS+2d`, `7SS`, `9FF-1d` — MS Project's own syntax (`pm-msproject`).
- **Distinguish the kind of dependency** and say which each is:
  - **Mandatory** — physically required (cannot migrate data before the target is configured).
  - **Discretionary** — a preferred order, and therefore **the flex in the plan**.
  - **External** — outside the team's control (client sign-off, licence provisioning, a third party).
    External dependencies deserve a named owner and a date, or they become issues.
- **Do not create a dependency to model resource contention** — that is a resource-levelling
  problem, handled in Step 7. Sequencing is about the work, not who is free.
- Check every activity has a predecessor and a successor except the true start and end. **Dangling
  activities are the commonest defect in a network** and quietly break the critical path.

**Output:** the dependency set, into `Activity-List.md` and the MS Project Tasks model.

---

## Step 6 — Estimate Activity Durations (6.4)

**Effort is not duration.** Convert one to the other explicitly:

```
Duration (working days) = Effort (person-days) ÷ (assigned resources × their availability %)
```

So 10 person-days with one resource at 50% availability is **20 working days**, not 10.

1. Apply the formula per activity using the resource assignment and the Step 3 calendars.
2. **Apply the calendar** — durations are working days; the elapsed dates land only after
   non-working time is applied.
3. **Three-point / PERT** where an activity is uncertain — record `Optimistic / Most likely /
   Pessimistic` and use `(O + 4M + P) ÷ 6`. Use it for the genuinely uncertain activities (data
   migration, anything gated on client input), not for everything.
4. **State the basis of estimate** per activity — comparable work, expert judgement, or parametric.
5. **Do not pad individual activities.** Contingency belongs in one visible buffer (Step 7), not
   hidden in every estimate where it silently gets consumed.
6. **Client-side activities are paced by client availability**, not by effort — a 2-day UAT effort
   at 20% SME availability is 10 working days.

**Output:** `02-Planning/Activity-Duration-Estimates.md` — effort, resources, availability, duration, basis, and PERT values where used.

---

## Step 7 — Develop Schedule (6.5)

1. **Calculate the schedule** — forward and backward pass across the network to get early/late
   start and finish, then **total float** and **free float** per activity.
2. **Identify the critical path** — the zero-float chain. Name it explicitly and state its length
   in working days. **If more than one path is near-critical (float ≤ 2 days), say so** — a
   near-critical path is where slippage actually comes from.
3. **Resource-level.** Check no resource is booked over their availability. Level by moving
   activities within their float first; only extend the schedule when float is exhausted, and say
   which activities moved and why.
4. **Shape by delivery approach** (from the Project Profile):
   - **Waterfall** — sequential phases, gate at each phase end.
   - **Agile** — timeboxed iterations; scope flexes, dates don't.
   - **Hybrid** — **phase-gated milestones with iterative delivery inside each work package**.
     Schedule the **gates and the work-package windows** firmly; inside a window, schedule the
     iteration pattern (discover → configure → migrate → demo) rather than pretending to know the
     day-by-day order. Do not fabricate activity-level precision inside a package that will be
     planned iteratively.
5. **Set the schedule contingency explicitly.** Compare the calculated critical path end against the committed
   date and state the **buffer in days**. **If the buffer is zero or negative, say so plainly and
   raise it as a potential issue** — do not silently compress activity durations to make the plan fit a
   committed date. A plan that meets its date only by having no contingency has not been shortened,
   it has been made brittle.
6. **Check the gates** — every acceptance-trigger milestone falls at its work package's end and
   after the activities that produce the deliverable.
7. Show the schedule for confirmation before saving.

**Output:** `02-Planning/Project-Schedule.md` (phases, activities, dates, dependencies, critical
path, float, buffer) and `02-Planning/Milestone-List.md` (with acceptance triggers).

---

## Step 8 — Emit the MS Project model

**Call `pm-msproject`** and hand it the model built above. It writes:

- `02-Planning/MSProject-Plan.md` — the structured model (Project · Tasks · Resources ·
  Assignments · Calendars · Baseline).
- `02-Planning/MSProject-Tasks.csv` — `ID,WBS,Outline Level,Task Name,Duration,Work,Start,Finish,Predecessors,Milestone,Acceptance Trigger,Constraint Type,Constraint Date,Resource Names,Notes`
- `02-Planning/MSProject-Resources.csv` — `ID,Resource Name,Type,Max Units,Std Rate,Ovt Rate,Cost/Use,Base Calendar,Notes`
- `02-Planning/MSProject-Assignments.csv` — `Assignment ID,Task ID,Resource ID,Units,Work,Actual Work,Remaining Work`

Check before handing over: summary rows carry no duration (rolled up); every work package has its
acceptance-trigger milestone row at `Duration 0d`; predecessors use MS Project syntax; resource
units are set. **`MSProject-Assignments.csv` is what `pm-statusreport` later reads for actual
effort (AC)** — if `Actual Work` is not going to be maintained, say so now, because earned value
will not be measurable.

**Output:** the MS Project model and CSVs, via `pm-msproject`.

---

## Step 9 — Baseline & hand back

- **Set the schedule baseline** — record the baseline date and note that it changes only through
  `pm-changecontrol`.
- Write the **basis of the schedule** into `Project-Schedule.md`: which calendar and holidays were
  applied, whether they were confirmed or assumed, the availability assumptions per tier, the
  buffer, and anything estimated rather than known.
- **Raise a potential issue** for any of: zero/negative buffer, an unconfirmed calendar, a near-critical
  second path, or a client-availability assumption the Roster does not support. Do not raise
  these as risks.
- Hand back to `pm-planning` — the schedule feeds **Cost** (`pm-costplan`, which needs the
  time-phased effort for the cost baseline) and the **Test Plan** (`pm-requirements` step 6, which
  needs the demo dates per work package).

**Output:** baselined `Project-Schedule.md`; potential issues raised; control returned to `pm-planning`.

---

## When an issue surfaces

1. **Check the Risk Register** (`04-Monitoring/Risk-Register.md`) for a risk that covers the issue.
2. **Covered, with an approved response:** show the risk ID, its source, the approved mitigation
   plan, trigger and owner.
3. **Covered, but no approved response:** show what is recorded, document the proposed
   mitigation, and ask who approves it. The issue stays open until it is approved.
4. **Close on acceptance:** when the user confirms the issue is handled as that accepted risk
   (the approved plan is being applied, or the risk is accepted as it stands), set the issue to
   **Closed** in `03-Executing/Issue-Log.md` with the risk ID, who accepted it, the date and the
   resolution. If it was not yet logged, record it there as closed. Never close without
   that confirmation.
5. **Not covered:** document the issue in the Issue Log and keep it open. Do not create or flag
   a risk; `pm-riskmanagement` considers it in its next review.

## Completion checklist

- [ ] `pm-runcontroller` called at start; `_process/pm-scheduleplan-run-log.md` written with a row per step
- [ ] Preconditions confirmed — WBS, effort estimates and resource plan all present (or the run stopped and said which is missing)
- [ ] **Schedule Management Plan** saved — units, method, thresholds, baseline rules, owner
- [ ] **Base calendar taken from the Project Profile** (Country + Time zone) and confirmed — **client's holidays applied to all tiers**; seasonal shutdowns asked about; flagged in the schedule if assumed rather than confirmed
- [ ] **Individual variances read from the Team Roster** (time zone, vacation, commitment %, start/end) and applied as resource-calendar exceptions — not merged into the base calendar
- [ ] **Client availability recorded separately**; client-side activities paced by it
- [ ] **Activity List** saved — activities split by resource, non-build work included, milestones and **an acceptance-trigger milestone per work package**
- [ ] **Dependencies** typed (FS/SS/FF/SF) with lag in MS Project syntax; mandatory / discretionary / external distinguished; **no dangling activities**; no dependency used to model resource contention
- [ ] **Durations derived from effort ÷ resources × availability**, not asserted; PERT used where uncertain; basis of estimate recorded; **no padding inside activities**
- [ ] **Critical path identified and stated**, with float; near-critical paths (float ≤ 2d) called out
- [ ] Resources levelled within float where possible; extensions explained
- [ ] Schedule **shaped to the delivery approach** in the Project Profile
- [ ] **Schedule contingency stated in days** — and raised as a potential issue if zero or negative
- [ ] `pm-msproject` called; model and CSVs emitted and spot-checked
- [ ] **Schedule baseline set**; basis of schedule and assumptions written down
- [ ] Potential issues raised for calendar, buffer, and availability assumptions
- [ ] Handed back to `pm-planning`; cost and Test Plan dependencies named

## Notes on judgement

- **Effort is not duration.** Every date in the plan comes from effort divided by who is actually
  available. A schedule that skips that step is a wish.
- **The calendar is not a detail.** Unapplied holidays and shutdowns are the most reliable way to
  produce a plan that is already wrong when it is signed.
- **One project calendar, exceptions per person.** The client's holiday schedule governs every
  tier; individual differences belong in the Roster as exceptions. Two competing base calendars
  means no one can agree what a date means.
- **Client resources are part-time.** Scheduling client activities at full availability is how UAT
  and training slip.
- **Contingency belongs in one visible place.** Padding hidden inside activities is consumed
  invisibly and cannot be managed.
- **A committed date is a constraint, not an input to the calculation.** Calculate the schedule
  honestly, then compare it to the commitment and report the gap. Compressing durations until the
  arithmetic agrees with the date is not planning.
