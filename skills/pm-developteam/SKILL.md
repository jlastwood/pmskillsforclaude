---
name: "pm-developteam"
description: "Develop Team (PMBOK 9.4) — turn a list of assigned resources into a working team. Reads the Resource Management Plan (roles, RACI, tiers, the planned development and performance approach), the Communications Management Plan (channels, permission groups, cadence) and the Procurement Management Plan (which resources are contracted, and on what terms), then agrees the Team Operating Agreement: ground rules, working hours across time zones, decision rights, escalation, definition of done, and how internal, client and contracted people work as one team. Identifies skill gaps against the RACI and plans training. Assesses team performance each phase. Calls pm-onboarding for joiners and pm-offboarding for leavers so the Roster stays the source of truth. Produces deliverables in 03-Executing. Runs under pm-runcontroller."
---

# PM — Develop Team (pm-developteam)

Runs **PMBOK 9.4 Develop Team** — the process that turns a set of assigned resources into a team
that can actually deliver together. It sets the **ground rules and working agreement**, closes
**skill gaps**, and **assesses team performance** each phase.

**Outputs (in `03-Executing/`):** `Team-Operating-Agreement.md`, `Team-Performance-Assessment.md`.

**It never edits the Roster directly.** Joiners go through **`pm-onboarding`**, leavers through
**`pm-offboarding`** — `03-Executing/Team-Roster.md` stays their single source of truth.

## Where this sits — not the same as pm-manageteam

| Skill | Question it answers |
|---|---|
| `pm-resourceplan` (Planning) | **Who do we need?** Roles, tiers, RACI, and the *planned* development and performance approach. |
| **`pm-developteam`** (this) | **How do we work together?** Ground rules, skills, cohesion, performance — the *execution* of what the Resource Management Plan proposed. |
| `pm-manageteam` (Executing) | **What is happening this phase?** The recurring cadence — standups, planning, demos, and the status/quality reporting around them. |
| `pm-onboarding` / `pm-offboarding` | **Who is on the team right now?** Roster maintenance. |

Run **`pm-developteam` once at team formation**, then **re-run per phase** for the performance
assessment and whenever the team composition changes materially.

## Show your work

Narrate each step, e.g. `▶ Step 3 — Agree the Team Operating Agreement`, and confirm what changed,
e.g. `✓ Step 4 — Skill gaps · 2 gaps against the RACI · training planned for both`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It **loads or creates the run-log at
`_process/pm-developteam-run-log.md`, pre-seeded with every step below as `Pending`, and updates
each row to `Done` / `Skipped` / `Failed` with the output path and timestamp as the run
proceeds** — written even if the run is abandoned part-way, and the evidence
`pm-maturityassessment` scores from. **A process executed without a run-log row scores as
"Manual" no matter how good its output is.** It also decides the run mode (only-not-done /
from-first / from-step N / rerun N).

**The steps the controller drives:** Step 1 Read the plans · Step 2 Confirm the team is current ·
Step 3 Team Operating Agreement · Step 4 Skills & training · Step 5 Team performance assessment ·
Step 6 Log the run.

---

## Step 1 — Read the three plans

**Inputs**
- `02-Planning/Resource-Management-Plan.md` `[folder: 02-Planning/Resource-Management-Plan.md] [required]`
- `02-Planning/Roles-and-Responsibilities.md`, `Responsibility-Assignment-Matrix.md` `[folder: 02-Planning/Responsibility-Assignment-Matrix.md]`
- `02-Planning/Communications-Management-Plan.md` `[folder: 02-Planning/Communications-Management-Plan.md] [required]`
- `02-Planning/Procurement-Management-Plan.md` `[folder: 02-Planning/Procurement-Management-Plan.md]`
- `03-Executing/Team-Roster.md` `[folder: 03-Executing/Team-Roster.md] [required]`
- `01-Initiating/Project-Profile.md` — delivery approach, cadence, country `[folder: 01-Initiating/Project-Profile.md]`
- `02-Planning/Quality-Management-Plan.md` — the Definition of Done the team works to `[folder: 02-Planning/Quality-Management-Plan.md] [simulate]`

