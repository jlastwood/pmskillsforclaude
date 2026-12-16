---
name: "pm-monitoring"
description: "Run the Monitoring & Controlling Process Group — the key monitoring process. Each week it gathers information across every knowledge area and produces a point-in-time RAG status report (integration, change, scope, cost, schedule, quality, risks, resources, communications, procurement, stakeholder engagement) using earned value (PV/EV/AC → SV/CV/SPI/CPI) for scope, cost and schedule; the report is for the week ending Sunday, named weekNN.html, and re-running in the same week replaces it rather than creating a new one. It also runs the control processes: monitor & control work, integrated change control, validate/control scope, control schedule and cost, control quality, monitor risks, and control procurements. Produces deliverables in 04-Monitoring. Use when the user says 'monitor the project', 'run pm-monitoring', 'weekly monitoring report', 'project status', 'RAG report', 'variance analysis', or 'earned value'."
---

# PM — Monitoring & Controlling

The Monitoring & Controlling process group runs continuously alongside Executing. It does two
things:

- **A — The weekly monitoring report** (the key output): gather information across all
  knowledge areas and produce a **point-in-time RAG status report** with an **earned-value**
  view of scope, cost, and schedule.
- **B — The control processes**: measure actuals against the baselines, analyse variance, run
  integrated change control, validate/control scope, control schedule/cost/quality, monitor
  risks, and control procurements — each producing a Markdown deliverable.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), Forms 4.1–4.6. All
deliverables save to `04-Monitoring/`. Keep client/company names and commercial figures out of
shared reports — use role labels ("Client", "Supplier") and, for commercials, the record ID
plus "see commercials".

## Start — call `pm-runcontroller`

Driven by **`pm-runcontroller`**. Call it **before any step**. It **loads or creates the
run-log at `_process/pm-monitoring-run-log.md`, pre-seeded with every process below as
`Pending`, and updates each row to `Done` / `Skipped` / `Failed` with the output path and
timestamp as the run proceeds** — the run-log is written even if the run is abandoned part-way,
and it is the evidence `pm-maturityassessment` scores from. **A process executed without a
run-log row scores as "Manual" no matter how good its output is.**

Each process below is a controller step (`▶` start, `✓`/`⊘` finish). Input-sourcing tags: `[folder: <path>]` on the shared folder; `[connector]`
pullable from a read connector; `[simulate]` AI may generate a stand-in; `[required]` ask
before skipping. Default when missing and untagged: ask 30s, then skip.

## How to run

1. Confirm the **project name**; read the baselines from `02-Planning/` (scope, schedule,
   cost), the change register (`04-Monitoring/Change-Register.md`), the risk register
   (`04-Monitoring/Risk-Register.md`), and the executing logs — you measure against these.
2. Ask what's needed: the **weekly monitoring report** (Part A), or a specific **control
   process** (Part B — variance/earned-value, change decision, scope validation, risk audit,
   procurement). Announce each step.
3. For each: gather actuals, compute against baseline, **show the draft and confirm/edit**,
   then save to `04-Monitoring/`.
4. Approved changes update the affected baseline and are logged back to the change register;
   rejected changes are recorded with rationale.

---

# PART A — Weekly Monitoring Report

Gather information across all areas and produce the week's point-in-time status.

**Output:** `04-Monitoring/week{NN}.html` — one report per week, named `week{NN}` (e.g.
`week07.html`), for **the week ending Sunday**. **Re-running within the same week replaces
that week's file — never a second report.**

## The eleven RAG dimensions
Score each — `rag-green` / `rag-amber` / `rag-red` / `rag-grey` (grey = not yet measurable) —
with a 1–2 sentence factual comment citing IDs:

