---
name: "pm-maturityassessment"
description: "Run a PMBOK 6 process-maturity assessment across the project folder — score all 5 process groups, 10 knowledge areas and 49 processes on evidence of whether each process is undefined, manually performed, or run by a skill (with execution counts, latest key document, and record counts), then produce a Markdown maturity report. Use when the user says 'maturity assessment', 'process maturity', 'assess maturity', 'how mature is this project', 'PMBOK maturity', 'score my processes', or 'run pm-maturityassessment'."
---

# PM — Process Maturity Assessment (pm-maturityassessment)

This skill audits a project folder and produces a **process-maturity assessment and report** based on the *PMBOK Guide, 6th Edition*. It walks all **5 Process Groups**, **10 Knowledge Areas**, and the **49 standard processes**, and for each process it:

1. **Maps the skill** that is expected to execute the process.
2. **Counts executions** of that process from the skill run-logs (`_process/*-run-log.md`).
3. Records the **date and name of the latest key document** when the process output is a document.
4. Records the **number of records** when the process output is a log or register.
5. Assigns a **maturity score (0–4)** from the evidence, using the rubric below.

The output is a portable **Markdown report**, consistent with the rest of the PM skill set. The skill is read-only over project data — it only writes the report and its own run-log row.

---

## Scoring rubric

Evidence-based. Two evidence signals are combined for every process: (a) does an **output artifact** (document / log / register / report) exist, and (b) is there a **skill run-log entry** showing a skill produced it.

| Score | Maturity level | Evidence pattern |
|-------|----------------|------------------|
| **0** | Absent | No evidence the process is defined — no output artifact and no run-log entry. |
| **1** | Manual | A log, register, or report with real information exists, but **no skill run-log entry** → the information is being produced manually. |
| **2** | Defined, not effective | The process is mapped/attempted but the run-log shows only `Skipped`, `Failed`, or `Simulated-input` for it, **or** a run-log entry exists but the expected output artifact is missing. |
| **3** | Repeatable | A skill run-log shows the process executed **once** (`Done`) with a log-file/output related to the process output. |
| **4** | Managed | A skill run-log shows the process executed **two or more times** (`Done`) with outputs — evidence of a consistent, repeatable, skill-driven practice. |

Notes:
- Scores **3 and 4** both require a skill run-log entry whose `Output` cell relates to the process's expected output. The difference is execution count: `Done` count of exactly 1 → **3**; `Done` count ≥ 2 → **4**.
- Score **1** is the "manual evidence" case the user specifically calls out: information exists but no skill ran.
- If communication-type processes have no dedicated output file, treat the run-log entry (and, if a read connector is enabled, distribution evidence) as the artifact.

---

## How to run

1. **Resolve the project folder.** Default to the current shared/project folder (the one containing `01-Initiating` … `05-Closing` and `_process/`). If the user names a different folder or project, use that.
2. **Load all run-logs.** Read every `_process/*-run-log.md`. Each file name gives the **skill** (`<skill-name>-run-log.md`). Parse the table rows; for each row capture: step **Name**, **Status**, **Output** path, **Timestamp**. Build, per process, a count of rows with `Status = Done` (the **execution count**) and note any `Skipped/Failed/Simulated-input` rows.
   - If run-logs are absent, execution counts are 0 for every process (expect many 0/1 scores).