| Plan | What to take from it |
|---|---|
| **Resource Management Plan** | The four **tiers** (Core / Internal / Client / External), the roles and the **RACI**, and the *Staffing, Development & Physical Resources* section — the **team-development and resource-performance approach that was planned**. This skill executes that section; if it is blank, say so and agree it here. |
| **Communications Management Plan** | The **channels and permission groups** (Users/Experts · Core team · Stakeholders), the per-cycle rhythm, escalation routes, and time zones. **Ground rules must match the plan, not invent a parallel set** — if the team needs a different channel, change the plan through it, not around it. |
| **Procurement Management Plan** | **Which resources are contracted rather than employed**, and on what terms — scope of their engagement, notice, deliverable obligations, and any constraint on how they can be directed. A contracted specialist is managed through their agreement; you cannot simply reassign them the way you can an internal team member. |
| **Team Roster** | Who is actually Active, their commitment %, hours/month, time zone, native language, and vacation. This is the reality the agreement has to work with. |

**Output:** the three plans read; the planned development approach extracted (no file written).

---

## Step 2 — Confirm the team is current

The agreement is written for the people actually on the project.

1. Compare the **Roster** against the **RACI** and the Resource Management Plan's role list.
2. Flag: a RACI role with **no Active Roster row** (a gap — the work has no owner); a Roster row
   with **no RACI role** (unclear why they are on the project); anyone whose **commitment end date**
   falls inside the phase being planned.
3. **Ask the user** whether to run **`pm-onboarding`** for joiners or **`pm-offboarding`** for
   leavers. Hand off, then return here once the Roster is updated.
4. **Do not edit the Roster in this skill** — even to correct an obvious error. Route it through
   the owning skill so the change is logged there.

**Output:** a current Roster confirmed against the RACI (no file written by this step).

---

## Step 3 — Agree the Team Operating Agreement

The core deliverable: how this specific team works together. Draft it with the user, then save.

Cover each of these — and take the default from the Communications Plan wherever one exists:

1. **Working hours & time zones** — each tier's working pattern, the **overlap window** when
   everyone is reachable, and the expectation outside it. With a distributed team this is the
   single most useful line in the document.
2. **Channels** — from the Communications Plan: internal coordination, formal client channel,
   document store and its permission groups. **Which channel is used for what**, and expected
   response times per channel.
3. **Ceremonies** — the standing meetings and their purpose, matching the cadence in the
   Communications Plan. `pm-manageteam` schedules them; this records what they are *for* and what
   good attendance looks like.
4. **Decision rights** — who decides what without escalating. Name the limit explicitly (e.g. the
   Delivery PM has no budget authority; scope and cost go to the CAB). Decisions are recorded via
   `pm-decisions`.
5. **Escalation** — the route and the trigger. When does something stop being a team problem?
6. **Definition of Done** — from the Quality Management Plan, restated so the team works to one
   bar. If no QMP exists yet, note that the DoD is provisional.
7. **Working with the client tier** — Client SMEs and users are usually **part-time**. Record their
   real availability, how requests are made of them, and the notice they need. Treating client
   resources as always-available is a standard cause of slippage.
8. **Working with contracted resources** — from the Procurement Plan: what they are engaged to
   deliver, how they are directed, and what must go through their agreement rather than a
   conversation.
9. **Language & inclusion** — the working language, plus any Roster row with a different native
   language: agree that written summaries follow meetings, and that the Project Glossary is the
   shared reference for terms.
10. **Ground rules** — a short, concrete list the team actually agrees to. Six to ten lines, not
    twenty platitudes.

> **Write it with the team, not for them.** An operating agreement imposed by the PM is a document;
> one the team agreed is a norm. Where the user is drafting alone, mark it **Draft — for team
> review at kickoff** rather than presenting it as agreed.

**Output:** `03-Executing/Team-Operating-Agreement.md`.

---

## Step 4 — Skills & training

1. **Map required skills to the RACI** — for each work package, what capability does it need?
2. **Compare against the Roster** — who holds each capability, and where is it thin (a capability
   resting on **one person** is a risk, not just a gap).
