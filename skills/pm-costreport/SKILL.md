---
name: "pm-costreport"
description: "Report project cost performance in monitoring and control: measure actual cost from timesheets, salary allocation and invoices, compute PV, EV, AC, CPI, SPI, variances and forecast at completion, and track them against the cost goals, constraints and baseline set by pm-costplan. Use when the user says 'cost report', 'CPI', 'SPI', 'earned value cost', 'planned vs actual cost', 'are we on budget', 'forecast cost', 'control costs', 'run pm-costreport', or when pm-monitoring reaches Cost."
---

# PM Cost Report

Tracks **actual cost against the cost goal and baseline** and says whether the project will land
within it. Owns **PMBOK 7.4 Control Costs**. Run on the reporting cadence in the Cost Management
Plan, or from `pm-monitoring`.

**Cost figures are internal only.** Never copy them into client-facing documents.

## Inputs
- `02-Planning/Cost-Management-Plan.md` — goals, constraints, tolerances, cadence `[required]`
- `02-Planning/Cost-Baseline.md` — BAC and PV by period `[required]`
- `03-Executing/Timesheet-Register.csv` — owned by `pm-timerecord` `[folder]`
- Roster, invoices, committed costs from `pm-procurement` `[folder]`
- Task delivery status for percent complete `[folder] [connector]`
- Earlier cost reports, for the trend `[folder]`

If there is no plan or baseline, stop and point to `pm-costplan`. Run `pm-timerecord` first if
the register is stale. Never estimate or simulate actuals.

## Step 1 — Actual cost (AC)
- **Hourly:** rate × timesheet hours (**delivery** and **management** classes only).
- **Employee:** monthly salary × allocation factor for each month actually worked.
- **Non-labour:** invoiced charge; if not invoiced, the planned figure marked *accrued*.
- **Client resources and client-borne items:** excluded.
- **Overhead** hours: a separate line, never in AC.

Name any missing timesheets or invoices. Missing is not zero.

## Step 2 — Earned value and indices
- **PV:** cumulative planned cost to the period end, from the baseline.
- **EV:** overall group % complete × BAC, where group % = tasks delivered ÷ total tasks.
  Never add up task percentages.
- **CV** = EV − AC · **SV** = EV − PV
- **CPI** = EV ÷ AC · **SPI** = EV ÷ PV

If AC, PV or the baseline is missing or zero, report **"not yet measurable"** and why.
Say whether it is a reporting gap or a real over-run.

## Step 3 — Track to the goal
- **EAC** = BAC ÷ CPI · **ETC** = EAC − AC · **VAC** = BAC − EAC
- Compare **AC to date** and **EAC** with the cost target or ceiling, funding by period and
  remaining reserve. Include committed costs not yet spent.
- Rate each goal and constraint, CPI and SPI against the plan's tolerances
  (default 🟢 ≥ 0.95 · 🟡 0.85 to under 0.95 · 🔴 < 0.85).
- Show the trend across periods and explain the drivers of any variance.

## Step 4 — Act
Recommend corrective actions for Amber and Red; the user decides. Raise concerns as
potential issues; route baseline or funding changes to `pm-changecontrol`, decisions to
`pm-decisions`. A forecast breach of a hard ceiling is escalated to the approver named in the plan.

## Output
Show the draft and wait for confirmation. Save `04-Monitoring/Cost-Report.md` (keep earlier rows
of the trend table).

```markdown
# Cost Report — <Project Name>   (INTERNAL — do not share externally)
**As of:** <date>  ·  **Period:** <period>  ·  **Data gaps:** <list or none>

## Summary
<Within goal / At risk / Breached, in one or two sentences>

## Cost goals and constraints
| ID | Goal / constraint | Limit | Actual to date | Forecast (EAC) | RAG |
|----|-------------------|-------|----------------|----------------|-----|

## Performance trend
| Period | PV | EV | AC | CV | SV | CPI | SPI | EAC |
|--------|----|----|----|----|----|-----|-----|-----|

## Planned vs actual by resource and non-labour item
| Item | Planned | Actual | Variance | Notes |
|------|---------|--------|----------|-------|

## Overhead (not in AC)
## Variance drivers and recommended actions

*Version | Date | Author | Status*
```

**Cost basis.** This report is in money. `pm-statusreport`, which is circulated, reports effort
in person-days, so its CPI and SPI can differ. State the basis and do not mix the two.

---

## Run log

Every run appends a row to **`_process/pm-costreport-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-costreport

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

`pm-maturityassessment` scores **7.4 Control Costs** from these rows — a run with no row counts as manual work, however good its output.
