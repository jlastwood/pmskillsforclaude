---
name: "pm-procurement"
description: "Conduct Procurements (PMBOK 12.2) — the executing half of procurement, normally scheduled at the start of the execution phase as mobilisation. Works the Procurement Item Register from the Procurement Management Plan item by item: solicits and evaluates against the source selection criteria, awards and records the agreement, then mobilises — provisions environments, licences and tooling via pm-operations, and onboards agencies and their people onto the Roster via pm-onboarding with the right permission-group access. Finishes with a readiness check that is the go/no-go for starting delivery work. Lead times are treated as schedule items, not admin. Produces the Agreements Register and Mobilisation Checklist in 03-Executing. Runs under pm-runcontroller."
---

# PM — Conduct Procurements (pm-procurement)

Runs **PMBOK 12.2 Conduct Procurements** — the **executing** half of procurement. Where
`pm-procurementplanning` decided *what to buy and how*, this skill **actually gets it**, and then
**mobilises it** so the team can start work.

**When it runs:** normally **once, at the start of the execution phase**, as the mobilisation
activity — before build work begins. Re-run when a new procurement need arises mid-project.
Schedule it via `pm-manageteam` at the start of the phase.

**Outputs (in `03-Executing/`):** `Agreements-Register.md`, `Mobilisation-Checklist.md`.

**The thing this skill exists to prevent:** a team sitting idle in week one because the
environment is not provisioned, the licences are not assigned, or the agency contract is still
with legal. **Procurement lead times are schedule items, not admin.**

## Where this sits

| Skill | Role |
|---|---|
| `pm-procurementplanning` (Planning) | **12.1 Plan** — make-or-buy, contract types, source selection criteria, the **Procurement Item Register**. |
| **`pm-procurement`** (this) | **12.2 Conduct** — solicit, evaluate, award, and **mobilise**. |
| `pm-monitoring` (M&C) | **12.3 Control** — supplier performance, claims, and closing procurements. |
| `pm-onboarding` | Puts agencies, their people, and the assets onto the Roster and Materials register. |
| `pm-operations` | Owns `Tools-and-Technology.md` — updated here as items are actually provisioned. |

## Show your work

