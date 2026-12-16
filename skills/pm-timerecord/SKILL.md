---
name: "pm-timerecord"
description: "Import timesheet records from CSV or Excel into the project's Timesheet Register, de-duplicated and classified. Looks each person up in the Team Roster to attach their role, tier and rate class, then classifies every record into exactly one of three buckets: delivery work (attributed to a work package or requirement category), management work (attributed to a project phase — pre-sales, initiation, planning, execution, monitoring or closure), or overhead (not project work). Delivery and management hours roll into Actual Work in the pm-msproject assignments model and become ACWP, the actual cost of work performed; overheads are held separately and surface only in the detailed cost report, so they never distort CPI. Produces the Timesheet Register in 03-Executing. Runs under pm-runcontroller."
---

# PM — Time Record (pm-timerecord)

Imports timesheets and turns them into the project's **actual cost of work performed (ACWP)**.

Takes CSV or Excel exports from whatever system the team records time in, maps them to one
schema, checks for duplicates, attaches each person's **role and rate class** from the Roster,
and classifies every line so the hours land in the right place.

**Outputs:**
- `03-Executing/Timesheet-Register.csv` — **owned by this skill.** The cumulative, append-only
  record of every imported time line.
- `03-Executing/Timesheet-Import-Log.md` — what was imported, from where, what was rejected and why.
- Updates **`Actual Work`** in `02-Planning/MSProject-Assignments.csv` — the ACWP that
  `pm-statusreport` and `pm-costreport` read.

## The three-way classification — the point of this skill

**Every record lands in exactly one bucket. Nothing is left unclassified, and nothing is in two.**

| Bucket | Who | Attributed to | In ACWP? |
|---|---|---|---|
| **Delivery** | A **team member role** — developer, consultant, analyst, designer, QA, trainer, technical lead doing build work | A **work package** (WP-2A…) or **requirement category** | **Yes** |
| **Management** | A **management role** — Project Manager, Account Manager, Team Lead, programme/delivery management | A **project phase**: pre-sales · initiation · planning · execution · monitoring · closure | **Yes** |
| **Overhead** | Anyone, on work that is **not this project's scope** — internal admin, general training, company meetings, bench/idle time, unrelated support | An **overhead category** | **No** |

> **Overheads must never enter ACWP.** ACWP is the cost of *work performed on the project's
> scope*. Folding overheads in inflates AC, depresses CPI, and makes a well-run project look
> over-spent — the error is invisible because the total still reconciles to the invoice. Overheads
> are real cost and are reported, but **in the detailed cost report, separately, never in the index.**

**Pre-sales is a special case.** Effort spent before the Charter exists is usually borne by a
business-development budget rather than the project baseline. Record the phase as `pre-sales`,
and **ask once whether pre-sales cost is inside or outside this project's baseline**; record the
answer in the Cost Management Plan and apply it consistently. If it is outside, it is reported
like an overhead — visible, but not in ACWP or CPI.

## Show your work

Narrate each step, e.g. `▶ Step 4 — Duplicate check`, and confirm what changed, e.g.
`✓ Step 6 — 142 rows appended · 8 duplicates skipped · 3 rejected (unknown person)`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It **loads or creates the run-log at
`_process/pm-timerecord-run-log.md`, pre-seeded with every step below as `Pending`, and updates
each row to `Done` / `Skipped` / `Failed` with the output path and timestamp as the run
proceeds** — written even if the run is abandoned part-way, and the evidence
`pm-maturityassessment` scores from. **A process executed without a run-log row scores as
"Manual" no matter how good its output is.** It also decides the run mode.

**The steps the controller drives:** Step 1 Read the reference data · Step 2 Ingest the file ·
Step 3 Map to the schema · Step 4 Duplicate check · Step 5 Classify and attribute ·
Step 6 Append to the register · Step 7 Update Actual Work (ACWP) · Step 8 Hand off cost ·
Step 9 Log the run.

---

## Step 1 — Read the reference data

**Inputs**
- `03-Executing/Team-Roster.md` — **role, tier and rate class per person** `[folder: 03-Executing/Team-Roster.md] [required]`
- `03-Executing/Timesheet-Register.csv` — the existing register, for de-duplication `[folder: 03-Executing/Timesheet-Register.csv]`
- `02-Planning/WBS.md` — valid work-package references `[folder: 02-Planning/WBS.md] [required]`
- `02-Planning/Product-Requirements-Document.md` — valid requirement categories `[folder: 02-Planning/Product-Requirements-Document.md]`
- `02-Planning/MSProject-Assignments.csv`, `MSProject-Tasks.csv` `[folder: 02-Planning/MSProject-Assignments.csv]`
- `02-Planning/Cost-Management-Plan.md` — rate card, and the pre-sales treatment `[folder: 02-Planning/Cost-Management-Plan.md] [simulate]`

