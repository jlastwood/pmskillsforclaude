---
name: "pm-operations"
description: "Outline the tools and technologies used on the project — the Tools & Technology section of planning. A chained sub-skill of pm-planning, run during planning BEFORE the Communications plan (the communications plan depends on knowing the available channels/tools). Section 1 captures the PRODUCT ENVIRONMENT (hardware, software, facilities); Section 2 captures the OPERATING ENVIRONMENT (project and backlog tracking, wiki and specs, communications, email, messaging, version control, bugs, test scripts, automated test, pipelines, code editors, AI coding assistants, security, analytics, design tools). Wiki, specs and backlog may be set up in planning; build and release tools in executing. Produces a Markdown deliverable in 02-Planning and updates the PMP. Use when the user says 'tools and technology', 'operations', 'run pm-operations', 'what tools are we using', 'operating environment', 'product environment', or when pm-planning reaches Tools & Technology before communications."
---

# PM Operations — Tools & Technology

Outlines the **tools and technologies** the project runs on. It is a chained sub-skill of
`pm-planning`, run **during planning, before the Communications plan** — the communications
plan depends on knowing which channels and tools actually exist, so this defines them first.

It produces **two sections**: the **product environment** (what the product needs to run) and
the **operating environment** (the tools the team uses to deliver). Confirm each with the user;
propose sensible defaults where the workspace already implies them (e.g. Cowork for AI agent
support), but don't invent tools the project doesn't have.

**Output:** `02-Planning/Tools-and-Technology.md`, and a summarised **`## Tools and
Technology`** section in `02-Planning/Project-Management-Plan.md` (a short summary pointing to
the full deliverable — the Communications step reads this).

---

## Section 1 — Product Environment

The environment the **product** is built for and runs in. Capture, for each item, what it is,
who provides/owns it, and any version/constraint that matters.

- **Hardware** — servers, devices, network, on-prem vs cloud, hosting/infrastructure the
  product depends on.
- **Software** — platforms, operating systems, runtimes, databases, third-party components,
  licences the product is built on or integrates with.
- **Facilities** — physical or virtual environments the product needs: data centres, test
  labs, environments (dev / test / staging / production), sites.

## Section 2 — Operating Environment

The tools the **team and project** use to operate and deliver. Capture the named tool, its
owner, access/permission notes, how it's used, whether it must be procured, and whether
Claude should connect to it. Ask about every category; mark any that does not apply **N/A**.

| Category | What it covers |
|---|---|
| Project and backlog tracking | Task / activity tools: tasks, sprints, backlog |
| Wiki and specs | Shared knowledge, specifications, decisions |
| Document repository | System of record and its permission groups/tiers |
| Communications | Meeting platform (for example Microsoft Teams, Google Meet): calls, demos, recordings, transcripts; and any separate or local recording tool (for example Meetily) |
| Email | Formal client-facing and internal mail |
| Messaging | Chat and channels |
| Version control | Source control (git), repositories, branching |
| Bugs / defects | Defect tracker and workflow |
| Test scripts | Where test cases and scripts are written and tracked |
| Automated test | Test automation frameworks and where results appear |
| Deployment and pipelines | Build, release, CI/CD, environments |
| Code editors | Editors and development environments |
| AI coding assistants | Which assistants, and what code and data they may see |
| AI agent support | Other AI assistant tooling (for example Claude) |
| Security | Scanning, secrets management, access and monitoring |
| Engineering analytics | Delivery, quality and flow measures |
| Design tools | Interface, graphic and diagram design |
| CRM | Customer system of record |
| Finance system | Billing, invoicing, cost and effort tracking |

Check each choice against `02-Planning/Security-Requirements.md`, if it exists.

**When tools become available.** Ask which tools already exist.
- **Planning:** tools needed to plan, such as the wiki, specs and backlog (and the
  communication tools), can be set up and connected now. Record the set-up date.
- **Executing:** build and release tools, such as code editors and deployment pipelines, are
  not available during planning. They are set up at the beginning of the executing phase
  (`pm-procurement`, then `pm-collaborate` for each person). Do not expect data from them
  before then.

For any other category, ask when it is needed.
Connect Claude with read access unless the user asks for more. Never record
passwords, keys or tokens.

---

## How to run

1. Confirm the **project name**; read the Charter/Profile (`01-Initiating/`) and any existing
   Tools & Technology notes — reuse what's already known rather than re-asking.
2. Walk **Section 1** then **Section 2**, item by item; ask for what you don't know, offer a
   default where the workspace implies one, and let the user confirm/correct.
3. Note anything **to be procured** — flag it so `pm-procurementplanning` can pick it up.
4. Save `02-Planning/Tools-and-Technology.md` using the template below; then write/refresh the
   PMP `## Tools and Technology` summary.
5. Hand back to `pm-planning` — the Communications step (and the Communications Management
   Plan) reads this to confirm the available channels and permission groups.

## Template (`.md`)

```markdown
# Tools & Technology — <Project Name>

## 1. Product Environment
### Hardware
| Item | Description | Owner/Provider | Version / Constraint |
|------|-------------|----------------|----------------------|
### Software
| Item | Description | Owner/Provider | Version / Constraint |
|------|-------------|----------------|----------------------|
### Facilities
| Environment / Facility | Purpose | Owner | Notes |
|------------------------|---------|-------|-------|

## 2. Operating Environment
| Category | Tool | Owner | Access / Permission | How it's used | To procure? | Connect to Claude? | Set up (date) |
|---|---|---|---|---|---|---|---|
| Project and backlog tracking | | | | | | | |
| Wiki and specs | | | | | | | |
| Document repository | | | | | | | |
| Communications (meetings) | | | | | | | |
| Email | | | | | | | |
| Messaging | | | | | | | |
| Version control | | | | | | | |
| Bugs / defects | | | | | | | |
| Test scripts | | | | | | | |
| Automated test | | | | | | | |
| Deployment and pipelines | | | | | | | |
| Code editors | | | | | | | |
| AI coding assistants | | | | | | | |
| AI agent support | | | | | | | |
| Security | | | | | | | |
| Engineering analytics | | | | | | | |
| Design tools | | | | | | | |
| CRM | | | | | | | |
| Finance system | | | | | | | |

*Version | Date | Author | Status*
```

---

## Run log

Every run appends a row to **`_process/pm-operations-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-operations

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

---

## Notes on judgement

- **Runs before communications.** The communications plan can only rely on tools that exist —
  define them here first.
- **Two environments, kept apart.** The product environment (what the product runs on) is not
  the operating environment (how the team works) — don't merge them.
- **Name real tools, flag gaps.** Where a tool isn't chosen yet, mark it *to procure* and route
  it to `pm-procurementplanning`; don't invent one.
- **The document repository defines who sees what.** Capture its permission tiers — the
  communications plan tags every artefact against them.
