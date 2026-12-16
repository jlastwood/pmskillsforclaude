---
name: "pm-communication"
description: "Run Plan Communications Management interactively — a chained sub-skill of pm-planning that turns the stakeholder register/engagement needs, the tools & technology section, the delivery methodology, and the resource plan into a single Communications Management Plan (with the rationale for winning and keeping stakeholder engagement), then breaks the plan's recurring communications into schedulable work items and sets the meeting/monitoring protocol (agendas, transcripts, attendance, talk-time, sentiment). Produces a Markdown deliverable in 02-Planning. Use when the user says 'plan communications', 'communications management plan', 'communication plan', 'how will we communicate', 'stakeholder communications', or when pm-planning reaches the Communications knowledge area."
---

# PM — Plan Communications Management (pm-communication)

A **chained sub-skill of `pm-planning`**. It runs the PMBOK process **10.1 Plan Communications Management** — deciding *who* needs *what* information, *when*, *through which channel*, *from whom*, and *why* — and produces a **single Communications Management Plan document**. Unlike most subsidiary plans it is normally run **once** during planning; its output then **feeds two downstream jobs**: (1) the recurring communications become **schedulable work items** that `pm-executing` books and runs on the designed cadence, and (2) the **monitoring protocol** (agendas, transcripts, attendance, talk-time, sentiment) governs how those communications are captured and measured in `pm-monitoring` / `pm-transcripts`.

It is invoked in two ways:

1. **From Planning (chained)** — `pm-planning` calls it when work reaches the **Communications** knowledge area (after the Stakeholder Register and, ideally, after the resource plan and the tools & technology decisions exist).
2. **Directly** — the user asks for a communications plan for an already-initiated project.

Reference: PMBOK® Guide 6th Ed. process **10.1 Plan Communications Management**; *A Project Manager's Book of Forms, 2nd Ed.* (Snyder / Wiley), **Form 2.30 Communications Management Plan**.

## Delivery-context assumptions

Unless the inputs say otherwise, plan for this operating context and state it explicitly in the plan:

- **Delivery model:** **hybrid and iterative** — a governed backbone (charter, baselines, stage gates) with iterative delivery cycles inside it. Communications are organised **per cycle** (cycle kickoff → build → demo/review → decision/sign-off) rather than as a single end-of-project reveal.
- **Delivery medium:** **documents and live demonstrations combined** — written artefacts (plans, specs, decision records, status) carry the durable record; **live demos/reviews** carry validation and sign-off. Every live demo is backed by a document, and every document that needs a decision is walked through live at least once.
- **Distribution:** **resources are not co-located** — async-first. Written and recorded communication is the default; synchronous time is reserved for demos, decisions, and unblocking. Assume mixed time zones and no reliance on hallway/corridor coordination.
- **Internal team channel:** **Claude / Cowork** is the internal team's working-communication and coordination tool (task threads, summaries, drafting, coordination). Formal client-facing communication still goes through the agreed external channels (email/Teams meetings) named in the plan.
- **Document sharing:** a **shared storage** with **permission groups** governs who sees what. Assume **three tiers** unless told otherwise:
  - **Users / Experts** — SMEs and end-user representatives contributing content; access to working and shared material relevant to their area.
  - **Core team** — the delivery team; access to working, internal, and shared material.
  - **Stakeholders** — client decision-makers and sponsors; access to the **shared/published** tier only (approved, client-facing artefacts), not internal working material.
  Every communication artefact in the plan is tagged with the group(s) that may see it.

If any assumption is wrong for this project, capture the correction in Step 1 and reflect it throughout — do not silently keep the default.

## Show your work

Narrate the sequence so the user always knows where they are:
- Announce each step on its own line, e.g. `> Step 2 - Draft the Communications Management Plan`.
- As you work, call out the sub-step (e.g. "Now mapping the stakeholder groups to their information needs...").
- After writing, confirm what changed and where, e.g. `Saved 02-Planning/Communications-Management-Plan.md`, then name the next step or hand-off.

