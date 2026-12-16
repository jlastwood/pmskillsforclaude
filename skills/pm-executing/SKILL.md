---
name: "pm-executing"
description: "Direct and lead project delivery — the Executing hub. This is the skill that answers 'what should I do next': it surveys the project and directs the work, runs the team ceremonies (planning, daily standup, delivery, retrospectives, velocity), checks the team is working on the right things, executes the Quality Management Plan activities, manages communications and on-time accurate progress reports, ensures meetings and transcripts are processed promptly, maintains decisions and project knowledge, monitors engagement and sentiment, tracks acceptance of delivered work against timeline and quality, and moderates workshops and feature delivery. A placeholder/guide that orchestrates the delivery sub-skills. Works in 03-Executing. Use when the user says 'what should I do next', 'what's next', 'execute the project', 'run delivery', 'lead the team', 'daily standup', 'sprint planning', 'retro', or is running delivery."
---

# PM Executing — Direct & Lead Delivery

> **Team development is owned by `pm-developteam`** (PMBOK 9.4) — the Team Operating Agreement,
> skill-gap analysis and team performance assessment. Roster changes go through `pm-onboarding` /
> `pm-offboarding`, and the per-phase meeting cadence through `pm-manageteam`.
>
> **Procurement execution is owned by `pm-procurement`** (PMBOK 12.2) — run it at the
> **start of the execution phase** to award agreements and mobilise: environments, licences and
> tooling provisioned, agencies and contracted people onboarded and given access. Its readiness
> check is the go/no-go for starting delivery work.

This is the **delivery director**. It leads the day-to-day work: deciding what happens next,
running the team's ceremonies, keeping quality, communications, decisions, and acceptance on
track, and moderating the workshops and feature delivery that produce the product. It is a
**guide and orchestrator** — much of the detailed work is done by dedicated sub-skills, and
this skill decides which to run and in what order, then hands off. Treat it as a living
placeholder: it will grow as the delivery playbook matures.

**When the user asks "what should I do next?"** — this skill answers. It surveys the project
state, works out where attention is needed, and **directs the next action** (often by
launching the right sub-skill), rather than waiting to be told.

Deliverables and records live in `03-Executing/`. Read the Project Management Plan and
baselines in `02-Planning/` first — they are the yardstick for everything below.

---

## "What should I do next?" — the direction survey

Run this whenever the user asks what to do next, or at the start of a delivery session.
Read across the project quickly, then present a **short, prioritized set of next actions**
with the reason for each and the sub-skill that does it. Direct; don't just describe.

Check, in this order:

1. **Are we on the right things?** Compare current work against the plan's priorities /
   current iteration goals / work-package sequence. Flag anything being worked that isn't the
   priority, and anything priority that isn't being worked.
2. **Ceremonies due?** Is a standup, planning, review/demo, or retrospective due today or
   overdue? (see *Team ceremonies*.)
3. **Reporting due?** Is the weekly progress report on time? If due/overdue, run it (see
   *Communications & reporting*).
4. **Meetings unprocessed?** Any meeting/transcript sitting unprocessed? Process it (see
   *Meetings & transcripts*).
5. **Acceptance moving?** Is delivered work being taken to sign-off, and are conditions/Q&A
   being chased? (see *Acceptance tracking*.)
6. **Decisions / knowledge captured?** Any decisions made but not logged; any new terms for
   the glossary? (see *Decisions & knowledge*.)
7. **Engagement slipping?** Any stakeholder resistance or low sentiment to act on? (see
   *Engagement & sentiment*.)
8. **Quality activities due?** Reviews, tests, audits from the Quality Management Plan owed?
   (see *Quality activities*.)

Present the result as a ranked "do next" list. Ask which to start, or start the top one if
the user says "go".

---

## Team ceremonies (lead them)

Direct and run the delivery rhythm; keep each ceremony to its purpose.

- **Iteration / sprint planning** — pull the next work packages/features in priority order
  from the plan; confirm capacity; set the iteration goal and the committed items. Record the
  plan and the goal.
- **Daily standup** — for each person: done / doing / blocked. Surface blockers as issues
  with owners; don't solve them in the standup. Keep it short.