Narrate each step, e.g. `▶ Step 5 — Mobilise environments and tooling`, and confirm what changed,
e.g. `✓ Step 6 — 2 agencies onboarded · 5 people added to the Roster · access granted per permission group`.

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`**. It **loads or creates the run-log at
`_process/pm-procurement-run-log.md`, pre-seeded with every step below as `Pending`, and
updates each row to `Done` / `Skipped` / `Failed` with the output path and timestamp as the run
proceeds** — written even if the run is abandoned part-way, and the evidence
`pm-maturityassessment` scores from. **A process executed without a run-log row scores as
"Manual" no matter how good its output is.** It also decides the run mode (only-not-done /
from-first / from-step N / rerun N).

**The steps the controller drives:** Step 1 Read the plan · Step 2 Procurement gate ·
Step 3 Solicit & evaluate · Step 4 Award & record · Step 5 Mobilise environments & tooling ·
Step 6 Onboard agencies & resources · Step 7 Readiness check · Step 8 Log the run.

---

## Step 1 — Read the plan and the register

**Inputs**
- `02-Planning/Procurement-Management-Plan.md` `[folder: 02-Planning/Procurement-Management-Plan.md] [required]`
- `02-Planning/Tools-and-Technology.md` — the *To procure?* column of the Operating Environment `[folder: 02-Planning/Tools-and-Technology.md] [required]`
- `02-Planning/Resource-Management-Plan.md` — which roles are external/contracted `[folder: 02-Planning/Resource-Management-Plan.md]`
- `02-Planning/Communications-Management-Plan.md` — the **permission groups** access is granted against `[folder: 02-Planning/Communications-Management-Plan.md]`
- `02-Planning/Project-Schedule.md` — when each item is needed, to work back the lead time `[folder: 02-Planning/Project-Schedule.md]`
- `03-Executing/Team-Roster.md`, `Materials-and-Assets-Register.md` `[folder: 03-Executing/Team-Roster.md] [simulate]`

Take from the plan: the **Procurement Item Register** (§3) — every item with its category
(Expertise-internal / Freelancer / Agency / Cloud / On-prem / License / Tool / Material / Other),
stage, scale, preferred **contract type**, value band and current status; the **source selection
criteria** (§5); the **contract types and rationale** (§4); and the **roles and authority** (§8) —
**who may sign**, which is rarely the PM.

Cross-check against **Tools & Technology**: anything flagged *To procure?* that is **not** in the
register is a gap — surface it now rather than discovering it at provisioning.

**Output:** the working item list (no file written).

---

## Step 2 — Procurement gate

1. If the plan records **make-or-buy = Make / no external procurement**, there is nothing to
   conduct. Record that plainly in the run-log, confirm nothing in Tools & Technology is flagged
   *To procure?*, and **stop** — do not invent procurement activity.
2. Otherwise, split the register into:
   - **Already in place** — an existing contract covers it (plan Q3). **Verify the agreement still
     covers this project's scope and dates**; an expired or differently-scoped master agreement is
     not coverage. Then it goes straight to mobilisation (Steps 5–6).
   - **To be procured** — needs soliciting and awarding (Steps 3–4).
3. **Work back the lead time for every item** from the date it is needed in the schedule. Order
   them by *latest start*, not by size. Flag anything whose lead time already breaches its need-by
   date, and **raise it as a potential issue** — this is the most common way
   mobilisation quietly puts the delivery date at risk before work starts.

**Output:** items split, lead times worked back, late items flagged.

---

## Step 3 — Solicit and evaluate

For each item **to be procured**:

1. **Issue the procurement documents** named in the plan (§6) — RFQ / RFP / RFI / SOW as
   appropriate to the contract type. For a small T&M engagement this may be a scope note and rate
   request, not a tender; **match the effort to the value band**, and say when a full tender is
   disproportionate.
2. **Evaluate against the source selection criteria in the plan (§5)** — the criteria agreed at
   planning, not new ones invented now. Score each candidate against each criterion and show the
   comparison.
3. **Where only one candidate is considered**, say so explicitly and record why (incumbent, sole
   source, framework agreement). A single-source award is legitimate; an undocumented one is not.
4. **Check capability against what the team actually needs** — for an agency, the named people and
   their availability matter more than the firm's brochure. Where `pm-developteam` identified a
   **skill gap** this procurement is meant to close, verify this candidate closes it.
5. Note any **negotiation points** — rate, notice period, named-person continuity, IP, data
   handling, exit terms.

**Output:** an evaluation record per item, into the Agreements Register.

---

## Step 4 — Award and record the agreement

1. **Confirm who signs.** The Procurement Plan §8 names the authority. **The Delivery PM usually
   has no signing authority** — route to the named signatory and record that it was routed. Do not
   record an award as complete on the strength of a verbal agreement.
2. **Record the decision** via `pm-decisions` — which supplier, why, who approved.
3. **Write the agreement into `03-Executing/Agreements-Register.md`** with: agreement ID,
   procurement item ID, supplier (role-labelled in any shared report), what is contracted, contract
   type, start/end dates, **notice period**, value band, signatory, our named owner, obligations on
   each side, and status.
4. **Capture the obligations that bite later** — notice period, renewal or auto-renewal date, data
   handling and exit terms, and what the supplier owes as deliverables. These are what
   `pm-monitoring` (12.3) controls against and what `pm-closing` closes out.
5. **If the award exceeds the plan's value band or changes scope**, that is a change — route to
   `pm-changecontrol` before proceeding, not after.

**Output:** `03-Executing/Agreements-Register.md`.

---

## Step 5 — Mobilise environments and tooling

**Set up the project tools first.** Work through every category in the operating environment
table of `Tools-and-Technology.md` (identified by `pm-operations`): create the workspace or
project in the tool, grant access, connect it to Claude where marked (read access unless the
user asks for more) and record the set-up date. A person authorises each connection and enters
any credentials themselves. This applies even when nothing needs buying. For tools already set up during planning (such as
the wiki, specs and backlog), check access and connections rather than setting them up again.

The half people forget. For each procured or already-in-place item that is **not a person**:

1. **Provision it** — environments, hosting, licences, tools, equipment. Record the actual
   instance: what was created, where, under whose account, and the licence count.
2. **Update `02-Planning/Tools-and-Technology.md` via `pm-operations`** — flip the *To procure?*
   flag, and record the real owner, access route and any version constraint. **The plan said what
   was needed; this records what exists.**
3. **Register the assets** — licences, environments, equipment go onto
   `03-Executing/Materials-and-Assets-Register.md` via **`pm-onboarding`** (its materials path).
4. **Check the quality-system tooling specifically** — test cases and defect tracking. If neither
   is provisioned, say so: `pm-qualityreport` will fall back to the Test Plan appendices, which is
   fine, but it should be a decision rather than a discovery.
5. **Verify access actually works** before declaring it done — a provisioned environment nobody can
   log into is not mobilised.

**Output:** the environments/tooling section of `Mobilisation-Checklist.md`; Tools & Technology and
the Materials register updated via their owning skills.

---

## Step 6 — Onboard agencies and project resources

For each contracted **person or agency**:

1. **Call `pm-onboarding`** for the agency and for each named individual — Roster row, tier
   (**External** for contracted, **Client** for client-side), role, work packages, commitment %,
   dates, time zone, project email. **This skill never edits the Roster directly.**
2. **Grant access by permission group** from the Communications Management Plan — Users/Experts,
   Core team, or Stakeholders. **A contractor gets the group their work needs, not the group that
   is easiest.** Record what was granted.
3. **Hand them to `pm-developteam`** so the Team Operating Agreement covers how contracted people
   are directed — what goes through their agreement rather than a conversation.
4. **Record the named-person dependency.** Where the agreement rests on specific individuals, note
   it — losing a named person is a supplier issue with a notice period attached, not a normal
   reassignment.
5. **Confirm their start date against the schedule.** Someone contracted but not starting until
   after their first activity is a schedule problem now.

**Output:** the people section of `Mobilisation-Checklist.md`; Roster updated via `pm-onboarding`.

---

## Step 7 — Readiness check

This is the **go/no-go for starting delivery work**. Go through the register one final time:

- [ ] Every register item is **In place** or has a **dated plan and an owner**
- [ ] Every agreement is **signed by the named authority** and recorded
- [ ] Every environment is **provisioned and access-verified**
- [ ] Every licence is **assigned to a named user**, count matching the Roster
- [ ] Every contracted person is **on the Roster, has access, and starts before their first activity**
- [ ] Tools & Technology reflects **what exists**, not what was planned
- [ ] Quality-system tooling decided (provisioned, or Test Plan appendices confirmed as the source)

**State the readiness position plainly.** If anything is outstanding, say which activities it
blocks and by when it must land. **Do not report mobilisation as complete because most of it is** —
name what is not ready and what it stops.

**Output:** the readiness statement in `Mobilisation-Checklist.md`.

---

## Step 8 — Log the run and hand off

- Confirm `pm-runcontroller` closed out `_process/pm-procurement-run-log.md`.
- **Raise potential issues** (not risks) for: any lead time breaching its need-by date, a
  single-source award with no alternative, a named-person dependency, or an unprovisioned item on
  the critical path.
- **Hand the committed cost to `pm-costreport`** — awarded values are committed cost and belong
  in the cost baseline.
- Tell `pm-monitoring` that **12.3 Control Procurements** now has agreements to control against.
- In the chat summary: what was awarded, what was mobilised, the **readiness position**, and
  anything blocking the start of delivery.

---

## Completion checklist

- [ ] `pm-runcontroller` called at start; `_process/pm-procurement-run-log.md` written with a row per step
- [ ] Procurement Plan and its **Item Register** read; Tools & Technology cross-checked for *To procure?* items missing from the register
- [ ] Gate applied — a make-only project recorded as such and the run stopped, not padded with invented activity
- [ ] **Lead times worked back from the schedule**; items ordered by latest start; breaches raised as potential issues
- [ ] Already-contracted items **verified as still covering this scope and these dates**
- [ ] Evaluation against the **plan's source selection criteria**; single-source awards documented with a reason
- [ ] Award routed to the **named signing authority** (not assumed to be the PM); decision recorded via `pm-decisions`
- [ ] **Agreements Register** saved with contract type, dates, **notice period**, renewal, obligations and owner
- [ ] Any award beyond the plan's value band or scope routed to `pm-changecontrol` **before** proceeding
- [ ] Environments/licences/tools provisioned, **access verified**, Tools & Technology updated via `pm-operations`, assets registered via `pm-onboarding`
- [ ] Agencies and people onboarded via **`pm-onboarding`** with correct tier and **permission group**; Roster not edited directly
- [ ] Named-person dependencies recorded; start dates checked against the schedule
- [ ] **Readiness position stated plainly**, naming anything outstanding and what it blocks
- [ ] Committed cost handed to `pm-costreport`; potential issues raised; 12.3 handed to `pm-monitoring`

## Notes on judgement

- **Lead time is a schedule item.** Licences, environments, contracting and security review take
  real elapsed time, and they sit before the first build activity. Plan them backwards from need-by.
- **Provisioned is not mobilised.** An environment nobody can log into, or a licence assigned to
  nobody, is not done. Verify access.
- **The PM usually cannot sign.** Route awards to the named authority and record the routing.
- **Match the process to the value.** A full tender for a two-week freelancer is theatre; say so and
  do the proportionate thing, documented.
- **Record the obligations, not just the price.** Notice periods, auto-renewals and exit terms are
  what hurt later — they are the reason this register exists at close-out.
- **Name what is not ready.** A mobilisation report that says "largely complete" is how a project
  starts a phase it cannot actually run.