1. **Integration** — PMP current and coherent; process groups joined up; open integration issues.
2. **Change** — change register: no open = Green; open/under-assessment = Amber; unmanaged baseline breach = Red.
3. **Scope** — delivery vs. scope baseline (WBS); scope creep, unaccepted deliverables (backed by EV below).
4. **Cost** — from **CPI**.
5. **Schedule** — from **SPI**; overdue tasks, milestone slippage.
6. **Quality** — tests planned/run, open defects (any Critical → Red; >3 open → Amber).
7. **Risks** — open risks by priority from the Risk Register; Critical/High rising = Amber/Red.
8. **Resources** — capacity vs. demand, key-person gaps (a plan assignee names the contracted team, not one person).
9. **Communications** — cadence met, meetings run with agendas/transcripts, sentiment, unanswered questions.
10. **Procurement** — supplier/contract status, deliveries due, procurement risks.
11. **Stakeholder engagement** — current vs. desired engagement from the engagement matrix; resistant/slipping stakeholders.

If the user supplies explicit RAG overrides, use them.

## A1 — Gather data across all areas (read in parallel)
Resolve paths from the directory map; note each file's last-modified time for the appendix.

| Area | Source |
|------|--------|
| **Integration** | `02-Planning/Project-Management-Plan.md`; run-logs in `_process/` |
| **Change** | `04-Monitoring/Change-Register.md` |
| **Scope** | `02-Planning/WBS.md`, `WBS-Dictionary.md`, `Project-Scope-Statement.md`; PRD + traceability |
| **Schedule** | `02-Planning/Project-Schedule.md` / `_gantt/`; activity & milestone lists; task status |
| **Cost / effort** | `02-Planning/Cost-Baseline.md` / effort baseline (BAC, PV curve); timesheets (AC) |
| **Quality** | Quality plan, test/UAT results, defect list (or connector) |
| **Risks** | `04-Monitoring/Risk-Register.md` and latest `Risk-Report-*` |
| **Resources** | `02-Planning/Resource-Management-Plan.md`, RACI/roles |
| **Communications** | `02-Planning/Communications-Management-Plan.md`; transcripts in `03-Executing/Meetings/` |
| **Procurement** | `02-Planning/Procurement-Management-Plan.md`; contracts/SOWs (via `pm-redact`) |
| **Stakeholder** | `01-Initiating/Stakeholder-Register.md`, `02-Planning/Stakeholder-Engagement-Assessment-Matrix.md` |
| **Decisions** | `03-Executing/Decision-Log.md` |
| **Acceptance** | `03-Executing/Acceptance-Log.md` (the Accepted column) |

If baselines don't exist yet, report the affected dimensions as **grey — not yet measurable**
rather than inventing figures.

