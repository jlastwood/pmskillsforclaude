---
name: "pm-design"
description: "Turn requirements into a set of design documents during planning: systems architecture, data model, user interface, outputs and reports, and security design, with a traced index. On agile projects the design is high level in planning and detailed each iteration in execution. Use when the user says 'design', 'solution design', 'architecture', 'data model', 'UI design', 'wireframes', 'report design', 'security design', 'detailed design', 'sprint design', 'run pm-design', or when pm-planning reaches Design."
---

# PM Design

**The input is the requirements. The output is a set of design documents.**

A chained sub-skill of `pm-planning`: it runs after Collect Requirements (`pm-requirements`)
and before Create WBS, so the design informs the work breakdown, estimates and resources. On an
agile project it runs again during execution.

## How much to design, and when

Read the delivery approach in `01-Initiating/Project-Profile.md`; if it is not stated, ask.

| Approach | Planning phase | Execution phase |
|---|---|---|
| **Agile** | **High-level design only** | **Most of the design work**, each iteration or work package |
| **Predictive (waterfall)** | Full design | Changes through `pm-changecontrol` |
| **Hybrid** | Ask which parts are fixed up front; design those fully and the rest at high level | Detail the rest each iteration |

Say which mode applies and let the user override.

### Agile: high level in planning

Write the same documents, but shallow. Record what the team needs to estimate and to avoid
expensive rework, and leave the rest **To be detailed** against its work package.

| Area | High level in planning |
|---|---|
| Architecture | Context diagram, main components, integrations, key technology choices, non-functional targets |
| Data model | Main entities and relationships, where data is mastered, migration approach |
| User interfaces | User roles, main journeys, screen list, standards to follow |
| Outputs and reports | List of outputs with audience and purpose |
| Security | Data classification, sign-in approach, main roles, key risks and obligations |

Do not push for field-level detail, finished wireframes or report layouts at this stage.

### Agile: detailed design in execution

Before building each iteration or work package:

1. Take its requirements from the PRD or backlog.
2. Detail only what that iteration needs, using Steps 1–5: fields, screens, report layouts,
   permissions and integration handling.
3. Review it with the team, and with the Product Owner for interfaces and reports.
4. Update the same documents, mark what is now detailed, bump the version and update the index.
5. Add or revise test cases through `pm-testing`.

After the build, update the documents to match what was actually delivered (`pm-delivery`).
A refinement within the high-level design needs only the team and Product Owner. A change to the
approved architecture, security approach or scope goes through `pm-changecontrol`.

**Outputs, in `02-Planning/Design/`:**

| Document | Written in |
|---|---|
| `Systems-Architecture.md` | Step 1 |
| `Data-Model.md` | Step 2 |
| `User-Interface-Design.md` | Step 3 |
| `Outputs-and-Reports.md` | Step 4 |
| `Security-Design.md` | Step 5 |
| `Design-Index.md` — the list of documents, traceability, decisions and open questions | Step 6 |

Each document names the requirement IDs it covers, lists its assumptions and open questions,
and ends with `Version | Date | Author | Status`. Put diagrams in as Mermaid so they stay
portable. Update a document in place; never start a second copy.

Claude drafts and recommends. People make the design decisions and approve them.

## Inputs

**The requirements (the input to design)**
- `02-Planning/Product-Requirements-Document.md` — requirements, acceptance criteria and work packages `[folder] [required]`
- `01-Initiating/Project-Profile.md` — delivery approach `[folder]`
- `02-Planning/Security-Requirements.md` — from `pm-security`; the security design traces to each `SEC` ID `[folder]`

**Supporting context, used where it exists**
- `02-Planning/Business-Requirements-Document.md` — business goals and users `[folder]`
- `02-Planning/Project-Scope-Statement.md` — scope and exclusions `[folder]`
- Existing designs, architecture standards, brand guidance in `00-Design/` or the client folder `[folder] [connector]`
- `02-Planning/Tools-and-Technology.md` — environments and tools `[folder]`
- `01-Initiating/Stakeholder-Register.md` — users and who can approve `[folder]`