---

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`** (the PM run controller). It loads/creates the run-log at `_process/pm-communication-run-log.md`, decides the run mode (only-not-done / from-first / from-step N), narrates step start/finish, and resolves each step's inputs (folder -> connector -> simulate -> ask-30s -> skip) so the process can run start-to-finish unattended. Honor any run parameter passed in (e.g. "rerun step 3"). This skill's steps below are the ordered step list the controller drives.

---

## Inputs

Gather these before drafting. Offer to pull any of them from the read connector (email / Teams / SharePoint) rather than asking the user to retype, and confirm the **project name** first.

- **Stakeholder Register / analysis** — `01-Initiating/Stakeholder-Register.md` (who the stakeholders are, their roles, influence/interest, and which permission group they map to). The primary input — every communication is aimed at someone here.
- **Stakeholder engagement needs** — `02-Planning/Stakeholder-Management-Plan.md` (current vs. desired engagement level per stakeholder). Communications are the instrument that moves engagement from current to desired; read this so the plan's cadence and content are pointed at the actual gaps. **Call `pm-stakeholder` (Pass 4 — Engagement strategy)** to define the engagement strategy per stakeholder and link each to the communications that deliver it; the communications named there become the entries this plan schedules.
- **Tools & technology** — the Tools and Technology section of `02-Planning/Project-Management-Plan.md` (or the profile). Confirms the available channels: Claude/Cowork for internal work, the meeting platform (e.g. Teams), the shared storage and its permission groups, email. The plan must only rely on tools that actually exist.
- **Delivery methodology / approach** — the delivery-approach/methodology statement (hybrid + iterative; documents + live demos; distributed team). Drives the per-cycle communication rhythm.
- **Resource Management Plan** — `02-Planning/Resource-Management-Plan.md` and the RACI/Roles docs (who owns communications, who presents demos, who is required at which meeting, time-zone spread, availability). Drives owners, required-attendee lists, and realistic cadence.
- **Project Charter** — `01-Initiating/Project-Charter.md` (objectives, milestones, governance) for reporting cadence and escalation.

If an input is missing, note the gap and proceed with what exists — mark any resulting field *To be confirmed* rather than inventing it.

---

## How to run this skill

1. **Call `pm-runcontroller`** (above); confirm the **project name**; check whether `02-Planning/Communications-Management-Plan.md` already exists — never overwrite silently, offer to update.
2. **Step 1 — Communications requirements analysis.** Map stakeholder groups to their information needs, confirm channels/permission groups, and confirm (or correct) the delivery-context assumptions.
3. **Step 2 — Draft the Communications Management Plan** (single document), including the **engagement rationale** — *why* this cadence and these channels will get and keep stakeholders engaged. Show the draft and **ask the user to confirm or edit** before saving.
4. **Step 3 — Turn recurring communications into work items** so `pm-executing` can schedule them on the designed cadence.
5. **Step 4 — Update the PMP `## Communications` section.**
6. **Step 5 — Record the monitoring protocol** (agendas, transcripts, attendance, talk-time, sentiment, success metrics) so `pm-monitoring` / `pm-transcripts` run to an agreed method.
7. **Close** — confirm the artifacts and hand back to `pm-planning`.

For the process: **Inputs -> Requirements analysis -> Plan -> Work items -> PMP/monitoring set-up.**

---

## Step 1 — Communications requirements analysis

**Knowledge area:** Communications Management. **Process:** 10.1 Plan Communications Management. **Form:** 2.30.

**Purpose:** Establish *who needs what*, so the plan targets real information needs rather than a generic report list. Over-communicating wastes the team; under-communicating loses stakeholders — the analysis finds the right level.

**Process steps** — decide and record each with the user:

1. **List the audiences by permission group.** For each stakeholder (from the register), place them in a group — **Users/Experts**, **Core team**, or **Stakeholders** (client decision-makers/sponsors) — and note time zone and preferred channel. Where a stakeholder spans groups, record the highest-access group they belong to.
2. **Capture each audience's information need.** What decision or action does this communication enable for them? (e.g. sponsors need cycle outcomes + decisions to sign off; SMEs need upcoming-cycle scope to prepare inputs; core team needs daily coordination.) Tie the need to the **engagement gap** from the Stakeholder Management Plan where one exists.
3. **Confirm the channels and tools.** Internal coordination on **Claude/Cowork**; live demos/reviews and formal client meetings on the agreed meeting platform; durable artefacts on the **shared storage** under the correct permission group; escalations by the named route. Only use tools confirmed in the Tools & Technology input.
4. **Confirm or correct the delivery-context assumptions** (hybrid+iterative, documents+demos, distributed, three permission groups). Note any correction.
5. **Note the communication constraints & assumptions** — time-zone spread, language standard (from the Project Glossary), confidentiality/permission-group boundaries, any client-mandated channel or reporting format.

At the end, **play back the audience → need → channel → group map** for confirmation before drafting.

---

## Step 2 — Draft the Communications Management Plan (single output)

**Purpose:** Document *how* communication will run for this project — the audiences, the per-cycle rhythm, the channels and permission groups, the owners, the monitoring protocol, the success measures, and the **rationale for getting and maintaining stakeholder engagement** — as one PMBOK-structured document.

**Process steps** — build each section with the user, then show the draft and, on confirmation, save to `02-Planning/Communications-Management-Plan.md`.

**Communications Management Plan template (`.md`):**