3. **Scan output artifacts.** For each of the 49 processes, look for its **expected output file(s)** (see the matrix) across `01-Initiating` … `05-Closing` and `_process/`. Match on the expected filename; if renamed, match on the closest title.
   - **Document output** → record the **filename** and its **last-modified date** (use the file's modified date; if a run-log row references it, prefer the latest run-log timestamp for that output).
   - **Log / register output** → open the file and **count records** = data rows in its main Markdown table (exclude the header row and the `|---|` separator). If it is a bulleted register, count the entries.
4. **Optional connector evidence.** If a read connector (email / Teams / SharePoint) is enabled and the user asks, you may cite distribution/communication evidence for the two communications processes — but never let a connector change a score above what the file/run-log evidence supports.
5. **Score every process** with the rubric.
6. **Aggregate** by knowledge area, by process group, and overall (see Aggregation).
7. **Write the report** as Markdown (see Report format) to `04-Monitoring/Process-Maturity-Assessment-<YYYY-MM-DD>.md`.
8. **Record this run** by appending a row to `_process/pm-maturityassessment-run-log.md` (same table shape as the other PM run-logs).

Show your work: announce each process group as you assess it (e.g. `▶ Assessing Planning (24 processes)…`) and finish with `✓ Planning scored`.

---

## The 49-process matrix (PMBOK 6)

Legend — **Type**: `Doc` = document (report date + name); `Log` = log/register (count records). **Skill** = expected executing skill. Expected output file is relative to the process-group folder.

### Initiating (2 processes)

| # | KA | Process | Skill | Expected output | Type |
|---|----|---------|-------|-----------------|------|
| 4.1 | Integration | Develop Project Charter | pm-initiating | 01-Initiating/Project-Charter.md | Doc |
| 13.1 | Stakeholder | Identify Stakeholders | pm-initiating · pm-stakeholder (Pass 1) | 01-Initiating/Stakeholder-Register.md | Log |

### Planning (24 processes)

| # | KA | Process | Skill | Expected output | Type |
|---|----|---------|-------|-----------------|------|
| 4.2 | Integration | Develop Project Management Plan | pm-planning | 02-Planning/Project-Management-Plan.md | Doc |
| 5.1 | Scope | Plan Scope Management | pm-scopeplan · pm-requirements | 02-Planning/Scope-Management-Plan.md; Requirements-Management-Plan.md | Doc |
| 5.2 | Scope | Collect Requirements | pm-requirements | 02-Planning/Product-Requirements-Document.md; Requirements-Traceability-Matrix.md | Doc / Log |
| 5.3 | Scope | Define Scope | pm-planning | 02-Planning/Project-Scope-Statement.md | Doc |
| 5.4 | Scope | Create WBS | pm-planning | 02-Planning/WBS.md; WBS-Dictionary.md | Doc |
| 6.1 | Schedule | Plan Schedule Management | pm-scheduleplan | 02-Planning/Schedule-Management-Plan.md | Doc |
| 6.2 | Schedule | Define Activities | pm-scheduleplan | 02-Planning/Activity-List.md | Log |
| 6.3 | Schedule | Sequence Activities | pm-scheduleplan | 02-Planning/Activity-List.md (dependencies) | Doc |
| 6.4 | Schedule | Estimate Activity Durations | pm-scheduleplan | 02-Planning/Activity-Duration-Estimates.md | Doc |
| 6.5 | Schedule | Develop Schedule | pm-scheduleplan | 02-Planning/Project-Schedule.md; Milestone-List.md | Doc |
| 7.1 | Cost | Plan Cost Management | pm-costplan | 02-Planning/Cost-Management-Plan.md | Doc |
| 7.2 | Cost | Estimate Costs | pm-costplan | 02-Planning/Activity-Cost-Estimates.md | Doc |
| 7.3 | Cost | Determine Budget | pm-costplan | 02-Planning/Cost-Baseline.md | Doc |
| 8.1 | Quality | Plan Quality Management | pm-qualityplan | 02-Planning/Quality-Management-Plan.md; Quality-Metrics.md; Process-Improvement-Plan.md | Doc |
| 9.1 | Resource | Plan Resource Management | pm-resourceplan | 02-Planning/Resource-Management-Plan.md; Roles-and-Responsibilities.md; Responsibility-Assignment-Matrix.md | Doc / Log |
| 9.2 | Resource | Estimate Activity Resources | pm-resourceplan | 02-Planning/Resource-Management-Plan.md (requirements) | Doc |
| 10.1 | Communications | Plan Communications Management | pm-communication | 02-Planning/Communications-Management-Plan.md | Doc |
| 11.1 | Risk | Plan Risk Management | pm-planning · pm-riskmanagement | 02-Planning/Risk-Management-Plan.md; Probability-and-Impact-Matrix.md | Doc |
| 11.2 | Risk | Identify Risks | pm-riskmanagement | 04-Monitoring/Risk-Register.md | Log |
| 11.3 | Risk | Perform Qualitative Risk Analysis | pm-riskmanagement | 04-Monitoring/Risk-Register.md (score) | Log |
| 11.4 | Risk | Perform Quantitative Risk Analysis | pm-riskmanagement | 04-Monitoring/Risk-Register.md | Log |
| 11.5 | Risk | Plan Risk Responses | pm-riskmanagement | 04-Monitoring/Risk-Register.md (strategy) | Log |
| 12.1 | Procurement | Plan Procurement Management | pm-procurementplanning | 02-Planning/Procurement-Management-Plan.md | Doc |
| 13.2 | Stakeholder | Plan Stakeholder Engagement | pm-stakeholder (Pass 4) · pm-communication | 02-Planning/Stakeholder-Management-Plan.md; Stakeholder-Engagement-Assessment-Matrix.md | Doc |

### Executing (10 processes)

| # | KA | Process | Skill | Expected output | Type |
|---|----|---------|-------|-----------------|------|
| 4.3 | Integration | Direct and Manage Project Work | pm-delivery (directed by pm-executing) | 03-Executing/Delivery-Log.md; 03-Executing/Delivery/ (evidence) | Log |
| 4.4 | Integration | Manage Project Knowledge | pm-executing / pm-decisions | 03-Executing/Decision-Log.md | Log |
| 8.2 | Quality | Manage Quality | pm-qualityreport · pm-testing | 04-Monitoring/quality-week{NN}.html (QA process audit) · 02-Planning/Test-Plan.md; 03-Executing/Testing/Client-Acceptance-Criteria.md | Doc |
| 9.3 | Resource | Acquire Resources | pm-onboarding | 03-Executing/Team-Roster.md | Log |
| 9.4 | Resource | Develop Team | pm-developteam | 03-Executing/Team-Operating-Agreement.md; Team-Performance-Assessment.md | Doc |
| 9.5 | Resource | Manage Team | pm-manageteam | 03-Executing/Team-Events-Calendar.md | Doc |
| 10.2 | Communications | Manage Communications | pm-transcripts | 03-Executing/Meetings/ (call summaries) | Doc |
| 11.6 | Risk | Implement Risk Responses | pm-riskmanagement / pm-statusreport | 03-Executing/Issue-Log.md | Log |
| 12.2 | Procurement | Conduct Procurements | pm-procurement | 03-Executing/Agreements-Register.md; Mobilisation-Checklist.md | Doc |
| 13.3 | Stakeholder | Manage Stakeholder Engagement | pm-transcripts · pm-statusreport · pm-changecontrol (communications delivered per pm-communication, scheduled by pm-manageteam) | 03-Executing/Meetings/ (attendance, talk-time, sentiment) · 03-Executing/Issue-Log.md (stakeholder issues) · 04-Monitoring/Change-Register.md | Log |

`pm-procurement` was formerly named `pm-procurements` and `pm-conductprocurements`: count run logs under any of these names. `pm-costplan` and `pm-costreport` replace `pm-costmanagement`: count its earlier run logs for 7.1 to 7.4. `pm-transcripts` was formerly named `pm-meeting`: count run logs under either name. Where a process lists two skills (`A · B`), `Done` rows from **either** skill count toward its execution total, and either skill's output counts as the artifact. 13.3 is delivered by the communications, change and issue processes together: count `Done` rows from any of its listed skills.

### Monitoring & Controlling (12 processes)

| # | KA | Process | Skill | Expected output | Type |
|---|----|---------|-------|-----------------|------|
| 4.5 | Integration | Monitor and Control Project Work | pm-statusreport · pm-monitoring | 04-Monitoring/Project-Performance-Report.md · 04-Monitoring/week{NN}.html | Doc |
| 4.6 | Integration | Perform Integrated Change Control | pm-changecontrol | 04-Monitoring/Change-Register.md | Log |
| 5.5 | Scope | Validate Scope | pm-acceptance | 03-Executing/Acceptance-Log.md | Log |
| 5.6 | Scope | Control Scope | pm-monitoring | 04-Monitoring/Variance-Analysis.md | Doc |
| 6.6 | Schedule | Control Schedule | pm-monitoring | 04-Monitoring/Variance-Analysis.md; Earned-Value-Status.md | Doc |
| 7.4 | Cost | Control Costs | pm-costreport · pm-timerecord | 04-Monitoring/Cost-Report.md (planned vs actual) · 03-Executing/Timesheet-Register.csv | Doc |
| 8.3 | Quality | Control Quality | pm-qualityreport · pm-testing | 04-Monitoring/quality-week{NN}.html · 03-Executing/Testing/Test-Week-NN.md (results, defects, retest) | Doc |
| 9.6 | Resource | Control Resources | pm-monitoring | 04-Monitoring/Project-Performance-Report.md | Doc |
| 10.3 | Communications | Monitor Communications | pm-monitoring | 04-Monitoring/Project-Performance-Report.md | Doc |
| 11.7 | Risk | Monitor Risks | pm-riskmanagement | 04-Monitoring/Risk-Register.md (reassessment) | Doc |
| 12.3 | Procurement | Control Procurements | pm-monitoring | 04-Monitoring/Contractor-Status-Report.md | Doc |
| 13.4 | Stakeholder | Monitor Stakeholder Engagement | pm-monitoring | 04-Monitoring/Project-Performance-Report.md | Doc |

### Closing (1 process)

| # | KA | Process | Skill | Expected output | Type |
|---|----|---------|-------|-----------------|------|
| 4.7 | Integration | Close Project or Phase | pm-closing | 05-Closing/Project-or-Phase-Close-Out.md; Lessons-Learned.md; Procurement-Audit.md; Contract-Close-Out.md | Doc |

**Total: 49 processes** (Initiating 2, Planning 24, Executing 10, Monitoring & Controlling 12, Closing 1).

---

## Evidence-gathering procedure (per process)

For each row in the matrix:

1. **Execution count** = number of `Done` rows across all `_process/*-run-log.md` whose step name matches the process (or whose `Output` cell matches the expected output). Also note the executing skill(s) from the run-log filename(s).
2. **Latest key document** (Type = Doc): find the expected file; capture `filename` + `modified date`. If several match, take the most recent. If a run-log row references it, prefer that timestamp.
3. **Record count** (Type = Log): open the register/log and count data rows (table rows minus header and separator; or bullet entries). Report `0` if the file exists but is empty of records.
4. **Score** using the rubric:
   - No file **and** exec count 0 → **0**
   - File/records exist, exec count 0 (no run-log entry) → **1**
   - Run-log entry exists but only `Skipped/Failed/Simulated-input`, or run-log entry with missing output → **2**
   - Exec count = 1 (`Done`, output present) → **3**
   - Exec count ≥ 2 (`Done`, output present) → **4**

Keep a per-process record: `#, KA, Process, Skill, Exec count, Latest document (name + date), Records, Score, Evidence note`.

---

## Aggregation

- **Per Knowledge Area** and **per Process Group**: average score of the member processes (1 decimal), plus a maturity band.
- **Overall maturity** = mean of all 49 process scores, expressed as a score out of 4 **and** as a percentage of the maximum (`mean / 4 × 100%`).
- **Coverage** = share of processes scoring ≥ 3 (skill-driven), and share scoring 0 (absent).

Maturity bands for averages: `0.0–0.9 Absent` · `1.0–1.9 Manual` · `2.0–2.9 Defined` · `3.0–3.4 Repeatable` · `3.5–4.0 Managed`.

---

## Report format (`04-Monitoring/Process-Maturity-Assessment-<YYYY-MM-DD>.md`)

```markdown
# Process Maturity Assessment — <Project Name>

**Date:** <YYYY-MM-DD> · **Assessed by:** pm-maturityassessment · **Standard:** PMBOK Guide, 6th Edition (49 processes)
**Run-logs read:** <list of _process/*-run-log.md> · **Folders scanned:** 01-Initiating … 05-Closing, _process

## 1. Executive summary
- **Overall maturity:** <mean>/4 (<pct>%) — band **<band>**
- **Skill-driven (score ≥ 3):** <n>/49 (<pct>%) · **Manual (score 1):** <n> · **Absent (score 0):** <n>
- One-paragraph narrative of where the project is mature vs. where evidence is missing.

## 2. Maturity by Process Group
| Process Group | # Processes | Avg score | Band |
|---|---|---|---|
| Initiating | 2 | … | … |
| Planning | 24 | … | … |
| Executing | 10 | … | … |
| Monitoring & Controlling | 12 | … | … |
| Closing | 1 | … | … |
| **Overall** | **49** | **…** | **…** |

## 3. Maturity by Knowledge Area
| Knowledge Area | # | Avg score | Band |
|---|---|---|---|
| Integration | 7 | … | … |
| Scope | 6 | … | … |
| Schedule | 6 | … | … |
| Cost | 4 | … | … |
| Quality | 3 | … | … |
| Resource | 6 | … | … |
| Communications | 3 | … | … |
| Risk | 7 | … | … |
| Procurement | 3 | … | … |
| Stakeholder | 4 | … | … |

## 4. Process-by-process detail
One block or table per Process Group. Columns:
| # | Process | Skill | Executions | Latest key document (name · date) | Records | Score | Level |
(Repeat for Initiating → Closing.)

## 5. Evidence & gaps
- **Skill-driven strengths** (score 4, then 3): …
- **Manual processes to automate** (score 1): …
- **Attempted but not effective** (score 2): …
- **Absent processes** (score 0): …

## 6. Recommendations
Prioritised, e.g. "Run pm-planning steps for Cost (7.1–7.3) — currently absent", "Re-run pm-monitoring to lift Control processes from 3→4 through repeat execution", "Convert the manually-kept Risk-Register to pm-planning risk steps".

## Appendix — data sources
Every run-log row and artifact used, for traceability.
```

Knowledge-area process counts for the matrix (for the KA table): Integration 7, Scope 6, Schedule 6, Cost 4, Quality 3, Resource 6, Communications 3, Risk 7, Procurement 3, Stakeholder 4 = 49.

---

## Completion checklist

- [ ] Project folder resolved; all `_process/*-run-log.md` parsed for `Done` counts and skill names
- [ ] All 49 processes assessed; documents dated + named, logs/registers counted
- [ ] Each process scored 0–4 by the rubric (1 = manual, 3/4 = skill-driven)
- [ ] Aggregated by process group, knowledge area, and overall (score /4 and %)
- [ ] Report written to `04-Monitoring/Process-Maturity-Assessment-<date>.md`
- [ ] Run recorded in `_process/pm-maturityassessment-run-log.md`
