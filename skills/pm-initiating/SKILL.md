---
name: "pm-initiating"
description: "Run the Initiating Process Group interactively — develop the Project Charter, identify stakeholders, profile the project (delivery approach, program context, PMs, resourcing), and draft the first high-level Risk Register via pm-riskmanagement. Creates the first Project Glossary and adds terms and definitions to it. Optionally mask/redact financial details on request. Produces Markdown deliverables in 01-Initiating, plus the glossary in 03-Executing and a draft Risk Register in 04-Monitoring. Use when the user says 'initiate a project', 'start the project', 'project charter', 'identify stakeholders', 'profile the project', or is authorizing a new project or phase."
---

# PM — Initiating Process Group

Facilitates the two Initiating processes — plus a practical project-profiling step — with the user, one input field at a time, confirming before writing each deliverable as a `.md` file to the `01-Initiating/` folder.

Reference: *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), Forms 1.1–1.3.

## Purpose of the Initiating Process Group

Authorize a project or phase, define its high-level scope and objectives, and identify the stakeholders. There are **2 processes**. These processes give the project manager authority to apply organizational resources and formally establish that the project exists. This skill adds a third, practical step — **profiling the project** (delivery approach, program context, project managers, resourcing, and precedent) — to right-size how the rest of the lifecycle is run. A fourth step drafts the first high-level **Risk Register**.

## Start — call `pm-runcontroller`

This skill is driven by the **`pm-runcontroller`**. Call it **before any step**. It
**loads or creates the run-log at `_process/pm-initiating-run-log.md`, pre-seeded with every step
below as `Pending`, and updates each row to `Done` / `Skipped` / `Failed` with the output path
and timestamp as the run proceeds** — the run-log is written even if the run is abandoned
part-way, and it is the evidence `pm-maturityassessment` scores from. **A process executed
without a run-log row scores as "Manual" no matter how good its output is.**

Each numbered Step below is a controller step, reported `▶` at start and `✓`/`⊘` at finish. The **input-sourcing tags** on each input line tell the controller how to source it: `[folder: <path>]` = expected on the shared folder; `[connector]` = pullable from a read connector; `[simulate]` = AI may generate a stand-in if missing; `[required]` = ask before skipping. Default when an input is missing and untagged: ask 30s, then skip.

**The steps the controller drives:** Step 1 Develop Project Charter · Step 2 Identify Stakeholders · Step 3 Analyse & Profile the Project · Step 4 Draft the Risk Register.

## Show your work

Narrate the sequence as you go so the user always knows where they are:
- Before each process, announce it on its own line, e.g. `▶ Step 1 of 4 — Develop Project Charter`.
- As you work a process, call out the sub-step you are on (e.g. "Now capturing measurable objectives…").
- After saving a deliverable, state what was produced and where, e.g. `✓ Saved 01-Initiating/Project-Charter.md`, then name the next step.

## How to run this skill