```markdown
# Communications Management Plan - <Project Name>

**Process:** 10.1 Plan Communications Management · **Form:** 2.30
**Delivery approach:** Hybrid + iterative — documents and live demonstrations combined; distributed (non-co-located) team.
**Sources:** Stakeholder Register · Stakeholder Management Plan · Tools & Technology · Delivery methodology · Resource Management Plan · Charter
**Internal team channel:** Claude / Cowork. **Formal client channel:** <meeting platform / email>. **Document store:** <shared storage> with permission groups: Users/Experts · Core team · Stakeholders.

## 1. Purpose & Communication Objectives
Why this plan exists and what "good communication" looks like for this project: the right information, to the right group, at the right time, to enable timely decisions and sign-offs and to keep every group engaged through the delivery cycles.

## 2. Engagement Rationale — getting and maintaining stakeholder engagement
The reasoning behind the cadence and channels below — *why* they will win engagement at the start and *keep* it through delivery. Cover at least:
- **Show working software/deliverables early and often.** In an iterative model, a **live demo each cycle** gives stakeholders something concrete to react to; visible progress is the strongest driver of continued attention and trust. Documents alone rarely hold a distributed audience — the demo earns the meeting, the document preserves the decision.
- **Make participation low-cost for a distributed audience.** Async-first (written summaries, recorded demos, published artefacts on the shared store) lets non-co-located and multi-time-zone stakeholders stay current without attending everything live; synchronous time is reserved for decisions and demos, so the meetings people *are* asked to attend are the ones that matter.
- **Close the loop on every input.** Questions, decisions, and change requests raised in a meeting are logged and answered visibly (decision log / change register / meeting summaries). Stakeholders stay engaged when they can see that what they said was acted on — a parked question that resurfaces unanswered is the fastest way to lose a sponsor.
- **Right-size by group.** Sponsors get outcomes and decisions, not build detail; SMEs get the upcoming scope they must feed; the core team gets working coordination. Matching depth to each group's information need (Step 1) prevents both disengagement (too little) and fatigue (too much).
- **Tie cadence to the decision rhythm.** Communications are timed so that a decision or sign-off is *ready* when the cycle needs it, keeping the client on the critical path rather than blocking it.
State the specific engagement gaps this plan is closing (from the Stakeholder Management Plan) and how each is addressed.

## 3. Communication Matrix (audience → need → what → when → how → owner → group)
| ID | Audience / Stakeholder | Permission group | Information need (decision/action it enables) | Communication (artefact/meeting) | Frequency / trigger | Channel & tool | Owner / Sender | Format |
|----|------------------------|------------------|-----------------------------------------------|----------------------------------|---------------------|----------------|----------------|--------|
| C-01 | Sponsor / client decision-makers | Stakeholders | Approve cycle outcomes; sign off deliverables | Cycle demo + review; decision record | Each delivery cycle | Live meeting + published summary | PM | Live demo + doc |
| C-02 | SMEs / end-user reps | Users/Experts | Prepare inputs for upcoming cycle | Upcoming-scope brief | Start of each cycle | Shared store + Cowork | PM / Lead | Doc |
| C-03 | Core delivery team | Core team | Day-to-day coordination & unblocking | Standup / working thread | Daily / continuous | Claude / Cowork | Team | Async + short sync |
| C-04 | Sponsor + core team | Stakeholders + Core | Overall health, risks, decisions | Status report | Weekly | Published to shared store | PM | Doc |
<add rows per audience; every row names a permission group and a real tool>

## 4. Per-Cycle Communication Rhythm (hybrid + iterative)
The repeating pattern applied to each delivery cycle, combining documents and live demos:
1. **Cycle kickoff** — upcoming scope/goals brief to Users/Experts + Core team (doc on shared store; Cowork thread).
2. **In-cycle coordination** — Core team on Claude/Cowork (async-first; short syncs to unblock).
3. **Cycle demo / review** — live demonstration to Stakeholders of what was built, backed by a written pack.
4. **Decision / sign-off** — decisions and acceptances captured in the decision log / acceptance record; the demo pack is published to the Stakeholders tier.
5. **Status** — periodic health/risk/decision report published across cycles.
Note where governance touchpoints (stage gates, steering reviews) overlay the cycle rhythm.

## 5. Channels, Tools & Permission Groups
- **Claude / Cowork** — internal team working communication, coordination, drafting, summaries.
- **<Meeting platform>** — live demos, reviews, decision meetings, formal client sessions (recorded/transcribed per §7).
- **<Shared storage>** — the document system of record. Permission groups and what each may see:
  - **Users/Experts:** working + shared material for their area.
  - **Core team:** working + internal + shared material.
  - **Stakeholders:** shared/published (client-facing, approved) material only.
- **Email** — formal notices, sign-off requests, external escalation.
Every artefact in §3 is tagged with the group(s) permitted to see it; publishing an artefact to the Stakeholders tier is an explicit act, not a default.

## 6. Roles & Responsibilities
| Communication | Owner (sender) | Presenter (for demos) | Required attendees | Approver / Recipient |
|---------------|----------------|-----------------------|--------------------|----------------------|
| Cycle demo/review | PM | <Lead> | <named roles> | Sponsor |
| Status report | PM | — | — | Sponsor + Core |
| Escalation | PM | — | PM + Sponsor | Sponsor |

## 7. Monitoring & Controlling Communications (protocol)
How every project meeting and formal communication is run and captured — see the full protocol in §Step 5 of this skill and executed by `pm-transcripts` / `pm-monitoring`:
- **Book every meeting with a published agenda** tied to the decisions/goals it must produce.
- **Store the full transcript** of each meeting in the **execution meetings folder** (`03-Executing/Meetings/…`, per the workspace directory map).
- **Take attendance**, explicitly noting **required participants who are missing**.
- **Capture speaker talk-times** and **sentiment** per meeting.
- **Keep meetings on-topic** — agenda-anchored; off-agenda items are parked to the relevant log, not chased live.

## 8. Success Metrics
How the communications effort is judged (targets in §Step 5):
- **On-time, planned delivery cycles** — cycles complete on their planned dates (communications didn't become the blocker).
- **Timely client decisions & sign-offs** — decisions/acceptances made within the agreed window of being requested.
- **Focused communications** — meetings stay on their agenda/goals; low off-topic time; parked items logged rather than left open.

## 9. Constraints, Assumptions & Escalation
Time-zone spread and its effect on synchronous scheduling; language standard (Project Glossary); permission-group/confidentiality boundaries; any client-mandated channel or reporting format. Escalation path and trigger thresholds (e.g. red RAG dimension, overdue sign-off, low meeting sentiment).

## 10. Glossary & Language Standard
Written language variant and canonical terms per `03-Executing/Project-Glossary.md`; `pm-transcripts` and `pm-statusreport` resolve names/terms against it.

*Version | Date | Author | Status*
```

**Output:** `02-Planning/Communications-Management-Plan.md` (single document).

---

