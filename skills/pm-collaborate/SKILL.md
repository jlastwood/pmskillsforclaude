---
name: "pm-collaborate"
description: "Sets a team member up to work on the project: installs and initializes Anthropic's Productivity plugin (personal task list, memory, dashboard) in the project folder, connects their task tool (or falls back to the local TASKS.md file), connects their calendar, connects their email, then writes their project email into the Team Roster and sets their Roster status to Active. Requires the person already have a row in 03-Executing/Team-Roster.md (created by pm-onboarding) — if not, this skill hands off to pm-onboarding first."
---

# PM — Collaborate (Personal Task System Setup)

Sets up **one team member's personal working environment** for the project — their task
system, calendar, and email — and finishes by marking them **Active** on the project's
**Team Roster** (`03-Executing/Team-Roster.md`, owned by `pm-onboarding`). This is a
self-service "get me set up" flow for an individual, distinct from `pm-onboarding` (which
the PM runs to add a person's role, deliverables, and commitment to the Roster in the
first place).

## Show your work

Narrate each step as you go, e.g. `▶ Step 2 of 6 — Init (productivity:start)`, and confirm
what changed before moving on, e.g. `✓ Task system initialized — TASKS.md and dashboard.html
created`.

## Prerequisite — the person must already be on the Roster

Before Step 1, check `03-Executing/Team-Roster.md` for a row matching this person
(first name + last initial). If there is no row yet, stop and hand off:
tell the user this person needs to be onboarded first (role, team, deliverables,
commitment), run **`pm-onboarding`** (Mode A) to create the row, then resume here at Step 1.
If the row exists, continue.

---

## Step 1 — Install the Productivity skill

Check whether Anthropic's **Productivity** plugin is available (its skills:
`productivity:start`, `productivity:task-management`, `productivity:update`,
`productivity:memory-management`).

- If it's already enabled, say so and move on.
- If it isn't installed, search the plugin catalog for it and offer to install it
  (`SearchPlugins` → `SuggestPluginInstall` when available; otherwise tell the user how to
  enable it from the plugin/marketplace menu). Wait for it to be enabled before continuing —
  the remaining steps depend on it.

## Step 2 — Init (`productivity:start`)

Run **`/productivity:start`**. This creates `TASKS.md` and `dashboard.html` in the project
folder if they don't already exist, and — on a first run for this project — begins the
memory bootstrap (decoding the person's shorthand, nicknames, and project terms from their
task list). Let that skill's own flow finish before continuing; if memory bootstrap needs a
task-list source, ask the same way `productivity:start` does.

**Output:** `TASKS.md`, `dashboard.html`, and (first run) `CLAUDE.md` + `memory/` in the
project folder.

## Step 3 — Connect a task tool, or use the local file

Ask whether they want their tasks synced with an external task tool, or to just use the
`TASKS.md` file `productivity:start` created.

- **External tool** (Todoist, Asana, Linear, Jira, etc.): search the connector registry
  (`SearchMcpRegistry`) for the named tool, and suggest connecting it (`SuggestConnectors`)
  if it isn't connected yet. Note that until it's connected, `TASKS.md` remains the working
  file — `productivity:update` picks up the external tool once it's live.
- **Local file only**: confirm `TASKS.md` is in place (from Step 2) and move on — nothing
  further to connect.

## Step 4 — Connect a calendar

Search the connector registry for the person's calendar tool (Google Calendar, Outlook/
Microsoft 365 Calendar, etc.) and suggest connecting it if it isn't already. A connected
calendar lets meeting-aware scheduling and availability show up correctly for this person
(time zone, busy/free) elsewhere in the project (standups, planning, the Roster's
availability notes).

## Step 5 — Connect email

Search the connector registry for the person's email tool (Gmail, Outlook/Microsoft 365,
etc.) and suggest connecting it if it isn't already. Once connected, capture **the email
address that will be their project contact** — this is what Step 6 writes into the Roster.
If they'd rather use a different address for the project than their connected inbox, ask
which address to record.

## Step 6 — Update the Team Roster: email + Active status

Open `03-Executing/Team-Roster.md` and find this person's row (first name + last initial,
per the Prerequisite check above).

1. Set **Project email** to the address captured in Step 5.
2. Set **Status** to **Active**.
3. Leave every other column (Team, Role, Deliverables, Commitment, Start/End, Time zone,
   Native language, Vacation calendar, Availability notes) unchanged — those belong to
   `pm-onboarding`; this skill only touches email and status.
4. Show the updated row for the user to confirm; on confirmation, save and bump the
   version footer.

**Output:** updated `03-Executing/Team-Roster.md`.

---

## Completion checklist

- [ ] Confirmed the person already has a Roster row (or handed off to `pm-onboarding` first)
- [ ] Productivity plugin installed/confirmed
- [ ] `productivity:start` run — `TASKS.md` and `dashboard.html` in place
- [ ] Task tool connected, or local `TASKS.md` confirmed as the working file
- [ ] Calendar connected (or user declined)
- [ ] Email connected and project contact address captured (or user declined)
- [ ] `03-Executing/Team-Roster.md` updated — Project email set, Status set to Active

## Run log

Every run appends a row to **`_process/pm-collaborate-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-collaborate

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

- **This skill never creates a Roster row.** Only `pm-onboarding` adds a person with their
  role, team, deliverables, and commitment. `pm-collaborate` only activates and connects
  someone already on the Roster.
- **Declines are fine.** Calendar and email connections are offered, not forced — if the
  user skips one, note it in the completion summary and move on; don't block Step 6 on it
  unless there's no project email at all (in that case, ask for one directly).
- **One roster, kept live.** Write directly to `03-Executing/Team-Roster.md` — the same file
  `pm-onboarding`, `pm-redact`, `pm-communication`, and `pm-acceptance` all read.

*Version | Date | Author | Status*