Build three lookups before touching the import: **person → role, tier, rate class**;
**valid work-package / requirement-category codes**; **valid phase names**. A record that cannot
resolve against these is rejected in Step 5, not guessed.

**Output:** lookups built (no file written).

---

## Step 2 — Ingest the file

Accept **CSV, TSV, `.xlsx`/`.xls`**, or a pasted table. For Excel, read the **`xlsx` skill** —
do not assume the first sheet or that row 1 is the header; find the header row and say which
sheet was read.

1. Report what arrived: file name, sheet, row count, column headers, date range.
2. **Never modify the source file.** It is evidence.
3. If several files are supplied, process them **one at a time** with separate import batches, so
   a failure in one does not contaminate the others.

**Output:** raw rows loaded, with an import batch ID (`IMP-YYYYMMDD-nn`).

---

## Step 3 — Map to the schema

Timesheet exports differ every time. Map the source columns onto the canonical schema, **show the
mapping, and have the user confirm it before any data is written**:

| Field | Required | Notes |
|---|---|---|
| `Date` | **Yes** | Normalise to `YYYY-MM-DD`. **Watch DD/MM vs MM/DD** — infer from the range and state the assumption; a wrong guess silently moves cost between periods |
| `Person` | **Yes** | Resolve to the Roster's `First L.` convention |
| `Hours` | **Yes** | Decimal hours. Convert `1:30` → `1.5`; reject negatives unless it is an explicit correction (see below) |
| `Description` | **Yes** | The narrative — the main evidence for classification |
| `Work reference` | No | Task/ticket/WP code where the source has one |
| `Billable` | No | If the source distinguishes it, keep it |
| `Approved` | No | Whether the line was approved by a manager |

**Corrections and negative hours.** A negative line reversing an earlier entry is legitimate —
keep it, link it to the record it reverses, and let the arithmetic work. **Never delete a
previously imported record**; the register is append-only so cost history stays auditable.

**Output:** normalised rows, mapping confirmed.

---

## Step 4 — Duplicate check

Re-importing the same export is the normal failure mode, and double-counted hours corrupt ACWP.

1. Compute a **duplicate key** per row: `Person | Date | Hours | Work reference | normalised Description`.
2. Compare against the existing register. An exact key match already present is a **duplicate** —
   skip it, count it, and report the count.
3. **A near-match is not a duplicate** — same person, same date, same hours, *different*
   description is two real pieces of work. Do not merge them.
4. Flag but do **not** auto-skip: the same person with **more than 24 hours on one date**, or the
   same batch imported twice under a different filename. Show these to the user and let them decide.
5. Record the source file and row number against every accepted line, so any figure can be traced
   back to its origin.

**Output:** rows split into accept / duplicate-skip / flag-for-review.

---

## Step 5 — Classify and attribute

For each accepted row, resolve the person in the Roster, take their **Role** and **Team tier**,
then classify:

1. **Is this project work at all?** If the description is internal admin, general training,
   company meetings, bench time, or work for another project — classify **Overhead**, assign an
   overhead category, and stop. It gets no work-package or phase reference.
2. **Is the person in a team-member role?** (developer, consultant, analyst, designer, QA,
   trainer, technical lead doing build work) — classify **Delivery** and attribute to a
   **work package** (`WP-2A`…) or, where the source is requirement-level, a **requirement
   category**. Validate the code against the WBS/PRD; **an invalid code is a rejection, not a
   guess**.
3. **Is the person in a management role?** (Project Manager, Account Manager, Team Lead,
   delivery/programme management) — classify **Management** and attribute to a **phase**:
   `pre-sales` · `initiation` · `planning` · `execution` · `monitoring` · `closure`.
   Infer the phase from the record date against the schedule, then check it against the
   description — a date in the execution window with a description about close-out is a
   closure line, and the description wins.
4. **A person can produce all three kinds of line.** Classify per record, never per person. A
   Technical Lead configuring a module is Delivery; the same person running a governance meeting
   is Management; the same person at a company all-hands is Overhead.
5. Attach the **rate class** from the Cost Management Plan card (Senior & managerial /
   Intermediate) so cost can be derived without re-deriving it downstream.
6. **Client-tier people cost the project nothing.** Record their hours — the client's effort is
   worth tracking for commitment and scheduling — but mark them **zero-cost**, consistent with
   `pm-costreport`. Their hours never enter ACWP.

**Ambiguity is asked about, not assumed.** Where a batch has many unclassifiable descriptions,
show a sample and ask for the rule once, then apply it consistently and record the rule in the
import log.

**Output:** every row classified, attributed and rate-classed; rejects listed with reasons.

---

## Step 6 — Append to the register

Append to `03-Executing/Timesheet-Register.csv` — **append-only, never rewritten**:

```
TR ID,Date,Person,Role,Tier,Class,Attribution,Hours,Rate class,Zero cost,Description,Billable,Source file,Source row,Import batch,Duplicate key
```