## Step 3 — Turn recurring communications into schedulable work items

**Purpose:** The plan is designed once; the communications then have to *happen on cadence*. Convert each recurring communication in the matrix (§3) and the per-cycle rhythm (§4) into **work items** so `pm-executing` books and runs them and they appear in the schedule/WBS rather than living only inside the plan.

**Process steps**
1. For each recurring communication, create a work item with: **what, cadence/trigger, owner, required attendees, channel/tool, permission group, and the artefact it produces**. Recurring meetings become a **series task** (the marker `pm-transcripts` updates per occurrence); one-off communications become single tasks.
2. Write these into the workspace's task/work-item structure (the schedule / activity list, or the workspace-collab task files — resolve the live path from the directory map; don't hardcode). Cross-reference each back to its matrix ID (C-0x).
3. Note the scheduling dependency: cycle demos/decisions align to the **delivery-cycle boundaries** in the schedule, so the client is ready to decide when the cycle needs it.
4. Show the list of work items created for confirmation.

**Output:** communication work items added to the schedule/task structure, each tagged with its matrix ID; executed and booked by `pm-executing`.

**Communication work-item block (paste into the task/schedule structure):**

```markdown
### Communication work items (from Communications Management Plan)
| Work item | Matrix ID | Cadence / trigger | Owner | Required attendees | Channel / tool | Permission group | Produces | Type |
|-----------|-----------|-------------------|-------|--------------------|----------------|------------------|----------|------|
| Cycle demo & review | C-01 | Each cycle end | PM | <roles> | <meeting platform> | Stakeholders | Demo pack + decision record | Series |
| Upcoming-scope brief | C-02 | Each cycle start | Lead | SMEs | Shared store + Cowork | Users/Experts | Scope brief | Series |
| Weekly status report | C-04 | Weekly | PM | — | Shared store | Stakeholders + Core | Status report | Series |

*Booked and run in execution by `pm-executing`; each occurrence processed by `pm-transcripts`.*
```

---

## Step 4 — Update the Project Management Plan `## Communications` section

**Purpose:** Keep the integrating document current — the PM plan references each subsidiary plan.

**Process steps**
1. Open `02-Planning/Project-Management-Plan.md` (if it does not exist, note `pm-planning` owns it; create a stub with a `## Communications` heading or hold the summary until it exists — ask the user).
2. Add or refresh a **`## Communications`** section using the block below — a short summary that **points to** the full plan; do not duplicate it.
3. Show the change and save.

**Communications summary block (paste into the PMP):**

```markdown
## Communications

**Approach.** Communications are planned per the Communications Management Plan (process 10.1) for a hybrid + iterative, distributed team — documents and live demonstrations combined, async-first. Internal team channel: Claude/Cowork; document system of record: <shared storage> with Users/Experts, Core team, and Stakeholders permission groups.

**Rhythm.** Per delivery cycle: kickoff brief → in-cycle coordination (Cowork) → live demo/review → decision/sign-off → published status. Recurring communications are scheduled as work items and run in execution.

**Engagement.** Cadence and channels are set to get and keep stakeholders engaged: demo working deliverables each cycle, make participation low-cost for a distributed audience, close the loop on every input, right-size depth per group, and time communications to the client's decision rhythm.

**Monitoring.** Every meeting is booked with an agenda; full transcripts stored in the execution meetings folder; attendance taken (missing required participants flagged); talk-time and sentiment captured. Success = on-time planned cycles, timely client decisions/sign-offs, and focused (on-goal) communications.

**Full plan:** `02-Planning/Communications-Management-Plan.md`. Executed via `pm-executing`, each meeting processed via `pm-transcripts`, controlled via `pm-monitoring`.
```

---

## Step 5 — Record the monitoring & controlling protocol and success metrics

**Purpose:** Communications only deliver value if they are captured and measured consistently. Record the protocol here so `pm-monitoring` / `pm-transcripts` run every meeting the same way, and define the targets the plan is judged against.