- **Delivery** — track items moving to done against the Definition of Done; keep the board
  honest (a task is not done until it meets DoD).
- **Retrospective** — at iteration end: what went well, what didn't, what to change; log
  improvement actions with owners and carry them forward.
- **Velocity** — track how much was actually completed per iteration; compare to commitment;
  use the trend to right-size the next commitment. Flag a falling or erratic velocity.
- **Right things?** — continuously check the team is working the highest-priority items that
  advance the iteration goal and the plan, not lower-value work that happens to be easy.

## Quality activities

Execute the **Quality Management Plan** activities on cadence: peer/code reviews, test
execution, quality audits, and checks against the quality metrics. Track tests planned vs
run and open defects; ensure work meets the Definition of Done before it is called delivered.
Route quality problems to issues/actions with owners.

## Communications & reporting

Manage communications per the Communications Management Plan and **make sure progress
reports go out on time and accurate**. Run the weekly status via **`pm-monitoring`** (the RAG +
earned-value monitoring report); check it reflects reality before it goes out. Keep the
recurring communications on their designed cadence.

## Meetings & transcripts

Ensure every meeting is **received and processed promptly**: run **`pm-transcripts`** on
each transcript to capture tasks, questions, decisions and changes, to flag potential issues, and to produce
the summary. Don't let transcripts pile up — an unprocessed meeting is lost information and a
stalled decision.

## Decisions & knowledge

Keep project knowledge current. Capture decisions as they are made via **`pm-decisions`**
(Decision Log in `03-Executing/`), and keep the **Project Glossary** growing as new terms,
names, and acronyms surface. Knowledge maintained now is what makes the status reports and
closing accurate later.

## Engagement & sentiment

Gather and monitor **stakeholder engagement and sentiment** — from meeting sentiment/talk-time,
attendance of required people, and the Stakeholder Engagement Assessment Matrix (current vs
desired). Act on resistance or a slipping stakeholder early: adjust the engagement strategy
and the communications aimed at them.

## Design

On an agile project most design happens here. Before building each iteration or work package, run
**`pm-design`** to detail its design; after delivery, keep the design documents in step with what
was built.

## Testing

At the start of execution run **`pm-testing`** to set up the test plan, client acceptance criteria and
test cases, then run it weekly. In the direction survey, flag a missing set-up or an overdue test week.

## Delivery

When work is published, presented to users, or reported as delivered, run **`pm-delivery`**. It
records the repository publication, the presentation, demo or document, and the test cases and
results; updates requirement, deliverable and test case status; and hands off to `pm-acceptance`.

## Acceptance tracking

Track the status of **delivered work through sign-off** via **`pm-acceptance`**: what has been
sent for acceptance, what is accepted / accepted-with-conditions / in Q&A / rejected, and
**how many deliverables have been accepted** — measured **against the timeline and the
quality bar**. Chase open conditions and overdue responses. Acceptance count and rate is a
core delivery health signal; surface it in the direction survey and the status report.

## Workshops & feature delivery

Execute and **moderate the workshops and feature delivery** that build the product: prepare
and run each workshop to its agenda and goals, demo features to stakeholders, capture
outcomes and decisions, and feed the results into acceptance, decisions, and the plan.

---

## Run log

Every run appends a row to **`_process/pm-executing-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-executing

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

`pm-maturityassessment` scores **4.3 Direct and Manage Project Work; 4.4 Manage Project Knowledge** from these rows — a run with no row counts as manual work, however good its output.

---

## Notes on judgement

- **Direct, don't wait.** "What should I do next" gets a ranked answer with actions, not a
  description of the project.
- **Lead the ceremonies to their purpose.** A standup is not a status meeting; a retro is not
  a blame session; planning commits to priority, not to what's easy.
- **Orchestrate the sub-skills.** This skill decides *what* and *when*; `pm-monitoring`,
  `pm-transcripts`, `pm-decisions`, `pm-acceptance`, and `pm-riskmanagement` do the detail.
- **On time and accurate beats polished and late.** Reports and acceptance chases have a
  cadence — keep it.
- **Placeholder/guide.** Where the playbook isn't defined yet, say so and propose the next
  step rather than inventing detail.