- `Class` = `Delivery` | `Management` | `Overhead`
- `Attribution` = the work package / requirement category (Delivery) · the phase (Management) ·
  the overhead category (Overhead)
- `Zero cost` = `Yes` for Client-tier rows, and for pre-sales where the Cost Management Plan
  places it outside the baseline

Write `03-Executing/Timesheet-Import-Log.md` alongside: batch ID, source file, sheet, rows read /
accepted / duplicate / rejected, the column mapping used, the date-format assumption, any rule the
user gave for ambiguous descriptions, and every rejected row with its reason.

**Output:** register appended; import log written.

---

## Step 7 — Update Actual Work (ACWP)

Roll the accepted **Delivery** and **Management** hours (excluding zero-cost rows) into the
`pm-msproject` model:

- Sum hours per **assignment** — resource × task/work package — and write to **`Actual Work`** in
  `02-Planning/MSProject-Assignments.csv`. Recompute `Remaining Work` where the model carries it.
- **ACWP = Σ (hours × rate for the rate class)** across Delivery and Management, per work package
  and in total. This is the **AC** that `pm-statusreport` reads and the actual side of
  `pm-costreport`'s planned-vs-actual.
- **Management hours have no work package.** Report them as a **project-level ACWP line by phase**,
  and say whether they are being spread across work packages or held separately — the two give
  different CPI figures per package and the choice must be stated, not implicit.
- **State the coverage.** Name any Active Roster member with **no time recorded** in the period.
  Missing timesheets understate AC and flatter CPI; that is a **reporting gap, not efficiency**,
  and `pm-statusreport` must say so rather than reporting a good number.

**Output:** `Actual Work` updated; ACWP by work package, by phase, and in total.

---

## Step 8 — Hand off cost

- Give **`pm-costreport`** the ACWP figures for planned-vs-actual and the cost baseline.
- Give it the **overhead total, separately and clearly labelled**, for the **detailed cost report**
  — with the overhead categories and hours behind it. **Overheads appear in the detail, never in
  ACWP, CPI or the circulated status report.**
- Where pre-sales sits outside the baseline, hand it over the same way — visible in the detail,
  excluded from the indices.
- Flag to `pm-statusreport`: the coverage gap (who did not record), and whether management effort
  is spread or held separately.

**Output:** cost aggregates handed off with their treatment stated.

---

## Step 9 — Log the run

- Confirm `pm-runcontroller` closed out `_process/pm-timerecord-run-log.md`.
- In the chat summary: rows accepted / duplicates skipped / rejected with reasons; the
  **Delivery / Management / Overhead split** in hours; **ACWP this batch and cumulative**;
  the **overhead total, stated separately**; and **anyone with no time recorded**.

---

## Completion checklist

- [ ] `pm-runcontroller` called; run-log written to `_process/pm-timerecord-run-log.md`
- [ ] Source file read without modification; sheet and header row named; import batch ID assigned
- [ ] Column mapping **shown and confirmed** before any write; **date format assumption stated**
- [ ] Duplicate key computed and checked against the register; duplicates **skipped and counted**, near-matches **not** merged; >24h/day flagged for review
- [ ] Every row resolved against the Roster for role, tier and rate class; unresolved people **rejected, not guessed**
- [ ] Every row classified **Delivery / Management / Overhead** — exactly one, none left unclassified
- [ ] Delivery rows carry a **valid** work package or requirement category (validated against WBS/PRD)
- [ ] Management rows carry a **phase** (pre-sales / initiation / planning / execution / monitoring / closure), checked against the description not just the date
- [ ] Client-tier rows recorded but marked **zero cost**; pre-sales treated per the Cost Management Plan
- [ ] Register **appended, never rewritten**; corrections kept as reversing lines
- [ ] Import log written with mapping, assumptions, rules applied, and every rejection with its reason
- [ ] `Actual Work` updated in `MSProject-Assignments.csv`; **ACWP reported by work package, by phase, and in total**
- [ ] **Overheads excluded from ACWP** and handed to `pm-costreport` for the detailed cost report
- [ ] **Coverage gap named** — Active Roster members with no time recorded this period

## Notes on judgement

- **Overheads are real cost but not project performance.** Keeping them out of ACWP is what makes
  CPI mean anything. Report them in the detail so nothing is hidden.
- **Classify per record, not per person.** The same person produces delivery, management and
  overhead lines in the same week.
- **A missing timesheet is a reporting gap, not efficiency.** Say who has not recorded; an
  understated AC produces a flattering CPI that nobody should act on.
- **Never guess a work package.** An invalid code is a rejection with a reason — a guessed one
  quietly attributes cost to the wrong package and is almost impossible to find later.
- **The register is append-only.** Corrections are reversing lines. Deleting history destroys the
  audit trail that makes the cost position defensible.
- **Date formats move money between periods.** State the assumption every import.
