---
name: "pm-stakeholder"
description: "Run stakeholder analysis interactively across the project lifecycle — a multi-pass skill called from pm-initiating, pm-planning, and pm-communication. First pass (initiation) builds the list of decision-makers, the goals and the cost/time/scope/quality constraints they set, and how the project meets their company objectives. Second pass (planning, after goals) calculates each stakeholder's power and influence. Third pass (planning, after requirements) identifies the roles, SMEs and users behind product and process requirements and acceptance, whether users are internal or external, and how they are engaged in adoption. Final pass (communications) defines engagement strategies and links them to the communication plan. Use when the user says 'stakeholder analysis', 'identify stakeholders', 'stakeholder register', 'power/interest', 'who are the users', 'stakeholder engagement', or when pm-initiating / pm-planning / pm-communication reaches the stakeholder work."
---

# PM Stakeholder Analysis

Stakeholder analysis is not a one-time task. It runs in **passes**, each at a different
point in the lifecycle, each adding a layer as the project comes into focus. This skill is
called from three other skills — **pm-initiating**, **pm-planning**, and
**pm-communication** — and keeps a single, growing **Stakeholder Register** as its spine.

Work out which pass you are running (the calling skill tells you; if run standalone, ask),
and do that pass. Never overwrite earlier passes — **update and enrich** the register.

| Pass | Called from | Adds |
|---|---|---|
| 1 — Identify & goals | pm-initiating | Decision-makers, their goals, the cost/time/scope/quality constraints they set, and how the project meets their company objectives |
| 2 — Power & influence | pm-planning (after goals defined) | Power and influence rating, power/interest grid |
| 3 — Requirements & users | pm-planning (after requirements) | Roles/SMEs behind product & process requirements and acceptance; who the users are, internal vs external, and how they adopt |
| 4 — Engagement strategy | pm-communication | Current vs desired engagement, engagement strategies, link to the communication plan |

**Spine files:** `01-Initiating/Stakeholder-Register.md` (created in Pass 1, enriched by
every later pass) and `02-Planning/Stakeholder-Engagement-Assessment-Matrix.md` (Passes
2–4). Resolve paths from the workspace rather than assuming; use an existing register if
one is there.

---

## Pass 1 — Identify stakeholders and capture goals (from pm-initiating)

Runs **first**, during initiation, off the Project Charter and business documents.

**Build the list of decision-makers.** Capture the people normally involved in the
**decision-making** of the project — sponsor, customer/client owners, functional managers,
delivery leads, key suppliers, regulators, and any other party who authorizes, funds, or
can stop the work. For each, record name, role/title, organization, and their
decision-making authority.

**For each stakeholder, capture:**
- **Their goals** — what they want this project to achieve, in their own terms.
- **The constraints they set** — explicitly across the four dimensions: **cost, time,
  scope, and quality**. Note which of these each stakeholder most cares about and where
  they have set a hard limit.
- **How the project meets their company goals and objectives** — the line from this
  project to the stakeholder's organizational strategy, so the business case is anchored in
  what each decision-maker is measured on.

**Output:** create/update `01-Initiating/Stakeholder-Register.md`. Use the register table
(ID, Name, Role/Title, Organization, Contact, Category Internal/External, Requirements &
Expectations, Power, Interest, Influence, Phase of Most Interest, Current Engagement,
Classification, Notes). In Pass 1, leave Power/Interest/Influence blank — they come in Pass
2 — and record the goals, the cost/time/scope/quality constraints, and the company-objective
linkage in Requirements & Expectations / Notes (or a short **Goals & Constraints** section
below the table, one block per stakeholder).

---

## Pass 2 — Calculate power and influence (from pm-planning, after goals)

Runs in **planning, once the goals are defined**. Now that what each stakeholder wants is
on record, assess how much weight they carry.

- Rate each stakeholder's **power** (ability to impose their will / control resources) and
  **influence** (active involvement and ability to sway outcomes), plus **interest**, as
  High / Medium / Low. Base the rating on the goals and authority captured in Pass 1.
- Plot them on the **power/interest grid** — Manage Closely (high/high), Keep Satisfied
  (high power/low interest), Keep Informed (low power/high interest), Monitor (low/low).
- Fill the Power / Interest / Influence columns back into the register.

**Output:** `02-Planning/Stakeholder-Engagement-Assessment-Matrix.md` with the grid and a
short strategy note per quadrant; update the ratings in the register.

---

## Pass 3 — Requirements, SMEs, and users (from pm-planning, after requirements)

Runs in **planning, after requirements are collected**. Revisit the stakeholders through
the lens of the requirements just defined.

