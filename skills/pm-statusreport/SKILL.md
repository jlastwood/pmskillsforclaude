---
name: "pm-statusreport"
description: "Generate the periodic project status report — the circulated view of where the project stands. Scores eleven RAG dimensions (including Engagement from meeting cancellations/rebookings, and Sentiment from transcripts), computes schedule and effort performance (PV/AC/EV/SPI/CPI) from the pm-msproject data model's baseline and assignments, and pulls accomplishments, next steps, upcoming milestones, delivery progress by work package, recent decisions and top risks from the pm-* registers (Risk Register, Decision Log, Change Register, Acceptance Log, Team Roster, Team Events Calendar). Opens a management action item in the Issue Log for every Amber/Red dimension so findings get owned. Takes the Quality RAG from pm-qualityreport rather than deriving its own. Produces 04-Monitoring/Project-Performance-Report.md and a circulated status-week{NN}.html. Runs under pm-runcontroller, scheduled by pm-manageteam the day before and after each planning meeting."
---

# PM — Status Report (pm-statusreport)

The **circulated status report**: where the project stands this period, what moved, what is at
risk, and what needs a decision. It reads the **`pm-msproject` data model** for schedule and
effort, and the **`pm-*` registers** for everything else.

**Deliverables:**
- `04-Monitoring/Project-Performance-Report.md` — **owned by this skill**. The Markdown record
  for PMBOK **4.5 Monitor and Control Project Work**, refreshed each run, and the file
  `pm-closing` reads at close-out.
- `04-Monitoring/status-week{NN}.html` — the circulated report for the period.
- `03-Executing/Issue-Log.md` — **owned by this skill**. Management action items raised from
  Amber/Red dimensions (Step 5). `pm-initiating`, `pm-scheduleplan` and `pm-monitoring` may also
  record or close issues there, on user confirmation.

**Scheduled by `pm-manageteam`** for the **day before and the day after each planning
meeting** — the day-before run frames the planning session, the day-after run records what it
decided.

## How this differs from pm-monitoring and pm-qualityreport

Three skills write into `04-Monitoring/`. Keep the boundary clean:

| Skill | Owns | Scope |
|---|---|---|
| **`pm-statusreport`** (this) | `Project-Performance-Report.md`, `status-week{NN}.html`, `Issue-Log.md` | The **circulated status view** on the reporting cadence — RAG, progress, decisions, risks, actions. |
| `pm-monitoring` | `week{NN}.html` and the control-process deliverables | The **full Monitoring & Controlling process group** — deep earned-value analysis and every control process. |
| `pm-qualityreport` | `quality-week{NN}.html` | The **authority on the Quality RAG**. |

**Never derive a Quality RAG here** — read the latest `quality-week{NN}.html` and cite it. If
none exists, report Quality as Grey and say `pm-qualityreport` has not run. Likewise, if
`pm-monitoring` has produced a current-period earned-value figure, reuse it rather than
computing a second, differing one; say which you did.

## Show your work

Narrate each step, e.g. `▶ Step 3 — Score RAG dimensions`, and confirm what changed, e.g.
`✓ Step 5 — Action items · 2 opened (ISS-004 Schedule, ISS-005 Cost), 1 already open`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It loads/creates the run-log at
`_process/pm-statusreport-run-log.md`, decides the run mode (only-not-done / from-first /
from-step N / rerun N), narrates step start/finish, and resolves each step's declared inputs
(folder → connector → simulate → ask-30s → skip) so this can run unattended on its scheduled
dates. Honor any run parameter passed in (e.g. "rerun step 4"). The ten steps below are the
ordered step list the controller drives.

---

## Guardrails