3. **Identify gaps** across three kinds: **capability not present**, **capacity too thin**
   (single point of failure), and **product/domain knowledge** the team needs for this project.
4. **Plan the response** per gap — training, pairing/shadowing, a contracted specialist (route to
   `pm-procurementplanning`), or accept and mitigate.
5. **Raise the significant ones as risks** via `pm-riskmanagement` — a single-point-of-failure
   capability on the critical path belongs in the register, not just in a training table.
6. Record training with an owner and a **date**; training with no date does not happen.

**Output:** the Skills & Training section of `Team-Operating-Agreement.md`.

---

## Step 5 — Team performance assessment

Run at each phase end, or when the team changes materially. Assess the **team**, not individuals —
individual performance is a line-management matter and does not belong in a project artefact.

Assess and record, each with evidence rather than impression:

- **Delivery** — did the team meet its work-package commitments? (from `pm-statusreport`)
- **Quality** — defect and rework trend, DoD adherence (from `pm-qualityreport`)
- **Ceremony health** — are the standing meetings doing their job, or being skipped?
- **Decision throughput** — are decisions being made and recorded, or drifting? (`pm-decisions`)
- **Cohesion & communication** — is work flowing across tiers, or stopping at the boundary between
  internal, client and contracted people?
- **Availability reality** — did the commitment percentages in the Roster hold? Where they did not,
  that is a planning input, not a complaint.
- **Ground-rule adherence** — which rules from Step 3 are actually being followed.

For each: **what improved, what did not, and one action with an owner.** Improvement actions go to
`03-Executing/Process-Improvement-Log.md`; anything that changes the team's shape goes back through
`pm-onboarding` / `pm-offboarding`; anything affecting the plan goes to `pm-changecontrol`.

**Output:** `03-Executing/Team-Performance-Assessment.md` — one dated section per assessment,
appended rather than overwritten, so the trend is visible.

---

## Step 6 — Log the run

- Confirm `pm-runcontroller` closed out `_process/pm-developteam-run-log.md`.
- Note in the chat summary: the ground rules agreed, any **skill gap raised as a risk**, any
  onboarding/offboarding handed off, and the improvement actions raised with their owners.
- Tell the user when to re-run — at the next phase end for the performance assessment.

---

## Completion checklist

- [ ] `pm-runcontroller` called at start; `_process/pm-developteam-run-log.md` written with a row per step
- [ ] Resource, Communications and Procurement plans read; the **planned** development approach extracted from the Resource Management Plan (or agreed here if blank)
- [ ] Roster reconciled against the RACI; joiners/leavers routed to `pm-onboarding` / `pm-offboarding`; **Roster not edited by this skill**
- [ ] **Team Operating Agreement** saved — working hours and overlap window, channels, ceremonies, decision rights, escalation, Definition of Done, client-tier availability, contracted-resource handling, language, ground rules
- [ ] Ground rules **consistent with the Communications Management Plan**, not a parallel set
- [ ] Contracted resources handled per the **Procurement Management Plan**, not directed informally
- [ ] Skill gaps mapped against the RACI; single-point-of-failure capabilities **raised as risks**; training has owners and dates
- [ ] **Team Performance Assessment** saved with evidence, appended not overwritten; one action per finding with an owner
- [ ] Improvement actions logged to `03-Executing/Process-Improvement-Log.md`
- [ ] Marked **Draft — for team review** if the agreement was drafted without the team

## Notes on judgement

- **The Roster is owned elsewhere.** Every change goes through `pm-onboarding` or
  `pm-offboarding`, or the team record quietly forks.
- **Ground rules must match the Communications Plan.** Two documents describing different channels
  is worse than one describing none.
- **A contracted resource is not an internal one.** What they do is governed by their agreement;
  redirecting them is a procurement conversation, not a team one.
- **Client resources are part-time.** Build the agreement around their real availability, not the
  availability the plan would prefer.
- **Assess the team, not the person.** Individual performance belongs to line management.
- **A capability held by one person is a risk.** Put it in the register, not just the training table.
