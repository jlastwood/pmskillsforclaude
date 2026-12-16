---
name: "pm-onboarding"
description: "Onboard all project resources — people and materials — onto the project Roster, the single live team artefact for communications, task assignment and meetings. For a person: capture name (First name + last initial; (Client) for client members), team membership (Core/Internal/External/Client/Other), status, role and deliverables, commitment (start/end dates, availability %), time zone, native language, vacation calendar, project email and notes. For a material: capture equipment, software, licences, environments and facilities in the Materials & Assets register. The Roster lives in 03-Executing; Inactive changes go to pm-offboarding. Use when the user says 'onboard', 'onboarding', 'add someone to the team', 'add a team member', 'new joiner', 'add to the roster', 'set up the roster', 'onboard a resource', 'onboard equipment/a licence/an environment', or 'who is on the team'."
---

# PM — Onboarding (Team Roster & Materials)

Onboards **all project resources — people and materials** — and records them on the
project **Roster**, a **live artefact** in `03-Executing` that the team relies on every day for
**communications, task assignment, and meetings**. This skill *adds and maintains* entries;
**pm-offboarding** flips a person to **Inactive** and hands their work over.

**Where it lives.** People: `03-Executing/Team-Roster.md` — the project's single team roster
(the file other skills refer to as the "team roster" / `TEAM_ROSTER.md`, and the single source
of project contact details for `pm-redact`, `pm-statusreport`, `pm-acceptance`, `pm-communication`).
Materials: `03-Executing/Materials-and-Assets-Register.md`.

## Always first — ensure the Roster exists

At the **start of every run**, check whether `03-Executing/Team-Roster.md` is present. If it is
missing, create it from the **Roster template** below before doing anything else, and tell the
user you created it. Do the same for `03-Executing/Materials-and-Assets-Register.md` the first
time a material is onboarded.

## Show your work

- Announce the mode and who/what is being onboarded on its own line, e.g.
  `▶ Onboard person — Janet L. (Project Manager)` or `▶ Onboard material — Test environment`.
- Call out the sub-step (e.g. "Mapping role to Roles & Responsibilities…", "Resolving commitment %…").
- After writing, confirm what changed and where, e.g.
  `✓ Added Janet L. to 03-Executing/Team-Roster.md (Active, 40%)`, and name the next step.

---

## Mode A — Onboard a person

**Inputs**
- Who is joining (name, role) — from the user, a meeting/email (offer to pull from the read connector), or the resource plan.
- `02-Planning/Roles-and-Responsibilities.md` and `02-Planning/Responsibility-Assignment-Matrix.md` (RACI) — to map the role and the deliverables they own/contribute to.
- The person's commitment, location, language, vacation calendar, and project email.

