---
name: "pm-closesession"
description: "Close out the current working session with a session record — who worked (user name), the date, time in session from the first call, the project folder, the model used, an estimate of tokens used, and a brief summary of what was accomplished — saved to the project's sessions/ folder. Runs ONLY when invoked by name ('pm-closesession', 'run pm-closesession', '/pm-closesession'). Do NOT trigger on casual phrases like 'close', 'wrap up', 'that's all', 'end session', or 'summarize the session'."
---

# PM Close Session

Records **what happened in this working session** so the next session (or the next person)
can pick up where it left off. It writes one session record per run to the project's
`sessions/` folder and adds a row to the session index.

**Invoked by name only.** Don't run it because the user said "wrap up" or "that's it". Run
it only when they call `pm-closesession` by name.

It is read-only over project deliverables. It writes only the session record and the index.

---

## Step 1 — Gather the session facts

Collect each field from the most reliable source available, and **say where each came from**
in the record. Measured beats estimated, and estimated beats asked.

| Field | Primary source | Fallback |
|---|---|---|
| **User name** | Memory / `CLAUDE.md` / Team Roster (`03-Executing/Team-Roster.md`) for the person running the session | Ask once. Record as the user gives it, or as first name + last initial per the project naming convention. Never use an email address in place of a name unless the user asks. |
| **Date** | `date '+%Y-%m-%d'` | The date in the session context |
| **Time in session** | `scripts/session_stats.py`: first to last transcript timestamp | Estimate from the conversation and mark it *(estimate)* |
| **Folder** | `scripts/session_stats.py` `folder` (the working directory), shown as the folder name plus the full path | `pwd` |
| **Model** | `scripts/session_stats.py` `models` (the model ID(s) actually used, with call counts) | The model named in the system context |
| **Tokens used** | `scripts/session_stats.py` `tokens` | Estimate at ~4 characters per token over the visible conversation, and mark it *(rough estimate)* |

Run the helper from the project root:

```bash
python3 "<skill-dir>/scripts/session_stats.py" --cwd "$(pwd)"
```

It finds this session's Claude Code transcript (`~/.claude/projects/<folder-slug>/*.jsonl`,
most recent file) and prints JSON. If it exits with `{"error": ...}` (for example when the
session runs somewhere that doesn't keep that transcript), use the fallbacks and label those
fields as estimates.

**Reporting tokens.** Always label tokens as an **estimate**. Report:
- **Tokens used:** `tokens_new`, which is input + cache writes + output. This is the headline figure.
- **Output tokens:** `tokens.output`.
- **Context re-reads (cache):** `tokens.cache_read`, shown separately. Cache reads re-count the
  same context on every turn, so adding them into the headline would inflate it several times over.

**Time in session** is measured from the first call to now, including idle gaps. Report it
as hours and minutes (e.g. `3 h 28 min`) with the local start and end times.

## Step 2 — Write the summary of what was accomplished

Review the conversation and write a **brief** summary for a reader who wasn't there:

- **Accomplished:** 3–7 bullets. Lead with outcomes (what now exists or changed), not the steps taken.
- **Files created / changed:** paths, grouped by folder. Include skills and plugin packages.
- **Decisions:** anything the user decided or confirmed during the session.
- **Open items / next steps:** anything unfinished, failed, or waiting on the user. Be honest
  here: a write that failed or a step that was skipped goes in this section.

Keep it factual. Draw from the conversation and the tool results, not from memory of what
was intended. If something was attempted but not confirmed as done, say so.

## Step 3 — Save the record

1. **Session record:** `sessions/<YYYY-MM-DD>-session-summary.md`. Create `sessions/` if it
   doesn't exist. If a record for today already exists, **append** this session as a new
   `## Session <HH:MM>` section rather than overwriting it.
2. **Session index:** append one row to `sessions/Session-Log.md`. Create it with the header
   below if it doesn't exist.

**Session record template:**

```markdown
# Session Summary — <YYYY-MM-DD>

| Field | Value | Source |
|---|---|---|
| User | <name> | <memory / roster / asked> |
| Date | <YYYY-MM-DD> | system date |
| Time in session | <h> h <m> min (<start local> – <end local>) | transcript / estimate |
| Folder | <folder name> (`<full path>`) | working directory |
| Model | <model id(s), with call counts> | transcript / system context |
| Tokens used (estimate) | ~<tokens_new> (output <n>; cache re-reads <n> not included) | transcript usage / rough estimate |
| Session ID | <id or —> | transcript |

## Accomplished
- …

## Files created / changed
- …

## Decisions
- …

## Open items / next steps
- …

*Recorded by pm-closesession*
```

**Session index (`sessions/Session-Log.md`):**

```markdown
# Session Log

| Date | User | Start–End (local) | Duration | Model | Tokens (est.) | Summary | Record |
|---|---|---|---|---|---|---|---|
```

Each row carries a one-line summary and a link to the session record.

## Step 4 — Report back

Show the user the facts table and the summary in the chat, give the path of the saved
record, and say which fields were measured and which were estimated.

---

## Run log

Every run appends a row to **`_process/pm-closesession-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-closesession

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

- **By name only.** Run it only when explicitly invoked.
- **Label estimates.** A number presented as exact when it was estimated misleads the reader.
- **Privacy.** Record a name, not contact details. Keep costs, credentials, and client-
  confidential detail out of the summary. The sessions folder is team-visible.
- **Honest summary.** Failed writes, skipped steps, and anything left for the user go in
  *Open items*, not under *Accomplished*.