If there are no requirements, stop and point the user to `pm-requirements`. Do not design
from a guess.

Offer `pm-redact` before reading client material with commercial or personal details.

## Start

Read the requirements and show which ones bear on each design area. Ask which of the five areas apply, and whether the user has existing designs or
standards to follow. Record in the index why any area is not applicable; no document is written for it. Then, for each area: show what the
requirements already say, ask only for what is missing, draft, **show it and wait for
confirmation** before moving on.

Where you propose something the inputs do not state, mark it **Proposed**. Where you do not
know, write **TBC** with an owner. Never present a guess as an agreed decision. In an
unattended run, save only a draft with everything unconfirmed marked Proposed.

## Step 1 — Systems architecture

- Context diagram: the solution, its users and the external systems
- Components and what each is responsible for
- Integrations: system, data exchanged, direction, method, frequency, error handling
- Hosting and environments
- Non-functional targets from the requirements: performance, availability, capacity, backup
- Options considered, the recommendation and the trade-offs, for each significant choice

## Step 2 — Data models

- Entity relationship diagram
- Data dictionary: entity, field, type, required, validation, source, classification
- Where each data set is mastered
- Retention, archiving and deletion
- Data migration: sources, mapping, cleansing and reconciliation, if any

## Step 3 — User interfaces

- User roles and their main journeys
- Screen or page list and navigation
- Wireframe or layout description per key screen: content, inputs, actions, validation, errors
- Devices, browsers, accessibility standard and languages
- Brand or design system to follow

If the user wants visual mock-ups, offer to produce them and link them from the design.

## Step 4 — Outputs and reports

| ID | Output / report | Audience | Purpose | Content and fields | Filters | Format | Frequency / trigger | Access |
|---|---|---|---|---|---|---|---|---|

Include dashboards, exports, documents, emails and notifications. Check that every field
exists in the data model.

## Step 5 — Security design

- Data classification and the personal or sensitive data held
- Identity and sign-in
- Roles and permissions matrix: role × function or data
- Protection of data in transit and at rest, and handling of secrets
- Logging, audit and monitoring
- Threats and the controls against each
- Legal and regulatory obligations, **as stated by the user or client**
- Security testing needed
- Third-party products, platforms and services in the design: for each, the data it holds or
  accesses, the certification required (from `Security-Requirements.md`), the certification it
  holds, its scope, expiry, evidence and date checked. Verify against the provider's own
  current information; mark **TBC** if not confirmed. Raise gaps as potential issues and
  send selection needs to `pm-procurementplanning`

Never put passwords, keys or tokens in the design. The security design is a draft for a
qualified person to review; do not describe it as compliant or certified.

## Step 6 — Trace and check

| Req ID | Architecture | Data | Interface | Output | Security |
|---|---|---|---|---|---|

Save this table in `Design-Index.md`. List requirements with no design, and design items with no requirement (possible scope
growth: route to `pm-changecontrol` if the scope baseline is set, otherwise raise it with the
user). Check the five areas agree with each other.

## Step 7 — Save and hand off

Save the confirmed documents to `02-Planning/Design/`. `Design-Index.md` holds an overview, a
table of the documents with version and status, the traceability table, design decisions, open
questions and potential issues, and approvers.

Then:

- significant design choices → `pm-decisions`
- design concerns → list as potential issues in `Design-Index.md`
- add a short `## Design` summary and a link to `Design-Index.md` to the Project Management Plan
- tell the user the design feeds the WBS, estimates, `pm-resourceplan`, `pm-operations` and `pm-testing`
- offer `pm-acceptance` for each document once it is reviewed and at version 1.0

The design documents are approved with the plans at the **Plans** gate; on an agile project
that approval covers the high-level design only. A change to an approved document
goes through `pm-changecontrol`.

---

## Run log

Every run appends a row to **`_process/pm-design-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-design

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

`pm-maturityassessment` reads these rows as evidence that the skill is in use.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.