## A2 — Week metadata (week ending Sunday)
The reporting week **runs Monday to Sunday, ending on the Sunday**. Find the Sunday that ends
the current week; the period is that Monday–Sunday (e.g. "13 – 19 July 2026, week ending Sun
19 July"). Derive the **zero-padded week number `{NN}`** from the schedule baseline start to
the current week, plus total weeks to target end, go-live date, and the "Week N of total"
badge. `{NN}` names the file (A6), so the same calendar week always resolves to the same
`week{NN}.html`.

## A3 — Percent complete (read before any progress figure)
- A **single task is 0% (until delivered) or 100%** — never partial; treat any intermediate
  value as indicative only, never reported or calculated from.
- **Group % = tasks delivered ÷ total tasks × 100**, equal weight per task — never weighted.
  This is the only valid percentage, and it feeds earned value.

## A4 — Earned value (scope, cost, schedule)
Compute EVM at **group level** from the A3 group %. Effort is in **person-days**.
- **BAC** — effort at completion (cost/effort baseline). **PV** — cumulative planned effort to
  today. **EV** — `overall group % × BAC` (never sum task %). **AC** — actual effort logged
  (timesheets + supplier effort; note gaps, don't treat missing as zero).
- **SV = EV − PV**, **SPI = EV ÷ PV**. **CV = EV − AC**, **CPI = EV ÷ AC**. Forecast **EAC =
  BAC ÷ CPI**.
- RAG from indices: 🟢 ≥ 0.95 · 🟡 0.85–0.95 · 🔴 < 0.85 or no baseline. Schedule ← SPI (plus
  overdue-task check), Cost ← CPI, Scope ← EV vs. plan + scope-creep signals.
- If it can't be measured, say **"not yet measurable"** and name the cause; distinguish a
  reporting gap from real over/under-run.

## A5 — Score the dimensions, action items, supporting sections
- Score all eleven dimensions (RAG + comment, IDs). For any overdue task, check genuinely late
  vs. mis-scheduled before calling Schedule red.
- For every Amber/Red dimension, ensure a live **action item** owns the fix (owner + pointer
  back to this report); list all open items as a punch list; don't auto-close a recovered
  dimension whose issue is still open.
- Assemble **accomplishments** and **next steps**, **product roadmap** by category (group % +
  Accepted column from the acceptance log — "Done" ≠ "Accepted"), **recent decisions** (last 3),
  and **top open risks**.

## A6 — Build and save
Fill the template below, build the Data Sources appendix (one row per file read + last-modified
time), and save to `04-Monitoring/week{NN}.html`. **If `week{NN}.html` already exists, overwrite
it.** Present it; in your summary call out the RAG headline, SPI/CPI (or why not measurable),
any new action items and owners, and any overdue task that was mis-scheduled rather than late.

### Report template (HTML)
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{PROJECT_TITLE}} — Monitoring Report {{WEEK_OF_TOTAL}}</title>
<style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{font-family:Arial,sans-serif;font-size:12px;background:#f0f2f5;color:#1a1a2e}
  .page{width:980px;margin:24px auto;background:#fff;border-radius:6px;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.1)}
  .header{background:#1a3a6b;color:#fff;padding:20px 28px 16px}
  .header-top{display:flex;justify-content:space-between;align-items:flex-start}
  .header h1{font-size:20px;font-weight:700}
  .header h2{font-size:12px;font-weight:400;opacity:.8;margin-top:3px}
  .week-badge{background:#e67e22;color:#fff;font-size:13px;font-weight:700;padding:5px 14px;border-radius:4px;white-space:nowrap}
  .header-meta{display:flex;gap:28px;margin-top:14px;border-top:1px solid rgba(255,255,255,.2);padding-top:12px;flex-wrap:wrap}
  .meta-item{font-size:10.5px;opacity:.85}
  .meta-item strong{display:block;font-size:9px;text-transform:uppercase;letter-spacing:.8px;opacity:.65;margin-bottom:2px}
  .section{padding:18px 28px}
  .section+.section{border-top:1px solid #e8eaf0}
  .section-title{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.8px;color:#1a3a6b;margin-bottom:14px}
  .rag-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
  .rag-card{border-radius:5px;padding:12px 14px;border:1px solid #e0e4ed}
  .rag-label{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.6px;color:#555;margin-bottom:6px}
  .rag-status{font-size:14px;font-weight:700;margin-bottom:5px}
  .rag-comment{font-size:10px;color:#666;line-height:1.4}
  .rag-green{border-left:4px solid #27ae60;background:#f0faf4}.rag-green .rag-status{color:#1e8449}
  .rag-amber{border-left:4px solid #e67e22;background:#fffaf3}.rag-amber .rag-status{color:#b9541a}
  .rag-red{border-left:4px solid #c0392b;background:#fdf3f2}.rag-red .rag-status{color:#a93226}
  .rag-grey{border-left:4px solid #aaa;background:#f8f8f8}.rag-grey .rag-status{color:#777}
  .stat-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:12px}
  .stat-card{border-radius:5px;padding:12px 14px;border:1px solid #e0e4ed;background:#f8f9fc}
  .stat-label{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.6px;color:#555;margin-bottom:6px}
  .stat-value{font-size:17px;font-weight:700;color:#1a3a6b;margin-bottom:3px}
  .stat-sub{font-size:10px;color:#777}
  .asof-note{font-size:10px;color:#999;font-style:italic;margin-top:8px}
  table{width:100%;border-collapse:collapse}
  th{background:#1a3a6b;color:#fff;text-align:left;padding:8px 12px;font-size:10.5px;font-weight:600;text-transform:uppercase;letter-spacing:.5px}
  td{padding:9px 12px;border-bottom:1px solid #e8eaf0;font-size:11.5px;vertical-align:top}
  tr:nth-child(even) td{background:#f8f9fc}
  .source-list{list-style:none}
  .source-list li{display:flex;justify-content:space-between;padding:5px 0;font-size:10px;color:#888;border-bottom:1px dashed #e0e4ed}
  .src-name{font-family:'Courier New',monospace}
  .footer{background:#f8f9fc;padding:10px 28px;display:flex;justify-content:space-between;font-size:9.5px;color:#999;border-top:1px solid #e8eaf0}
</style>
</head>
<body>
<div class="page">
  <div class="header">
    <div class="header-top">
      <div><h1>{{PROJECT_TITLE}}</h1><h2>Weekly Monitoring Report &nbsp;·&nbsp; Internal</h2></div>
      <div class="week-badge">{{WEEK_OF_TOTAL}}</div>
    </div>
    <div class="header-meta">
      <div class="meta-item"><strong>Reporting Period</strong>{{REPORTING_PERIOD}}</div>
      <div class="meta-item"><strong>Report Date</strong>{{REPORT_DATE}}</div>
      <div class="meta-item"><strong>Project Manager</strong>{{PM_NAME}}</div>
      <div class="meta-item"><strong>Target Go-Live</strong>{{TARGET_GO_LIVE}}</div>
      <div class="meta-item"><strong>Overall</strong>{{OVERALL_RAG}}</div>
    </div>
  </div>

  <div class="section">
    <div class="section-title">Project Health — RAG by Knowledge Area</div>
    <div class="rag-grid">
      <div class="rag-card {{RAG_INTEGRATION_CLASS}}"><div class="rag-label">Integration</div><div class="rag-status">{{RAG_INTEGRATION_STATUS}}</div><div class="rag-comment">{{RAG_INTEGRATION_COMMENT}}</div></div>
      <div class="rag-card {{RAG_CHANGE_CLASS}}"><div class="rag-label">Change</div><div class="rag-status">{{RAG_CHANGE_STATUS}}</div><div class="rag-comment">{{RAG_CHANGE_COMMENT}}</div></div>
      <div class="rag-card {{RAG_SCOPE_CLASS}}"><div class="rag-label">Scope</div><div class="rag-status">{{RAG_SCOPE_STATUS}}</div><div class="rag-comment">{{RAG_SCOPE_COMMENT}}</div></div>
      <div class="rag-card {{RAG_COST_CLASS}}"><div class="rag-label">Cost</div><div class="rag-status">{{RAG_COST_STATUS}}</div><div class="rag-comment">{{RAG_COST_COMMENT}}</div></div>
      <div class="rag-card {{RAG_SCHEDULE_CLASS}}"><div class="rag-label">Schedule</div><div class="rag-status">{{RAG_SCHEDULE_STATUS}}</div><div class="rag-comment">{{RAG_SCHEDULE_COMMENT}}</div></div>
      <div class="rag-card {{RAG_QUALITY_CLASS}}"><div class="rag-label">Quality</div><div class="rag-status">{{RAG_QUALITY_STATUS}}</div><div class="rag-comment">{{RAG_QUALITY_COMMENT}}</div></div>
      <div class="rag-card {{RAG_RISK_CLASS}}"><div class="rag-label">Risks</div><div class="rag-status">{{RAG_RISK_STATUS}}</div><div class="rag-comment">{{RAG_RISK_COMMENT}}</div></div>
      <div class="rag-card {{RAG_RESOURCES_CLASS}}"><div class="rag-label">Resources</div><div class="rag-status">{{RAG_RESOURCES_STATUS}}</div><div class="rag-comment">{{RAG_RESOURCES_COMMENT}}</div></div>
      <div class="rag-card {{RAG_COMMS_CLASS}}"><div class="rag-label">Communications</div><div class="rag-status">{{RAG_COMMS_STATUS}}</div><div class="rag-comment">{{RAG_COMMS_COMMENT}}</div></div>
      <div class="rag-card {{RAG_PROCUREMENT_CLASS}}"><div class="rag-label">Procurement</div><div class="rag-status">{{RAG_PROCUREMENT_STATUS}}</div><div class="rag-comment">{{RAG_PROCUREMENT_COMMENT}}</div></div>
      <div class="rag-card {{RAG_STAKEHOLDER_CLASS}}"><div class="rag-label">Stakeholder Engagement</div><div class="rag-status">{{RAG_STAKEHOLDER_STATUS}}</div><div class="rag-comment">{{RAG_STAKEHOLDER_COMMENT}}</div></div>
    </div>
  </div>

  <div class="section">
    <div class="section-title">Earned Value — Scope, Schedule &amp; Cost</div>
    <div class="stat-grid">
      <div class="stat-card"><div class="stat-label">PV</div><div class="stat-value">{{EVM_PV}}</div><div class="stat-sub">planned to date</div></div>
      <div class="stat-card"><div class="stat-label">EV</div><div class="stat-value">{{EVM_EV}}</div><div class="stat-sub">earned (% × BAC)</div></div>
      <div class="stat-card"><div class="stat-label">AC</div><div class="stat-value">{{EVM_AC}}</div><div class="stat-sub">actual logged</div></div>
      <div class="stat-card"><div class="stat-label">SPI</div><div class="stat-value">{{EVM_SPI}}</div><div class="stat-sub">EV ÷ PV · SV {{EVM_SV}}</div></div>
      <div class="stat-card"><div class="stat-label">CPI</div><div class="stat-value">{{EVM_CPI}}</div><div class="stat-sub">EV ÷ AC · CV {{EVM_CV}}</div></div>
      <div class="stat-card"><div class="stat-label">EAC</div><div class="stat-value">{{EVM_EAC}}</div><div class="stat-sub">BAC ÷ CPI</div></div>
    </div>
    <div class="asof-note">Effort in person-days. As of {{EVM_ASOF}}. {{EVM_BASIS_NOTE}}</div>
  </div>

  <div class="section">
    <div class="section-title">Management Action Items</div>
    <table><thead><tr><th style="width:80px">ID</th><th style="width:120px">Dimension</th><th>Issue</th><th style="width:120px">Owner</th><th style="width:90px">Priority</th><th style="width:90px">Status</th></tr></thead><tbody>{{ACTION_ITEMS_HTML}}</tbody></table>
  </div>

  <div class="section">
    <div class="section-title">Product Roadmap — {{ROADMAP_PCT}}% complete ({{ROADMAP_DONE}} of {{ROADMAP_TOTAL}} features)</div>
    <table><thead><tr><th>Category</th><th style="width:70px">Reqs</th><th>Summary</th><th style="width:130px">Progress</th><th style="width:150px">Accepted</th></tr></thead><tbody>{{ROADMAP_HTML}}</tbody></table>
  </div>

  <div class="section">
    <div class="section-title">Recent Decisions</div>
    <table><thead><tr><th style="width:90px">ID</th><th>Decision</th><th style="width:150px">Owner / Date</th></tr></thead><tbody>{{DECISIONS_HTML}}</tbody></table>
  </div>

  <div class="section">
    <div class="section-title">Top Open Risks</div>
    <table><thead><tr><th style="width:80px">ID</th><th>Description</th><th style="width:90px">Priority</th><th>Owner / Mitigation</th></tr></thead><tbody>{{RISKS_HTML}}</tbody></table>
  </div>

  <div class="section appendix">
    <div class="section-title">Appendix — Data Sources</div>
    <ul class="source-list">{{DATA_SOURCES_HTML}}</ul>
  </div>

  <div class="footer">
    <div>{{PROJECT_TITLE}} · Monitoring Report {{FOOTER_WEEK}} · {{FOOTER_DATE}} · Internal</div>
    <div>Generated by pm-monitoring</div>
  </div>
</div>
</body>
</html>
```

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

---

# PART B — Control processes

Run these as needed; each produces a Markdown deliverable in `04-Monitoring/`. They share the
earned-value method defined in A4.

## Integration
### Monitor and Control Project Work — Form 4.1
- **Inputs:** PMP `[folder: 02-Planning/Project-Management-Plan.md] [required]`; work performance data `[folder: 03-Executing/] [connector] [simulate]`; forecasts `[folder: 02-Planning/] [simulate]`.
- **Steps:** Compare actuals to plan across all knowledge areas; summarise status and RAG health; recommend actions. (This underlies Part A.)
- **Output:** `Project-Performance-Report.md`.
### Perform Integrated Change Control — Form 4.1
- **Inputs:** PMP; change requests `[folder: 04-Monitoring/Change-Register.md] [required]`; performance report `[simulate]`.
- **Steps:** Assess each change's impact on scope/schedule/cost/quality/risk; take to the CCB; approve/defer/reject; update baselines and the change register on approval. Run via `pm-changecontrol`.
- **Output:** decisions recorded in `Project-Performance-Report.md` and the change register.

## Scope
### Validate Scope · Control Scope — Form 4.6
- **Inputs:** Scope baseline `[folder: 02-Planning/] [required]`; traceability matrix; verified deliverables `[folder: 03-Executing/] [simulate]`.
- **Steps:** Obtain formal acceptance of completed deliverables (via `pm-acceptance`); detect and control scope creep against the baseline.
- **Output:** `Formal-Acceptance.md`.

## Schedule & Cost
### Control Schedule · Control Costs — Forms 4.2, 4.3
- **Inputs:** Schedule and cost baselines `[folder: 02-Planning/] [required]`; work performance data; timesheets/actuals `[folder: 03-Executing/] [connector] [simulate]`.
- **Steps:** Measure variance; compute **earned value** per A4 (CV, SV, CPI, SPI, EAC); explain drivers; recommend corrective action. For cost in money against the cost goals, **call `pm-costreport`**.
- **Outputs:** `Variance-Analysis.md`, `Earned-Value-Status.md`, `Cost-Report.md` (from `pm-costreport`).

## Quality
### Control Quality
- **Inputs:** Quality metrics `[folder: 02-Planning/Quality-Metrics.md] [required]`; deliverables; test/inspection results `[folder: 03-Executing/] [connector] [simulate]`.
- **Steps:** Inspect deliverables against metrics; record defects and rework; confirm correctness before validation.
- **Output:** quality-control record (folded into `Variance-Analysis.md`).

## Resource · Communications · Stakeholder
### Control Resources · Monitor Communications · Monitor Stakeholder Engagement
- **Inputs:** Resource/communications/stakeholder plans `[folder: 02-Planning/] [required]`; work performance data.
- **Steps:** Confirm resources match plan; confirm communications land; reassess stakeholder engagement (current vs. desired) and adjust.
- **Output:** findings folded into `Project-Performance-Report.md`.

## Risk
### Monitor Risks — Form 4.4
- **Inputs:** Risk Register `[folder: 04-Monitoring/Risk-Register.md] [required]`; latest risk report; work performance data.
- **Steps:** Audit existing risks and response effectiveness; list any potential issues. Do not identify or flag new risks and do not edit the register: `pm-riskmanagement` does that in its top-down review.
- **Output:** `Risk-Audit.md`, listing any potential issues.

## Procurement
### Control Procurements — Form 4.5
- **Inputs:** Agreements `[folder: 03-Executing/] [connector] [required]`; procurement plan `[folder: 02-Planning/Procurement-Management-Plan.md]`; contractor performance data.
- **Steps:** Track seller performance against the contract; manage claims and changes; record contractor status.
- **Output:** `Contractor-Status-Report.md`.

---

## Completion checklist

- [ ] `pm-runcontroller` called at start; `_process/pm-monitoring-run-log.md` written with a row per process
- [ ] Weekly monitoring report produced/replaced as `04-Monitoring/week{NN}.html` (week ending Sunday)
- [ ] Eleven RAG dimensions scored; every Amber/Red owns a live action item
- [ ] Earned value computed (CV, SV, CPI, SPI, EAC) from group-level % only
- [ ] Change requests decided and baselines/register updated (via `pm-changecontrol`)
- [ ] Completed deliverables formally accepted (Validate Scope, via `pm-acceptance`)
- [ ] Risk audit performed; potential issues listed; no risks added
- [ ] Corrective/preventive actions recommended with owners

## Notes on judgement
- **One report per week, replaced in place.** The week (ending Sunday) has a single `week{NN}.html`.
- **Earned value only from group-level %.** Never sum individual task percentages.
- **Grey is honest.** No baseline = *not yet measurable*, not green.
- **No client names, no commercial figures** — role labels and IDs + "see commercials".