1. **Call `pm-runcontroller` first, before anything else.** It creates `_process/pm-initiating-run-log.md` pre-seeded with Steps 1–4 as `Pending`, decides the run mode (only-not-done / from-first / from-step N / rerun N), and updates each row as the run proceeds. **Do not start Step 1 until the run-log exists** — an Initiating run with no run-log scores as Manual in `pm-maturityassessment`, however good the Charter is.
2. Confirm the **project name** and check whether `01-Initiating/` already holds any of these deliverables — never overwrite silently; offer to update instead. Also check the project root for the process-group folders (`01-Initiating/`, `02-Planning/`, `03-Executing/`, `04-Monitoring/`, `05-Closing/`, `_process/`) and create any that are missing — never remove, rename, or alter ones that exist.
3. Confirm the **financial confidentiality setting** for this run (see *Financial confidentiality & redaction* below) — ask once, up front, whether financial details should be masked.
4. Work through the processes below **in order**, announcing each step as described in *Show your work*. For each, gather inputs conversationally (ask for what you don't already know, one topic at a time), draft the deliverable, then **show it and ask the user to confirm or edit** before saving.
5. Save each confirmed deliverable as Markdown to `01-Initiating/`.
6. If the user has a read connector (email / Teams / SharePoint) enabled, offer to pull the business case, sponsor name, or existing stakeholder lists rather than asking the user to retype them.
7. Close by summarizing what was produced and pointing to Planning (`pm-planning`) as the next process group.

## Financial confidentiality & redaction

Some charters are shared with audiences who should not see commercial figures. This skill supports a **redacted mode** that masks all financial details while keeping every other part of the deliverables intact.

**When to apply.** Turn redaction on whenever the user asks to "mask", "redact", "hide", "remove", or "not report" financial details, contract amounts, rates, or commercials — either at the start of the run or after deliverables already exist. If it's ambiguous whether the audience is internal or external, ask once, up front: *"Should I produce a full version with financial figures, or a redacted version that masks contract amounts, rates, and payment details?"* Default to a **full** (unredacted) version unless the user asks otherwise.

**What counts as a financial detail to mask.** Contract totals and component values; day rates / hourly rates and any unit price; day counts and effort estimates that reveal cost; payment-schedule amounts and percentages; instalment values; currency symbols attached to figures (£, $, €). Do **not** mask non-financial numbers — item/record counts, resource-allocation percentages (e.g. "30% SME allocation"), completion-percentage milestones (e.g. "50% complete"), dates, versions, or quantities of deliverables.

**How to mask.** Replace each masked value with `[REDACTED]` (keep the surrounding label and table structure so the document still reads cleanly). Remove stray currency symbols from column headers whose values are redacted. In the charter's Summary Budget section, keep the table skeleton and add a one-line note: *"Financial details are masked in this version. Contract values, rates, day counts, and the payment schedule are held in the signed contract and SOW and are available to authorised parties on request."* Apply the same masking to the kickoff deck (e.g. Change Control slide) and anywhere else a figure appears.

**Verify.** After redacting, scan every file in `01-Initiating/` for residual figures — currency symbols, thousands-separated numbers, `/day` or per-unit rates, and payment percentages — and confirm only intended non-financial numbers remain. Report the result.

**Retaining a full version (optional).** If the user wants both, save the redacted files as the primary deliverables and offer to keep an unredacted copy (e.g. `Project-Charter-CONFIDENTIAL.md`) for authorised use, or simply note that the underlying contract/SOW holds the figures.

---

## Project Glossary — created here, grown at every step

Initiating creates the **first Project Glossary** at `03-Executing/Project-Glossary.md`. It is a living document that later skills read and add to; it needs no approval or change control to update.

**When.**
- **Step 1:** as soon as the charter is confirmed, create the glossary and add the terms from the charter and its source documents. Create the `03-Executing/` folder first if it is missing.
- **Steps 2 and 3:** after each deliverable is confirmed, add its new terms (stakeholders, organizations, delivery-approach and program terms).
- **Kickoff deck:** fill its Glossary slide from this file, and add to the file any new term the deck introduces.
- **If the glossary already exists,** add only missing terms. Never overwrite it or change an existing definition without asking.

**What to add.** Acronyms, project-specific jargon, system and product names, companies or parties, and people (first name + last initial).

**Definitions.** Every term gets a one-line, plain-language definition. Take it from the source documents where they give one. If they do not, write the standard meaning; if the project meaning is unclear, mark it *(to confirm)* and list it under open items. Do not put financial figures in the glossary.

**Language standard.** Ask which written-language variant the project uses (e.g. American, British or Canadian English) and record it at the top. If there is no answer, propose one from the source documents and mark it *(to confirm)*.

**Tell the user** which terms were added after each step, so they can correct them.

**Project Glossary template (`.md`):**

```markdown
# Project Glossary — <Project Name>

**Language standard:** <variant> — <spelling and date rules>
**Exceptions:** vendor product and field names as the vendor spells them; verbatim quotations left as spoken.

| Term | Category (Person/Company/Acronym/System/Jargon) | Canonical Form | Definition | Known Variants / Misspellings | Notes |
|------|--------------------------------------------------|----------------|------------|-------------------------------|-------|
| SOW | Acronym | Statement of Work | The agreed description of the work, deliverables and terms | — | Source document for the charter |

## Open items requiring verification
- <term or definition to confirm>

## Document Revisions
| Version | Date | Author | Change |
|---------|------|--------|--------|
| 0.1 | <date> | <PM> | Glossary created during initiating |
```

---

## Step 1 — Develop Project Charter

**Knowledge area:** Integration Management. **Form:** 1.1 Project Charter.

**Purpose:** Produce the document that formally authorizes the project and gives the PM authority to use resources.

**Inputs**
- Business case / statement of work / benefits management plan `[folder: 01-Initiating/] [connector] [required]`
- Agreements (contract, MOU) or the project selection decision `[folder: 01-Initiating/] [connector] [required]`
- Notes and outputs from any pre-project meetings, workshops, and sales presentations `[folder: 01-Initiating/] [connector] [simulate]`
- Enterprise environmental factors (organizational culture, market conditions) `[simulate]`
- Organizational process assets (templates, historical charters, policies) `[folder: 01-Initiating/] [simulate]`

**Process steps**
1. Capture the **project purpose / justification** — the business need being met.
2. Define **measurable objectives and success criteria** (tie each to a metric).
3. List **high-level requirements** and **high-level project description / boundaries**.
4. Record **high-level risks**, **summary milestone schedule**, and **summary budget**.
5. Define **approval / acceptance requirements** — what "done" and "successful" mean.
6. Name the **assigned project manager and their authority level**.
7. Name the **sponsor(s)** authorizing the charter.
8. Show the draft; on confirmation, save.
9. **Create the Project Glossary** and add the first terms and definitions (see *Project Glossary*).

> **Redacted mode:** if financial masking is on for this run (see *Financial confidentiality & redaction*), fill the **Summary Budget** section with `[REDACTED]` values and the standard masking note, and strip currency symbols from any headers whose values are redacted. All other sections are unaffected.

**Outputs**
- `01-Initiating/Project-Charter.md`
- `01-Initiating/Project-Kickoff-Deck.md` — a kickoff deck / presentation summarizing the charter for stakeholders. Draft it as a Markdown outline (one `#` heading per slide); offer to render a `.pptx` via the `pptx` or `project-kickoff` skill on request.
- `03-Executing/Project-Glossary.md` — the first project glossary (created, or extended if it exists).

**Charter section specification (`.md`)** — save `Project-Charter.md` with these headings:

```markdown
# Project Charter — <Project Name>

## 1. Project Purpose / Justification
## 2. Measurable Objectives & Success Criteria
## 3. High-Level Requirements
## 4. High-Level Project Description & Boundaries
## 5. High-Level Risks
## 6. Summary Milestone Schedule
## 7. Summary Budget
## 8. Approval / Acceptance Requirements
## 9. Assigned Project Manager & Authority Level
## 10. Key Stakeholders
## 11. Sponsor Authorization & Sign-off

*Version | Date | Author | Status*
```

**Kickoff presentation — how to build it.** Produce the deck **after** the charter and stakeholder register, drawing content from them plus any planning artifacts that exist (roadmap, risks, milestones). Write it as the Markdown template below — **one `#` heading per slide**, the italic line under each heading is the slide's *kicker* (small overline label), and the bullets are speaker guidance telling you what to put on the slide and where it comes from. Delete guidance bullets once filled. Keep to ~16 slides; drop any slide that doesn't apply (e.g. the platform primer for a non-technical project). If redacted mode is on, mask any commercial figure on the deck (e.g. the Change Control slide's contract value) with `[REDACTED]`. Offer to render the finished outline to `.pptx` via the `pptx` or `project-kickoff` skill. Save the Markdown as `01-Initiating/Project-Kickoff-Deck.md`.

**Kickoff presentation template (`.md`):**

```markdown
# <Project Name> — Project Kickoff
*<Client / sponsor org> · <Phase & week, e.g. "Week 3 of 22 — Configuration"> · <Month Year>*
- Sub-line: Client: <client> · Prepared by <your org / PM>

# Agenda
*What we'll cover today*
- Numbered list of the sections below that you are including, each with a one-line "why"

# Benefits, Objectives & Scope
*Why we're here*
- **Benefits** — from Charter §1 Purpose/Justification (why this project)
- **Objectives** — from Charter §2 Measurable Objectives & Success Criteria
- **Scope (high level)** — from Charter §4 Description & Boundaries; cite the requirement source (e.g. PRD, categories, counts)

# Out of Scope
*Boundaries*
- Explicit exclusions from Charter §4 — what is NOT being delivered, so expectations are set early

# What is <Solution / Platform>?
*A quick primer* (optional — include only if the audience needs context)
- Plain-language explainer of the product/technology; 3–4 key characteristics

# Background
*How we got here*
- Timeline of pre-project events (dated) — POC, contract signature, prior decisions; sourced from meeting/workshop/sales notes and agreements

# Introductions
*Around the room*
- The roles present and, for each, a one-line "what success looks like for you"

# Team
*Who's involved*
- Names + roles from the Stakeholder Register (account team, delivery team, client team)

# Project Timeline
*The path to go-live*
- The phases from initiation to go-live with week ranges (from the project schedule)

# Key Milestones
*Where we stand*
- Dated milestones with status (✓ done / upcoming)

# Product Roadmap
*Delivery sequencing*
- Requirement categories / workstreams laid out across the delivery months

# Key Risks & Mitigations
*Staying ahead of problems*
- Top risks by severity, each with owner and mitigation (from the Risk Register once planning has run)

# Change Control
*Governance — how we handle change*
- The change process at a glance: identify → assess → approve → implement; note what is fixed-scope (mask any contract value if redacted mode is on)

# Meetings, Cadence & Collaboration
*Working together*
- Table: Communication | Purpose | Frequency | Channel (from the Communications Plan)

# Glossary
*Speaking the same language*
- Key acronyms and terms with plain definitions, taken from the Project Glossary

# Appendix — Sources
*Traceability*
- Table: Source Document | Location | Used For — the artifacts this deck draws on
```

---

## Step 2 — Identify Stakeholders

**Knowledge area:** Stakeholder Management. **Forms:** 1.2 Stakeholder Register, 1.3 Stakeholder Analysis Matrix.

**Purpose:** Identify people, groups, and organizations that could affect or be affected by the project, and document their interests, influence, and impact.

**Inputs**
- Project Charter (from Step 1) `[folder: 01-Initiating/Project-Charter.md] [required]`
- Business documents, agreements `[folder: 01-Initiating/] [connector] [simulate]`
- Notes and attendee lists from any pre-project meetings, workshops, and sales presentations `[folder: 01-Initiating/] [connector] [simulate]`
- Enterprise environmental factors and organizational process assets `[simulate]`
- Any existing stakeholder or contact lists `[folder: 01-Initiating/] [connector] [simulate]`

**Process steps**

**Run this step via `pm-stakeholder` (Pass 1 — Identify & goals).** It builds the
decision-maker list and captures each stakeholder's goals, the cost/time/scope/quality
constraints they set, and how the project meets their company objectives, producing the
Stakeholder Register. The steps below are what that pass performs.

1. **Analyse all inputs** (charter, agreements, meeting/workshop/sales-presentation notes, existing contact lists) and automatically capture the stakeholders and their roles across categories: sponsor, customers/users, team, functional managers, suppliers, regulators, and other affected parties.
2. For each, capture **identification** (name, role, organization, contact), **assessment** (requirements, expectations, influence, phase of most interest), and **classification** (internal/external, supporter/neutral/resistant).
3. Build the **Stakeholder Register** from the above.
4. Build the **Stakeholder Analysis Matrix**: rate **power** and **interest** (and optionally influence/impact) and place each stakeholder in a power/interest grid; note the desired engagement approach.
5. **Present both drafts for the user to validate**; on confirmation or edits, save.
6. **Add new terms** (people, organizations, stakeholder groups, acronyms) to the Project Glossary.

**Outputs**
- `01-Initiating/Stakeholder-Register.md`
- `01-Initiating/Stakeholder-Analysis-Matrix.md`

**Stakeholder Register field template (`.md`)** — save `Stakeholder-Register.md` as a table with one row per stakeholder:

```markdown
# Stakeholder Register — <Project Name>

| ID | Name | Role / Title | Organization | Contact | Category (Internal/External) | Requirements & Expectations | Power (H/M/L) | Interest (H/M/L) | Influence (H/M/L) | Phase of Most Interest | Current Engagement (Unaware/Resistant/Neutral/Supportive/Leading) | Classification (Supporter/Neutral/Resistant) | Notes |
|----|------|--------------|--------------|---------|------------------------------|-----------------------------|---------------|------------------|-------------------|------------------------|-------------------------------------------------------------------|----------------------------------------------|-------|
| S-01 | | | | | | | | | | | | | |

*Version | Date | Author | Status*
```

**Stakeholder Analysis Matrix template (`.md`)** — plot each stakeholder in the power/interest grid:

```markdown
# Stakeholder Analysis Matrix — <Project Name>

| Quadrant | Power | Interest | Strategy | Stakeholders (IDs) |
|----------|-------|----------|----------|--------------------|
| Manage Closely | High | High | Partner / engage actively | |
| Keep Satisfied | High | Low | Keep satisfied | |
| Keep Informed | Low | High | Keep informed | |
| Monitor | Low | Low | Monitor (minimal effort) | |

*Version | Date | Author | Status*
```

---

## Step 3 — Analyse & Profile the Project

**Purpose:** Characterize the project so the rest of the lifecycle is right-sized — delivery approach, where it sits in a program, its maturity and dependencies, who is managing it, whether resources exist, and whether it has precedent.

**Inputs**
- Project Charter (Step 1) and Stakeholder Register (Step 2) `[folder: 01-Initiating/] [required]`
- Agreements and any program / portfolio documents `[folder: 01-Initiating/] [connector] [simulate]`
- Notes from pre-project meetings, workshops, and sales presentations `[folder: 01-Initiating/] [connector] [simulate]`
- Organizational process assets — records and lessons learned from prior, similar projects `[folder: 01-Initiating/] [simulate]`

**Process steps**
1. **Delivery approach** — analyse scope stability, requirement clarity, and change tolerance and classify as **Waterfall** (stable, fixed scope), **Agile** (evolving, iterative delivery), or **Hybrid** (fixed core with iterative elements). **Default to Hybrid** when the signals are mixed or unclear; state the rationale.
2. **Program context** — determine whether this is standalone or **part of a program**; name the program and the owning portfolio if so.
3. **Project stage / maturity** — identify where the project is: idea, feasibility, requirements, design, or architecture. Explicitly record whether **requirements**, **design**, and **architecture** are complete (Yes / Partial / No).
4. **Dependencies** — identify whether the project **depends on other projects or workstreams** in the program (predecessors, shared components, sequencing).
5. **Project management** — identify the project manager(s): is there a **separate Business PM and Internal / Delivery PM**, or a single combined PM? Record names and split of responsibility.
6. **Resourcing** — confirm whether **resources have already been assigned** to the project; list known roles / names, or flag as not yet resourced.
7. **Precedent** — determine whether **this type of project has been done before** (internally or externally); reference prior projects, reusable assets, and lessons learned.
8. **Project header** — capture the fields used atop every report for this project: **Project Name** and **short name / ID** (a short code used in file names and report titles); **planned start and end dates**; **reporting cadence** — Monthly / Bi-weekly / Weekly (default **Monthly** for a large project, **Weekly or Bi-weekly** for a smaller one; ask if project size isn't established); **currency** (ISO code); and the **sponsor documents folder** and **team documents folder** (create each if it doesn't already exist).
9. **Calendar basis** — record the **client's country** and the **project time zone** in the Project Header. These are the base calendar `pm-scheduleplan` builds the schedule on: **all parties work to the client's holiday schedule**, and individual variances (personal vacation, a different national calendar, part-time patterns) are held per person in `03-Executing/Team-Roster.md`, not here.
10. **Present the profile for the user to validate**; on confirmation or edits, save.
11. **Add new terms** from the profile to the Project Glossary and list any still to confirm.

> **Redacted mode:** the profile normally contains no commercial figures. If it references any (e.g. a resourcing cost), mask it per *Financial confidentiality & redaction*. Resource-allocation percentages are not financial and stay as-is.

**Output**
- `01-Initiating/Project-Profile.md`
- Sponsor documents folder and team documents folder created, if they did not already exist

**Project Profile template (`.md`):**

```markdown
# Project Profile — <Project Name>

## Project Header
- Project Name: <name>
- Short Name / ID: <short code>
- Planned Start Date: <date>
- Planned End Date: <date>
- Reporting Cadence: Monthly | Bi-weekly | Weekly — <rationale, e.g. "Large project -> Monthly">
- Currency: <ISO currency code>
- Sponsor Documents Folder: <folder name/path> (created if not already present)
- Team Documents Folder: <folder name/path> (created if not already present)
- Country: <the **client's** country — its public holidays form the project base calendar, followed by all tiers>
- Time zone: <the project time zone — the reference for all scheduled dates>

## Delivery Approach
- Approach: **Hybrid** (default) | Waterfall | Agile
- Rationale: <scope stability, requirement clarity, change tolerance>

## Program Context
- Part of a program? Yes / No — <program name / owning portfolio>
- Project stage: Idea | Feasibility | Requirements | Design | Architecture | Ready to build | In delivery
- Requirements complete? Yes / Partial / No
- Design complete? Yes / Partial / No
- Architecture complete? Yes / Partial / No
- Dependencies on other projects / workstreams: <list, with predecessor & type>

## Project Management
- Business PM: <name> — <responsibility>
- Internal / Delivery PM: <name> — <responsibility>
- (Single combined PM: <name> — if not split)

## Resourcing
- Resources assigned? Yes / No / Partial
- Known roles / names: <list>

## Precedent
- Done this type of project before? Yes / No
- Prior projects / reusable assets / lessons learned: <references>

*Version | Date | Author | Status*
```

---

## Step 4 — Draft the Risk Register

**Call `pm-riskmanagement` (Initiating draft).** It reviews the project top down and produces
the first draft of high-level risks, each with its source, for the user to accept or reject.
This skill does not write risks itself. Then refresh the Charter-based risks on the kickoff
deck's *Key Risks* slide from the accepted entries, and add new terms to the glossary.

**Output**
- `04-Monitoring/Risk-Register.md` — first draft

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

## Completion checklist

- [ ] `pm-runcontroller` called **before Step 1**; `_process/pm-initiating-run-log.md` written with a row per step (the evidence `pm-maturityassessment` scores)
- [ ] Financial confidentiality setting confirmed (full vs. redacted) at the start of the run
- [ ] Project Charter drafted, reviewed, and saved
- [ ] Project Kickoff Deck / presentation drafted and saved
- [ ] Project Glossary created in `03-Executing/` with a language standard, and terms with definitions added at each step
- [ ] Stakeholder Register saved
- [ ] Stakeholder Analysis Matrix saved
- [ ] Project folder structure verified (01-Initiating, 02-Planning, 03-Executing, 04-Monitoring, 05-Closing, _process)
- [ ] Project Profile saved (project header, delivery approach, program context, PMs, resourcing, precedent)
- [ ] Sponsor documents folder and team documents folder created (if not already present)
- [ ] Sponsor sign-off block present in the charter
- [ ] If redacted mode was on: all financial figures masked and files re-scanned to confirm no residual amounts, rates, or payment percentages remain
- [ ] Draft Risk Register produced by `pm-riskmanagement`, every entry with a source
- [ ] User informed that Planning (`pm-planning`) is next

Each deliverable ends with a revision/sign-off line: `Version | Date | Author | Status`.