- **No client or supplier company names** — use role labels ("Client", "Supplier", "External
  Consultant"), matching `pm-monitoring` and `pm-qualityreport`.
- **No commercial figures** in the circulated report — no rates, prices, margin, contract
  values or budget amounts. **Effort performance is reported in person-days**, which is why
  the Cost section stays useful without breaking this rule. If a risk, decision or change you
  are summarising carries a commercial detail, cite its ID (e.g. `RISK-004`, `DEC-026`,
  `CR-003`) followed by **"see commercials"** in place of the figure.
- **Mask sensitive content** in any quoted defect, issue or risk text.
- **Report what exists — never invent a number.** A dimension with no source data is **Grey**,
  not Green, and Grey is never upgraded to make a report look finished.

---

## Percent complete — how it is and isn't calculated

**Read this before computing any progress figure.** Getting it wrong produces numbers that
look authoritative and mean nothing.

### A single task is 0% or 100%. Nothing in between.

- A task is **0%** until it is delivered; **100%** when its status is Delivered/Done.
- Delivery is recorded by `pm-delivery` in `03-Executing/Delivery-Log.md` and the WBS Dictionary
  `Status` column; read both.
- **Treat the MS Project `% Complete` field as indicative only** — a hand-typed impression,
  not a measurement. Do not report it as fact, do not use it in a calculation, and do not
  compare it between tasks. The plugin has no effort-logging-against-estimate process feeding
  it.
- **Never infer a percentage** for a task in progress, and **never derive earned value from an
  individual task's percentage.**
- If someone wants task-level percent tracking, that is a **change** — new tooling and ongoing
  delivery-team cost. Route it to `pm-changecontrol`; don't quietly start collecting it.

### A group of tasks can have a percentage. Equal weight each.

```
group % complete = (tasks delivered ÷ total tasks in group) × 100
```

**Every task carries equal weight.** Do not weight by duration, effort, or perceived
difficulty — there is no data to justify the weighting, and a weighted figure implies a
precision that is not there. A work package with 12 tasks, 3 delivered, is **25% complete** —
not "roughly a third because the big ones are done".

This applies to the work-package roadmap (Step 7), phase progress, and the **EV** input in
Step 4, which uses the group-level figure only.

### Better evidence than a percentage

For continuous activities spanning the project, prefer **acceptance records**
(`03-Executing/Acceptance-Log.md`), **acceptance-trigger milestone completion**, and commit
history. A continuous activity forced into a fixed window will always eventually read as late,
and any percentage attached to it is invented.

---

## Step 1 — Gather inputs

**Inputs — the pm-msproject data model**
- `02-Planning/MSProject-Plan.md` `[folder: 02-Planning/MSProject-Plan.md] [required]`
- `02-Planning/MSProject-Tasks.csv` `[folder: 02-Planning/MSProject-Tasks.csv] [required]`
- `02-Planning/MSProject-Resources.csv` `[folder: 02-Planning/MSProject-Resources.csv]`
- `02-Planning/MSProject-Assignments.csv` `[folder: 02-Planning/MSProject-Assignments.csv]`

**Inputs — the pm-* registers**
- `04-Monitoring/Risk-Register.md` `[folder: 04-Monitoring/Risk-Register.md]`
- `04-Monitoring/Change-Register.md` `[folder: 04-Monitoring/Change-Register.md]`
- `03-Executing/Decision-Log.md` `[folder: 03-Executing/Decision-Log.md]`
- `03-Executing/Acceptance-Log.md` `[folder: 03-Executing/Acceptance-Log.md]`
- `03-Executing/Team-Roster.md` `[folder: 03-Executing/Team-Roster.md] [required]`
- `03-Executing/Team-Events-Calendar.md` `[folder: 03-Executing/Team-Events-Calendar.md]`
- `03-Executing/Issue-Log.md` `[folder: 03-Executing/Issue-Log.md]`
- Meeting summaries for the period, in `03-Executing/Meetings/` `[folder: 03-Executing/Meetings] [connector]`
- `03-Executing/Process-Improvement-Log.md` `[folder: 03-Executing/Process-Improvement-Log.md]`
- `01-Initiating/Project-Profile.md` `[folder: 01-Initiating/Project-Profile.md] [required]`
- `02-Planning/Product-Requirements-Document.md` `[folder: 02-Planning/Product-Requirements-Document.md]`
- `02-Planning/Requirements-Traceability-Matrix.md` `[folder: 02-Planning/Requirements-Traceability-Matrix.md]`
- `02-Planning/Test-Plan.md` `[folder: 02-Planning/Test-Plan.md]`
- `02-Planning/Cost-Baseline.md` `[folder: 02-Planning/Cost-Baseline.md]`
- Latest `04-Monitoring/quality-week*.html` and `04-Monitoring/week*.html`, and the previous
  `status-week*.html` `[folder: 04-Monitoring]`

| Input | What to extract |
|---|---|
| **MSProject-Plan.md** | §1 Project (start, finish, base calendar); §2 Tasks (WBS code, outline level, duration, work, predecessors, **Milestone**, **Acceptance Trigger**); §4 Assignments; §9 **Baseline** — the planned-work curve behind PV. |
| **MSProject-Tasks.csv** | Per task: `Start`, `Finish`, `Predecessors`, `Milestone`, `Acceptance Trigger`, `Resource Names`, `WBS`, `Outline Level`. Drives Schedule RAG, accomplishments, next steps, and upcoming milestones. **Summary rows (Outline Level 1, no Duration) are roll-ups — never count them as tasks** in a percentage. |
| **MSProject-Assignments.csv** | `Work`, **`Actual Work`**, `Remaining Work` per assignment → **AC** in person-days (`Actual Work` hours ÷ 8). `Actual Work` is populated by **`pm-timerecord`** from `03-Executing/Timesheet-Register.csv` — delivery and management hours only. **Overhead hours are excluded by design**; they are not missing actuals and must never be added back into AC. |
| **MSProject-Resources.csv** | `Max Units` (availability) per resource → Resources RAG, read together with the Roster. |
| **Project-Profile.md** | **Reporting cadence** (which sets this report's period), planned start/end, country, currency, project short name for the report title. |
| **Team Roster** | Who the PM is (for Step 5 action-item assignment), who is Active, commitments and vacation — the Resources dimension. |
| **PRD · RTM · Test Plan** | The **Requirements** dimension: validated vs Draft counts, Must-priority requirements with no acceptance criteria, RTM coverage gaps, requirements with no test case, and open Fit/Gap decisions. |
| **Risk / Change / Decision / Acceptance logs** | Top open risks, open change requests, the last 3 decisions, and what has been formally accepted. |
| **Team Events Calendar** | Upcoming standups, planning and delivery/demo sessions for the period ahead. |
| **Latest quality-week{NN}.html** | The **Quality RAG** — taken, not derived. |
| **Latest week{NN}.html** | Any current-period earned-value figures from `pm-monitoring` to reuse. |

If the MS Project model does not exist, say so and point the user at **`pm-msproject`** (which
itself needs the WBS and requirements first) — then report Schedule and Cost as **Grey — no
baseline**, and continue with the register-driven sections rather than stopping.

Note the last-modified timestamp of every file read; it goes in the Data Sources appendix.

**Output:** all sources loaded (no file written by this step).

---

## Step 2 — Establish the reporting period

1. Read the **reporting cadence** from the Project Profile (e.g. "Bi-weekly (project status) |
   Monthly (cost) | Twice-weekly (team updates)"). **The pm-statusreport cadence governs this
   report** — do not assume weekly because the file is named by week.
2. The reporting period runs **Monday to Sunday, ending Sunday**, matching `pm-monitoring`.
   Derive the zero-padded week number `{NN}` from the schedule baseline start in
   `MSProject-Plan.md` §1, so the same calendar week always resolves to the same file.
3. Derive: the period label ("14 – 27 September 2026"), **Week N of total** to the planned end
   date, and the go-live/target date.
4. **Re-running within the same period replaces that period's file** — never a second report.

**Output:** period metadata for the report header.

---

## Step 3 — Score the eleven RAG dimensions

For each, produce a RAG and a one-to-two sentence factual comment citing IDs.

| Dimension | Signals |
|---|---|
| **Schedule** | Tasks in `MSProject-Tasks.csv` with `Finish` < today not marked delivered; acceptance-trigger milestones passed or missed; predecessor chains slipping. |
| **Scope** | The **scope baseline** — is what we agreed to deliver still what we are delivering? Open change requests in the Change Register; scope items raised in meetings and not yet routed; any work under way that is not traceable to the baseline (scope creep); fixed-scope phases from the SOW being pressed against. |
| **Requirements** | The **requirement set** — is what we are building actually defined and agreed? From `02-Planning/Product-Requirements-Document.md` and the RTM: how many requirements are **validated vs still Draft/needs-confirmation**; **Must**-priority requirements with no acceptance criteria; RTM coverage gaps (a requirement with no source, a business need with no requirement); requirements with **no test case** in the Test Plan; and any **Fit/Gap item** still awaiting a client decision. |
| **Issues** | Open entries in `03-Executing/Issue-Log.md`, including action items this skill opened previously. |
| **Risk** | Open risks by score from the Risk Register; Critical/High rising = Amber/Red. |
| **Cost** | **Set by Step 4** — do not set it by hand. |
| **Resources** | Roster Active vs. plan: commitments ending, vacations, unfilled roles. **A plan `Resource Name` may name a contracted team, not an individual** — read capacity from the Roster and `Max Units`, never infer a conflict from concurrent tasks against the same name. |
| **Quality** | **Taken from the latest `quality-week{NN}.html`** — do not derive it. Grey if `pm-qualityreport` has not run. |
| **Change** | No open changes = Green; open/under assessment = Amber; an unmanaged baseline breach = Red. |

**Scope and Requirements are scored separately and often disagree — that is the point.** Scope
answers *are we still building the agreed thing?*; Requirements answers *is that thing defined
well enough to build and test?* A project can sit comfortably Green on Scope — baseline set, no
change requests — while Requirements is Red because most of the requirement set is unvalidated
and Configuration is about to start. Merging them hides exactly the problem a status report
exists to surface. **Never let a Green Scope carry a weak Requirements position**, and say which
of the two is driving any concern.

**On overdue tasks — check whether the task is genuinely late or merely mis-scheduled.** Before
reporting a Schedule problem, sanity-check the offenders: is the work actually outstanding, or
was it delivered and never recorded? Is it a continuous activity wrongly given a fixed window?
A Red driven by stale plan data looks identical to a Red driven by slippage, and only one of
them needs managing. Say which you are looking at.

If the user supplies explicit RAG overrides, use them.

### Engagement — meeting cancellations and rebookings

Source: the **Meeting Change Log** in the Team Events Calendar, checked against the connected
calendar where one is available. For meetings scheduled in the reporting period:

**Change rate** = meetings cancelled or rebooked ÷ meetings scheduled. Count each meeting once,
however many times it moved.

| RAG | When |
|---|---|
| 🟢 Green | 10% or less |
| 🟡 Amber | Over 10% and up to 25%, or a planning or demo meeting was cancelled and not rebooked |
| 🔴 Red | Over 25% |
| Grey | No meetings scheduled, or changes were not recorded |

Comment with the counts (cancelled, rebooked, scheduled), how many were initiated by the team
and by the client, and the change from the last period. No recorded changes is not proof of none:
if the log is not being kept and no calendar is connected, score Grey.

### Sentiment — one dimension, team and client commented separately

Source: the `## Sentiment` section of each meeting summary in `03-Executing/Meetings/` for the
period (`pm-transcripts`). Rate **Team** and **Client** separately, then show **one** RAG, the worse
of the two.

| RAG | When (for either group) |
|---|---|
| 🟢 Green | Positive or neutral across meetings |
| 🟡 Amber | Mixed, or negative in one meeting |
| 🔴 Red | Negative in two or more meetings, or negative again after a negative last period |
| Grey | No transcript or notes for that group |

The one Sentiment row always carries two comments, **Team:** and **Client:**, each with its
rating, the number of meetings it rests on, and the main topic behind it. If one group has no
data, say so; do not infer it from the other. Say when the reading comes from AI-generated notes
and not a transcript. **Summarise by group only: no names and no quotes.** The report is
circulated, so before it goes to anyone on the client side, ask the user to confirm the
sentiment comments.

**Output:** eleven dimensions scored with comments.

---

## Step 4 — Schedule & effort performance

Effort is reported in **person-days**, never currency (see Guardrails).

- **BAC** — total planned `Work` across all non-summary tasks in `MSProject-Tasks.csv`
  (hours ÷ 8), or the baseline in `MSProject-Plan.md` §9 / `02-Planning/Cost-Baseline.md`
  where one exists.
- **PV** — planned work for every task whose baseline `Finish` is on or before the period end.
- **AC** — `Actual Work` summed from `MSProject-Assignments.csv` (hours ÷ 8), which
  **`pm-timerecord`** posts from the Timesheet Register. **Do not treat a missing assignment's
  actuals as zero** — note the coverage gap explicitly rather than letting it silently
  understate AC. If `03-Executing/Timesheet-Register.csv` does not exist, or its latest import
  batch predates the period end, say **AC is unmeasured** and name the last import date; do not
  report a CPI computed from stale actuals.
- **EV** — `EV = (overall group % complete from Step 7) × BAC`. **Group-level only** — never
  sum individual task percentages.
- **SPI** = EV ÷ PV · **CPI** = EV ÷ AC. If AC is 0 or no baseline exists, report
  **"Not yet measurable"** rather than dividing by zero.

RAG from the indices (swap in the user's thresholds if they set any):
🟢 ≥ 0.95 · 🟡 0.85–0.95 · 🔴 < 0.85, or no baseline exists yet.

**Cadence.** If the Profile sets a slower cost cadence than the status cadence (commonly
monthly cost vs. bi-weekly status), and the previous `status-week*.html` already carries
figures stamped within the current cost period, **reuse them verbatim with their as-of date**
rather than recomputing. State the as-of date prominently — a reader must not mistake a
monthly figure for a live one.

**If performance cannot be measured, say so plainly and say why.** Make clear whether it is a
**reporting gap** (actuals not being recorded) or genuine **over-run** — they are different
problems and only one is about delivery.

**Output:** PV/AC/EV/SPI/CPI (or "not yet measurable" + cause), and the Cost RAG for Step 3.

---

## Step 5 — Open management action items for every Amber/Red dimension

A status report that flags a problem and moves on without anything owning the fix is not
useful. Run this **after** all eleven dimensions are final.

1. **Identify the PM** from the Team Roster (Role containing "Project Manager"). If several
   match or none do, ask once who the initial assignee is — the answer repeats every run.
2. **Check for an existing open item first.** For each Amber/Red dimension, look in
   `03-Executing/Issue-Log.md` for an open entry with that **RAG Dimension**. If one exists,
   do not duplicate it — cite its ID in that dimension's comment (e.g. "…see ISS-004").
3. **Otherwise open one** in the Issue Log:

```markdown
### ISS-NNN: <Dimension> RAG — <short description>
- **Type:** Management action item · **RAG Dimension:** <Dimension> · **Severity:** <Red → Critical | Amber → High>
- **Raised:** <YYYY-MM-DD> (status-week{NN}) · **Owner:** <PM from Roster — initial assignee>
- **Status:** Open
- **Description:** <the RAG comment that triggered this>
- **Exit criteria:** dimension returns to 🟢 Green, or the position is formally accepted/downgraded with the rationale logged via `pm-decisions`
- **History:** <date> — Auto-opened by pm-statusreport from week {NN}: <Dimension> = <RAG>
```

4. **Do not auto-close.** A dimension back to Green with an item still open is not closed
   automatically — flag it as a candidate to close and let a person confirm.
5. **Do not re-open an item closed in the same period.** If one was just closed and the
   dimension is Amber on minor grounds, say so and let the user decide. Churn on the punch
   list trains people to ignore it.
6. The **owner is the initial assignee** where the real owner sits elsewhere — name them and
   let the PM triage.

**Output:** `03-Executing/Issue-Log.md` created/updated; the live punch list for the report.

---

## Step 6 — Accomplishments and next steps

- **Accomplishments** (up to 5) — tasks delivered within the period, **acceptance-trigger
  milestones reached**, anything newly `Accepted` in the Acceptance Log, and decisions
  concluded. Prefer acceptance evidence over task counts.
- **Next steps** (up to 5) — tasks with `Start` inside the next period, the next
  acceptance-trigger milestone, and any open action item due.

**Output:** two short lists.

---

## Step 7 — Delivery progress by work package

One row per **work package** (from the WBS codes / outline structure in the MS Project model;
where the PRD groups requirements into work packages, use that grouping):

- **Work package** · **# tasks** (non-summary rows only) · **Delivered** ·
  **% complete** (delivered ÷ total, equal weight — see the percent-complete rules) ·
  **Accepted** (`ACC-NNN` from the Acceptance Log) · **Next milestone** (date).

**Done ≠ Accepted.** Never infer acceptance from delivery status. If no acceptance records
exist yet, write **"Not yet requested"** rather than a count or a zero that reads as a failure.

Show the **overall % complete** as a headline before the table — this is the single figure that
feeds EV in Step 4. Compute it once; do not let the two sections disagree.

**Output:** the roadmap table and the overall percentage.

---

## Step 8 — Decisions, risks and changes

- **Recent decisions** — the last 3 from `03-Executing/Decision-Log.md` (appended
  chronologically, so read from the end), newest first: date, summary, who approved. Fewer
  than 3? Show what exists rather than padding.
- **Top open risks** — the top 3 from `04-Monitoring/Risk-Register.md` by risk score, then most
  recently raised: ID, one-sentence description, score, owner, mitigation status.
- **Open changes** — from `04-Monitoring/Change-Register.md`: ID, title, status, decision-due
  date. Flag any past its decision date.

Commercial content follows the Guardrails — ID plus "see commercials".

**Output:** three short register extracts.

---

## Step 9 — Build and save

Write **both** deliverables from the same derived figures:

**A. `04-Monitoring/Project-Performance-Report.md`** — the Markdown record for process 4.5,
overwritten each run, ending with `Version | Date | Author | Status`. Sections: header and
period · the eleven-dimension RAG table · schedule & effort performance · progress by work
package · accomplishments and next steps · open action items · decisions, risks and changes ·
data sources.

**B. `04-Monitoring/status-week{NN}.html`** — the circulated report, same content, laid out for
reading. Follow the HTML style `pm-monitoring` uses for `week{NN}.html` so the three reports
sit together: one self-contained file, inline CSS, RAG chips, plain tables. Sections in order:

1. Header — project name, **Week N of total**, period, report date, PM, target go-live.
2. **RAG summary** — the eleven dimensions with comments and any `ISS-NNN` references. The Sentiment row shows separate Team and Client comments.
3. **Management action items** — one row per *currently open* Issue Log entry, not just those
   opened this run, so it reads as a live punch list.
4. **Schedule & effort performance** — PV/AC/EV/SPI/CPI with the as-of date and basis note.
5. **Progress by work package** — headline % plus the table.
6. **Accomplishments** and **next steps**.
7. **Upcoming milestones and sessions** — acceptance-trigger milestones and the Team Events
   Calendar for the period ahead.
8. **Quality** — the RAG and headline figures **cited from** `quality-week{NN}.html`.
9. **Decisions · Risks · Changes.**
10. **Data sources appendix** — every file read with its last-modified timestamp, plus which
    figures were reused rather than recomputed.

**Re-running in the same period overwrites both files.**

**Output:** both deliverables saved.

---

## Step 10 — Log the run

- Confirm `pm-runcontroller` closed out `_process/pm-statusreport-run-log.md`.
- If scheduled by `pm-manageteam`, mark that occurrence run in
  `03-Executing/Team-Events-Calendar.md`.
- In the chat summary call out: the **headline RAG and what drove it**; **any action item
  opened this run and its owner**; whether effort figures were **recomputed or reused** (with
  the as-of date either way); where the **Quality RAG came from**; and **any overdue task that
  turned out to be mis-scheduled rather than genuinely late**.

---

## Completion checklist

- [ ] `pm-runcontroller` called; run-log written to `_process/pm-statusreport-run-log.md`
- [ ] MS Project model read — tasks, assignments, baseline; summary rows excluded from counts
- [ ] Reporting period taken from the Profile's **cadence**, not assumed weekly
- [ ] Engagement scored from cancellations and rebookings; Sentiment shown as one row with separate Team and Client comments, no names or quotes
- [ ] All eleven dimensions scored, **Scope and Requirements separately**; **Quality taken from `pm-qualityreport`**, not derived
- [ ] PV/AC/EV/SPI/CPI computed from baseline + `Actual Work`, or "not yet measurable" with the
      cause named and the reporting-gap/over-run distinction stated
- [ ] Overall % complete computed **group-level, equal weight**; no task-level percentage used
      or reported
- [ ] An Issue Log item open for every Amber/Red dimension; no duplicates, none auto-closed
- [ ] Done vs. Accepted kept distinct in the work-package table
- [ ] `04-Monitoring/Project-Performance-Report.md` and `status-week{NN}.html` written,
      overwriting the same period
- [ ] No client/supplier names, no commercial figures; effort in person-days
- [ ] Data Sources appendix lists every file read with timestamps

## Notes on judgement

- **A percentage nobody can defend is worse than no percentage.** Group-level, equal weight, or
  say it is not measured.
- **Done is not Accepted.** Only `pm-acceptance` closes a work package.
- **Scope and Requirements are different questions.** Agreed-and-unchanged is not the same as
  defined-well-enough-to-build. Score them apart, and name which one is driving a concern.
- **Grey is a real answer.** A dimension with no data is Grey — never Green to fill the row.
- **Every Amber and Red gets an owner**, or the report is just weather reporting.
- **One number, one place.** The overall % complete feeds EV; Quality comes from
  `pm-qualityreport`; earned value already produced by `pm-monitoring` is reused, not
  recomputed. Two skills publishing different figures for the same week destroys trust in both.
