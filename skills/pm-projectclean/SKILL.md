---
name: "pm-projectclean"
description: "Reset a project workspace to a fresh state for testing skills — delete the generated artefacts (documents) and run logs from the process-group folders and _process, leaving the folder structure in place. By default clears 01-Initiating, 02-Planning, 03-Executing, 04-Monitoring, 05-Closing and _process; optionally also clears the 00-Sales and 00-Design client-input folders. Use when the user says 'clean the project', 'reset the project', 'clear artefacts', 'start a test from fresh', 'wipe the deliverables', or 'pm-projectclean'."
---

# PM Project Clean

A **testing utility**. It empties a project workspace of everything the PM skills
generate — deliverables, logs, records — so the next test run starts from a clean slate.
It deletes **documents only**: every folder is left standing, just emptied. Nothing
outside the named folders is touched, and the skills, references, and session data are
never deleted.

This skill is **destructive and irreversible**. There is no undo. Always show the user
what will be removed and get an explicit confirmation before deleting anything.

## Scope

**Default targets — the generated project artefacts and run logs:**

- `01-Initiating`
- `02-Planning`
- `03-Executing`
- `04-Monitoring`
- `05-Closing`
- `_process`

**Optional targets — client input (only if the user asks for it):**

- `00-Sales`
- `00-Design`

**Never touch, under any circumstances:** `skills/`, `references/`, `sessions/`,
`CLAUDE.md`, `.DS_Store`, or anything at the workspace root that is not one of the
folders named above. When in doubt, leave it.

## Step 1 — Locate the workspace root

The workspace root is the project folder that contains the numbered process-group folders
(`01-Initiating` … `05-Closing`). Resolve it from the current session's project folder —
do **not** assume a path. Confirm the six default folders exist there before proceeding.
If none of them exist, tell the user this does not look like a PM project workspace and
stop.

## Step 2 — Show what will be deleted, then confirm

For each **default** target folder, list every file inside it, **including files in any
subfolders** (recurse fully). Present a short summary: per folder, the count of files and
their paths (relative to the workspace root). If everything is already empty, say so and
skip to Step 4.

Then ask the user to confirm the default clean. The confirmation is deliberately strict:
they must reply with **`YES`** in capitals — nothing else counts. Example prompt:

> This will permanently delete N files across 01-Initiating, 02-Planning, 03-Executing,
> 04-Monitoring, 05-Closing and _process. The folders themselves stay. This cannot be
> undone. **Type YES (in capitals) to proceed.**

Delete nothing unless the reply is exactly `YES`. Any other response — "yes", "y", "ok",
"sure", or anything else — is treated as **no**: abort the clean, delete nothing, and say
so.

## Step 3 — Delete the default artefacts

On confirmation, for each default target folder delete **all files, recursively through
every subfolder**, while **leaving all folders in place** (including subfolders). Do not
delete the six top-level folders.

Recommended command (run per target folder, or loop over them). This deletes files only
and preserves the directory tree:

```bash
BASE="<workspace-root>"
for d in 01-Initiating 02-Planning 03-Executing 04-Monitoring 05-Closing _process; do
  if [ -d "$BASE/$d" ]; then
    find "$BASE/$d" -mindepth 1 -type f -delete
  fi
done
```

If instead the user asks for a *total* fresh start (empty subfolders removed too),
additionally prune empty directories but keep the six named parents:

```bash
find "$BASE/$d" -mindepth 1 -type d -empty -delete
```

Default behaviour is **files only, all folders kept**. Only prune subfolders if the user
explicitly asks.

## Step 4 — Ask about client input

After the default clean, ask the user whether they also want to clear the **client input**
folders:

> Also delete the contents of the client-input folders (00-Sales and 00-Design)? These
> hold the sales and design material the project was seeded with — deleting them means a
> fresh test would need that input re-supplied.

- If **no** (the default), stop here. Leave `00-Sales` and `00-Design` untouched.
- If **yes**, delete all files recursively from `00-Sales` and `00-Design`, leaving the
  folders in place — same approach as Step 3:

```bash
for d in 00-Sales 00-Design; do
  if [ -d "$BASE/$d" ]; then
    find "$BASE/$d" -mindepth 1 -type f -delete
  fi
done
```

If either folder does not exist, note it and move on — do not create it.

## Step 5 — Report

Summarise what was removed: the number of files deleted per folder, and confirm which
folders were left intact. State clearly whether the client-input folders were cleared or
kept, so the user knows the exact state before their next test run.

---

## Run log

Every run appends a row to **`_process/pm-projectclean-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-projectclean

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

**This skill clears `_process/`.** Write its own row **after** the clean, into a fresh `_process/pm-projectclean-run-log.md`, listing the folders cleared and the number of files removed, so the reset itself is on record.