- **Identify the roles/people and subject-matter experts** involved in defining and
  **accepting** both **product requirements** and **process requirements** — who owns each
  requirement area, who signs it off. Add any newly surfaced stakeholders to the register.
- **Identify the users.** Who actually uses what the project delivers?
- **Internal or external?** Mark each user group as internal to the client/organization or
  external, since that changes how they are reached and supported.
- **How are the users engaged in adoption?** Capture the adoption approach for each user
  group — training, pilots, champions, documentation, phased rollout — and who owns it.

**Output:** enrich the register (new stakeholders, SME/owner roles against requirement
areas, user groups with internal/external flag and adoption approach). Cross-reference the
requirements documentation so each requirement area has a named owner and approver.

---

## Pass 4 — Engagement strategy and communication link (from pm-communication)

Runs from the **pm-communication** step, to turn the analysis into an engagement plan.

- For each stakeholder, state **current engagement** vs **desired engagement** (Unaware /
  Resistant / Neutral / Supportive / Leading) and the **gap** to close.
- Define the **engagement strategy** per stakeholder or group — how to move them to the
  desired level, who owns the relationship, and what will keep them engaged.
- **Link to the communication plan.** For each strategy, name the communications that
  deliver it (which report/meeting/channel, cadence, owner) so the engagement strategy and
  the Communications Management Plan are the same story, not two. Hand these back to
  pm-communication to schedule.

**Output:** complete the `02-Planning/Stakeholder-Engagement-Assessment-Matrix.md` with
current/desired engagement and strategies, cross-referenced to the Communications
Management Plan.

---

## Reference definitions

Use these controlled vocabularies whenever a pass rates, classifies, or plans a
stakeholder, so the register and matrix stay consistent.

### Engagement classification (current & desired)
- **Unaware** — unaware of the project and its potential impacts.
- **Resistant** — aware of the project and its impacts, but resistant to the change.
- **Neutral** — aware of the project, neither supportive nor resistant.
- **Supportive** — aware of the project and its impacts, and supportive of the change.
- **Leading** — aware, and actively engaged in making the project succeed.

### Depth of interaction (how far the stakeholder is engaged in decisions)
- **Inform** — give balanced, timely information so they understand the project.
- **Consult** — seek their feedback on analysis, options, and decisions.
- **Involve** — work with them throughout so their concerns are understood and reflected.
- **Collaborate** — partner with them on each aspect, including developing options and the
  preferred solution.
- **Empower** — place the final decision in their hands.

### Power & influence (power/interest grid quadrants)
- **Manage Closely** — high power, high interest: partner and engage actively.
- **Keep Satisfied** — high power, low interest: keep satisfied, don't overload.
- **Keep Informed** — low power, high interest: keep informed, use as advocates.
- **Monitor** — low power, low interest: monitor with minimal effort.

### Types of stakeholder (business stakeholders)
- **Product owner** — owns the product vision, backlog, and priorities.
- **Subject-matter expert (SME)** — domain/technical authority who informs requirements.
- **Operations** — runs the service/product once live; owns run-state concerns.
- **Employees** — staff affected by, or delivering, the change.
- **Customers** — those who buy or use the product/service.
- **Investors** — those who fund the organization for a return.
- **Shareholders** — equity holders in the organization.
- **Owners** — those who own the business or its assets.
- **Suppliers** — provide goods/materials into the work.
- **Vendors** — provide products/services/licenses under contract.
- **Communities** — local or interest groups affected by the project.
- **Creditors** — those the organization owes and who carry financial exposure.
- **Regulator** — bodies that set and enforce the rules the project must meet.
- **Government** — public authorities with statutory or policy interest.

---

## Run log

Every run appends a row to **`_process/pm-stakeholder-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-stakeholder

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

`pm-maturityassessment` scores **13.2 Plan Stakeholder Engagement** from these rows — a run with no row counts as manual work, however good its output.

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.

---

## Notes on judgement

- **One register, many passes.** Always enrich; never overwrite what an earlier pass
  captured.
- **Goals and constraints belong to people.** Cost, time, scope, and quality limits come
  from named stakeholders — record who set each, so a later dispute has an owner.
- **A user is a stakeholder.** Don't stop at decision-makers; the people who must adopt the
  product decide whether it delivers value.
- **Engagement without communications is a wish.** Every engagement strategy must map to a
  real, scheduled communication or it won't happen.
- If a read connector (email / Teams / SharePoint) is enabled, offer to pull existing
  stakeholder or contact lists rather than asking the user to retype them.
