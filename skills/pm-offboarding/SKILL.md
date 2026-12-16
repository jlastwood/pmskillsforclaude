---
name: "pm-offboarding"
description: "Offboard a person from the project — set their Roster status to Inactive, close their end date, and hand their work over. Captures who is leaving, the reason (contract end / rolled off / resigned / reassigned / other), checks for any open tasks, deliverables, decisions, risks, or actions they own, and transfers that work to another Active team member. Updates the Roster in 03-Executing (the companion of pm-onboarding). Use when the user says 'offboard', 'offboarding', 'someone is leaving', 'remove from the team', 'X is rolling off', 'transfer their work', 'mark inactive', or a leaver is announced in a meeting/email."
---

# PM — Offboarding (Leaver & Work Handover)

Offboards a person: flips their **Team Roster** status to **Inactive**, records why and when
they're leaving, and — critically — **finds and transfers their open work** so nothing is
dropped. Companion to **pm-onboarding**; both act on `03-Executing/Team-Roster.md`.

**Where it lives.** Reads and updates `03-Executing/Team-Roster.md`. Logs the handover of any
transferred items in their home logs (`03-Executing/Decision-Log.md`,
`03-Executing/Process-Improvement-Log.md`, the risk register in `04-Monitoring`, and the
task/assignment source used by `pm-executing`).

## Always first — locate the person

At the start, resolve the leaver on the Roster by **first-name + last-initial**. If they aren't
on the Roster, say so and offer to add-then-offboard, or stop. Never inactivate a name that
isn't the intended person — confirm the row first.

## Show your work

- `▶ Offboard — David S. (Developer) · reason: contract end`
- Call out each sub-step ("Scanning for open work…", "Transferring FEAT-3 build to Priya K.…").
- `✓ David S. set Inactive in 03-Executing/Team-Roster.md; 3 items transferred to Priya K.`

## Process

1. **Capture the leaver details.**
   - **Who is leaving** — the Roster person (first-name + last-initial; note `(Client)` if client team).
   - **Reason** — one of **Contract end / Rolled off / Resigned / Reassigned / Project close / Other** (name it).
   - **Effective date** — their last working day (becomes the Roster **End** date).

2. **Check for open work they own.** Scan the project for anything assigned to or owned by them,
   across (offer to pull from the read connector where relevant):
   - **Tasks / assignments** — the task source `pm-executing` uses (open/in-progress items).
   - **Deliverables / work packages** — from the Roster's *Deliverables* column and the RACI
     (`02-Planning/Responsibility-Assignment-Matrix.md`) — any row where they are
     **Responsible** or **Accountable**.
   - **Decisions** — open rows in `03-Executing/Decision-Log.md` they're deciding.
   - **Risks** — open risks they own in the risk register (`04-Monitoring`).
   - **Improvement actions** — open items they own in `03-Executing/Process-Improvement-Log.md`.
   - **Acceptances / actions** — anything awaiting their sign-off or action.
   List everything found; if nothing is open, record "no open work".

3. **Transfer the work.** For each open item, pick a **receiving Active team member** (ask the
   user, or propose the best fit by role/availability from the Roster — same role, capacity
   headroom, right time zone). Reassign the item to them in its home log/source, add a one-line
   handover note ("transferred from David S. on <date>, reason: contract end"), and — where a
   role is **Accountable** on the RACI — ensure a single new Accountable owner. Flag any item
   that **can't** be transferred yet (needs a decision, or no suitable owner) for the PM.

4. **Update the Roster.** Set the person's **Status = Inactive**, fill the **End** date with the
   effective date, and add an **availability note** ("offboarded <date>, reason: <reason>; work
   → <receiver(s)>"). Keep the row (history) — do not delete it.

5. **Confirm & report.** Show the inactivated row and the transfer summary for the user to
   confirm; on confirmation, save. Flag the handover for the next **weekly status report** and,
   if a receiving member is external/client, note any comms needed (`pm-communication`).

## Outputs
- `03-Executing/Team-Roster.md` — person set **Inactive**, End date and note added.
- Updated home logs/sources for each transferred item (new owner + handover note).

## Run log

Every run appends a row to **`_process/pm-offboarding-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-offboarding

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

---

## Notes on judgement

- **No dropped work.** The point of offboarding is the handover — never inactivate a person
  before their open tasks, deliverables, decisions, and risks have a new **Active** owner (or an
  explicit PM flag that they're unassigned).
- **Keep the history.** Inactivate, don't delete — the Roster row records who did what and when.
- **One Accountable owner.** When transferring RACI-accountable work, the receiver becomes the
  single Accountable owner; don't leave a deliverable with none.
- **Right receiver.** Prefer same-role, has-capacity, compatible-time-zone Active members; if
  none fit, raise it rather than overloading someone.
- **Client leavers.** If the leaver is client team, coordinate the replacement contact through
  `pm-communication` and update the acceptance routing in `pm-acceptance`.