**Meeting & communication protocol** (referenced from plan §7, executed by `pm-transcripts`):
1. **Book with an agenda.** No meeting without a published agenda that names the decisions/goals it must produce and the required attendees. The agenda is the on-topic anchor.
2. **Store the full transcript.** Every meeting's verbatim transcript is saved to the **execution meetings folder** — `03-Executing/Meetings/` (client-facing vs. internal sub-folders per the workspace directory map). The document is the durable record behind the live session.
3. **Take attendance and flag gaps.** Record who joined vs. who was invited; **explicitly flag any required participant who did not attend** — a missing required decision-maker is itself a potential issue for timely sign-off.
4. **Capture talk-time.** Record speaker talk-time (from the verbatim transcript where available; note when it's an approximate visual estimate).
5. **Capture sentiment.** Record overall tone and flag any speaker showing negative sentiment; low meeting sentiment is an escalation trigger.
6. **Keep it on-goal.** Track whether the meeting stayed on its agenda; park off-agenda items to the right log (questions/decisions/changes, with potential issues flagged) rather than chasing them live and drifting.

**Success metrics & targets:**
| Metric | Definition | Target | Source |
|--------|------------|--------|--------|
| On-time planned delivery cycles | Cycles completing on their planned dates | <e.g. ≥ 90%> | Schedule / cycle reviews |
| Timely client decisions & sign-offs | Decisions/acceptances made within the agreed window of request | <e.g. within 5 business days> | Decision log / acceptance records |
| Focused communications | Meetings staying on agenda/goals (low off-topic time; off-agenda items parked, not dropped) | <e.g. ≥ 80% on-agenda> | Meeting summaries / agendas |

**Output:** monitoring protocol + success metrics recorded in plan §7–§8; picked up by `pm-monitoring` (control communications) and `pm-transcripts` (per-meeting capture).

---

## Chaining summary

- **Planning -> here:** `pm-planning` calls this skill at the Communications knowledge area; `pm-runcontroller` drives the steps. Inputs come from the Stakeholder Register, Stakeholder Management Plan, Tools & Technology, delivery methodology, and Resource Management Plan.
- **Here -> Planning:** hands back the single Communications Management Plan; PMP `## Communications` refreshed; communication work items added to the schedule/task structure.
- **Here -> Executing:** `pm-executing` books and runs the communication work items on their designed cadence.
- **Here -> Meetings:** `pm-transcripts` processes each meeting per the protocol (agenda, transcript in the execution meetings folder, attendance, talk-time, sentiment) and resolves names against the Project Glossary.
- **Here -> Monitoring:** `pm-monitoring` controls communications against the success metrics and escalates on the defined triggers (overdue sign-off, low sentiment, off-topic drift).
- **Here -> Stakeholder / Change / Decisions:** engagement gaps trace to the Stakeholder Management Plan; changes route to `pm-changecontrol`; decisions to `pm-decisions`.

## Completion checklist

- [ ] `pm-runcontroller` called at start; run-log at `_process/pm-communication-run-log.md` updated
- [ ] Project name confirmed; existing plan checked (no silent overwrite)
- [ ] Inputs read: Stakeholder Register, Stakeholder Management Plan, Tools & Technology, delivery methodology, Resource Management Plan (gaps flagged, not invented)
- [ ] Delivery-context assumptions confirmed or corrected (hybrid+iterative; documents+demos; distributed; Cowork internal channel; three permission groups)
- [ ] Audience → need → channel → permission-group map played back and confirmed
- [ ] Communications Management Plan drafted, including the **engagement rationale**, and saved to `02-Planning/Communications-Management-Plan.md`
- [ ] Recurring communications converted to **work items** in the schedule/task structure (cross-referenced to matrix IDs) for `pm-executing` to book
- [ ] PMP `## Communications` section added/updated (points to full plan)
- [ ] Monitoring protocol recorded: agenda-booked meetings, full transcripts to the execution meetings folder, attendance with missing-required flag, talk-time, sentiment, on-topic tracking
- [ ] Success metrics set: on-time planned cycles; timely client decisions/sign-offs; focused communications
- [ ] Handed back to `pm-planning`

Each deliverable ends with `Version | Date | Author | Status` and, for the plan, an approval line. Update-in-place rather than overwriting when a plan already exists.