**Capture every field (ask only for what's missing; infer sensible defaults and confirm):**

1. **Identification** — **First name + last initial** (e.g. `Janet L.`). If two people collide,
   add a second initial or a short qualifier. **If the person is on the client's team, put
   `(Client)` after their name** — e.g. `David S. (Client)`.
2. **Team membership** — one of **Core team / Internal team / External / Client team / Other**.
   (Core = the day-to-day delivery team; Internal = same company, supporting; External =
   supplier/freelancer/agency; Client = the customer's people; Other = anything else — name it.)
3. **Status** — **Active** on joining. (Only pm-offboarding sets **Inactive**.)
4. **Role** — map to a role in `02-Planning/Roles-and-Responsibilities.md`. If the role isn't
   there, note it and suggest adding it (a role should map to work).
5. **Deliverables / work packages** — which deliverables they contribute to, taken from the
   RACI (`Responsible`/`Accountable` rows) and the WBS. List the specific work, not "various".
6. **Commitment** — **start date** and **end date**, and **availability as a % of a full work
   week** with the approximate **hours/month** it implies. Convention: **100 % = full-time**
   (~40 h/week ≈ **~173 h/month**); pro-rata below that — e.g. **2 days/week = 40 % ≈ 16 h/week
   ≈ ~69 h/month** (this matches the cost-management allocation factor). Record the **%** as the
   primary figure and show the derived hours/month.
7. **Time zone (country)** — the country/zone they work from (drives meeting windows).
8. **Native language** — only record it **if other than English**; otherwise leave blank.
9. **Vacation calendar (country)** — the country whose **public-holiday calendar** applies to
   them (so planned non-working days are visible to scheduling and meetings).
10. **Project email** — the email address to use for them **on this project**. This is the
    contact `pm-redact`, `pm-communication`, and `pm-acceptance` resolve by first-name +
    last-initial — the Roster is the single source, so it isn't printed into other deliverables.
11. **Availability notes** — anything else that affects when they can work: **dated vacations**
    ("on vacation 12–23 Aug"), part-week patterns (which days), notice periods, secondments,
    or shared allocation with other projects.

**Process**
1. Ensure the Roster exists (create from template if not).
2. Capture the fields above; map role and deliverables against Roles & Responsibilities / RACI.
3. Add (or update) the person's row; keep the identification key consistent with `pm-redact`
   and the Project Glossary (first-name + last-initial).
4. Show the row for the user to confirm; on confirmation, save and update the version footer.

**Output** — updated `03-Executing/Team-Roster.md`.

---

## Mode B — Onboard a material / asset

Materials are the non-human resources the project needs: **hardware/equipment, software,
licences, environments, facilities, and data/access**. They cross-reference the Tools &
Technology section (`pm-operations`) and anything procured (`pm-procurementplanning`).

**Capture per asset:** a short **ID**, **type** (Hardware / Software / Licence / Environment /
Facility / Data-access / Other), **name/description**, **assigned to** (a Roster person or a
role, or "shared/team"), **status** (Active / Retired), **owner**, **provisioned date** and
**end/expiry** (licence renewal, environment tear-down), **source** (internal / procured — link
to `pm-operations` or the procurement item), and **notes**.

**Process** — ensure `03-Executing/Materials-and-Assets-Register.md` exists (create from
template on first use); add/update the asset row; confirm and save.

**Output** — updated `03-Executing/Materials-and-Assets-Register.md`.

---

## How the Roster is used (why it's live)

- **Communications** (`pm-communication`, `pm-redact`) — the single source of who's on the
  team and their project email/contact; drives distribution lists and stakeholder comms.
- **Task assignment & meetings** (`pm-executing`) — standups, planning, and delivery assign
  work only to **Active** people, respecting each person's **%/hours**, **time zone**, and
  **vacation** so no one is over-committed or scheduled while away.
- **Status reporting** (`pm-statusreport`) — reads the roster for the PM/assignees and to show
  team capacity.
- **Acceptance** (`pm-acceptance`) — uses the **team membership** flag to route sign-off
  (client vs internal, external recipients get an email).
- **Offboarding** (`pm-offboarding`) — sets a person **Inactive**, closes their end date, and
  transfers open work to another Active person.

Keep the Roster current: onboarding a joiner, changing a commitment %, or a new dated vacation
should be reflected the same day, since the team plans against it.

---

## Roster template (`03-Executing/Team-Roster.md`)

```markdown
# Team Roster — <Project Name>

The single, live team roster — used for communications, task assignment, and meetings.
Identification is **First name + last initial**; client members show **(Client)**.
Commitment is a **% of a full work week** (100 % ≈ 40 h/week ≈ ~173 h/month).
The Roster is the single source of project contact details (resolved by first-name + last-initial).

| ID (First L.) | Team (Core/Internal/External/Client/Other) | Status (Active/Inactive) | Role | Deliverables / Work packages | Commitment % | ~Hours/month | Start | End | Time zone (Country) | Native language (if not English) | Vacation calendar (Country) | Project email | Availability notes (dated vacations, patterns) |
|---------------|--------------------------------------------|--------------------------|------|------------------------------|--------------|--------------|-------|-----|---------------------|----------------------------------|-----------------------------|---------------|-----------------------------------------------|
| Janet L. | Core | Active | Project Manager | Project mgmt, reporting | 40% | ~69 | 2026-08-17 | 2026-12-18 | UK | | UK | jlastwood@… | Mon–Tue; on vacation 12–23 Oct |

*Version | Date | Author | Status*
```

## Materials & Assets template (`03-Executing/Materials-and-Assets-Register.md`)

```markdown
# Materials & Assets Register — <Project Name>

Non-human project resources — hardware, software, licences, environments, facilities, data/access.
Cross-references Tools & Technology (pm-operations) and procurement items (pm-procurementplanning).

| Asset ID | Type (Hardware/Software/Licence/Environment/Facility/Data/Other) | Name / Description | Assigned to (Roster ID / role / shared) | Status (Active/Retired) | Owner | Provisioned | End / Expiry | Source (Internal / Procured — link) | Notes |
|----------|------------------------------------------------------------------|--------------------|-----------------------------------------|-------------------------|-------|-------------|--------------|-------------------------------------|-------|
| AST-001 | Environment | UAT test environment | shared/team | Active | Tech Lead | 2026-08-20 | 2026-12-31 | Internal (see Tools & Technology) | |

*Version | Date | Author | Status*
```

---

## Run log

Every run appends a row to **`_process/pm-onboarding-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-onboarding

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

`pm-maturityassessment` scores **9.3 Acquire Resources** from these rows — a run with no row counts as manual work, however good its output.

---

## Notes on judgement

- **One roster, kept live.** There is a single team roster; don't fork copies into other
  documents — other skills reference this file.
- **Identification is consistent.** First-name + last-initial everywhere, matching `pm-redact`
  and the Project Glossary; `(Client)` marks client-team people.
- **Commitment is a %, hours are derived.** Record the % of a full week as the primary figure;
  show the ~hours/month it implies so capacity and cost line up (100 % ≈ ~173 h/month).
- **Every role maps to work.** Tie each person to real deliverables/work packages via Roles &
  Responsibilities and the RACI — don't onboard someone with nothing to own.
- **Contacts stay in the roster.** The project email lives here only; deliverables reference the
  person by first-name + last-initial and resolve the contact here.
- **Status is Active on join.** Inactivation is `pm-offboarding`'s job, never a silent edit.
