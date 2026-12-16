---
name: "pm-runcontroller"
description: "Run-controller invoked at the START of any PM process-group run — decides which steps run, reports each step's start and finish in the process dialog, resolves each step's inputs from the shared folder (or AI-simulates / asks / skips), and lets a process run start-to-finish unattended. Use when the user says 'run the process', 'start the process', 'run pm-planning / pm-executing / pm-monitoring / pm-initiating / pm-closing', 'rerun step 5', 'process - rerun step N', 'start from step N', or 'only run steps not done'."
---

# PM — Run Controller

This skill is the **run controller** for the PM process-group skills (`pm-initiating`, `pm-planning`, `pm-executing`, `pm-monitoring`, `pm-closing`). It is **called at the start of a process run**, before any step executes. It decides *which* steps run and in what mode, narrates each step's start and finish in the process dialog, resolves each step's inputs, and keeps a run-log so the process can pick up where it left off.

Design goal: **a process can run from start to finish with no user input needed.** Every prompt this skill raises has a 30-second timeout and a safe default, so an unattended or scheduled run never blocks.

## What a "step" is

Each process-group skill is an ordered list of **steps** (its numbered processes). A step has:

- a **number and name** (e.g. `Step 8 — Create WBS`);
- one or more **declared inputs** (the "Inputs:" line already shown in each pm-* skill);
- one or more **outputs** (the Markdown deliverable(s) it saves).

For each declared input the process skill annotates how it can be sourced, using these **input-sourcing tags** on the input line:

- `[folder: <expected-path>]` — the input is expected as a file on the shared folder.
- `[simulate]` — if the file is missing, AI may generate/simulate a reasonable stand-in for it.
- `[required]` — the step cannot run meaningfully without it; ask the user before skipping.
- `[connector]` — the input can also be pulled from a read connector (email / Teams / SharePoint) if one is enabled. For Gmail and Google Drive, use `pm-google` (Drive stands in for SharePoint).

If no tag is given, treat the input as `[folder]` with the **default missing-input policy** below. Tags can be combined (e.g. `[folder: 02-Planning/WBS.md] [required]`).

## How to run (called at the start of a process)

1. **Write the run-log to disk immediately — before anything else.** This is the **first action of every run**, done *before* parsing parameters, prompting, or executing any step. Open (or create) `_process/<skill-name>-run-log.md` on the shared folder and **save it to disk now**, pre-seeded with the run header (date/time, mode `starting`, unattended yes/no) and **one row per planned step with status `Pending`** (see template). Persisting the file up front guarantees a run-log exists even if the process crashes, is cancelled, times out, or otherwise never reaches its close step. Do **not** hold the run-log only in memory and write it at the end — write first, then update in place as steps run. If `_process/` does not exist, create it.
2. **Parse the run parameter, if any.** The invocation may carry an explicit instruction — e.g. `rerun step 5`, `process - rerun step 5`, `from step 3`, `run all`, `only steps not done`. If present, honor it and **skip the start prompt** (step 3). The run-log records each step's status, run mode, input sources, output, and timestamp — this is what makes "only run steps not done" possible.
3. **Ask the start-mode prompt (30-second timeout):**

   > How do you want to run **<process name>**?
   > (1) Start from the first step and run all
   > (2) Start from a later step — tell me which
   > (3) Only run steps not yet done *(default)*

   Wait up to **30 seconds**. If the user does not answer — or the run is unattended/scheduled — **default to (3) only run steps not done**. If a run parameter was supplied in step 2, that overrides this prompt.
4. **Build the ordered step list** to execute from the chosen mode (see Run modes).
5. **Execute each step** using the *Per-step protocol* below, updating the run-log after each one.
6. **Close** by writing a one-line run summary (steps done / skipped / simulated) and pointing to the run-log.

## Run modes

| Mode | Trigger | Steps executed |
|------|---------|----------------|
| **Only steps not done** *(default)* | no answer in 30s, "only steps not done", unattended run | every step whose run-log status is not `Done` |
| **From first / run all** | "(1)", "start from the first step", "run all" | all steps in order, 1 → N (re-runs completed steps) |
| **From step N** | "(2)", "from step 3", "start at step 3" | steps N → end |
| **Rerun step N** | "rerun step 5", "process - rerun step 5" | only step N, then stop (unless a range is given) |

"From step N" and "rerun step N" **override** the not-done filter for the steps they name — a named step runs even if it was already `Done`.

## Show your work — step start/finish reporting

Report every step in the process dialog on its own line, using the same markers as the other pm-* skills:

- **Start:** `▶ Step 8 — Create WBS` (add ` (rerun)` or ` (from-step)` when relevant).
- While working, call out the sub-step (e.g. "Now decomposing deliverables to work-package level…") and the input decision (e.g. "Input Scope-Statement.md found on folder → using it").
- **Finish:** `✓ Step 8 — Create WBS · saved 02-Planning/WBS.md`.
- **Skipped:** `⊘ Step 8 — Create WBS · skipped (input not supplied)`.
- **Simulated input:** note it, e.g. `✓ Step 8 — Create WBS · saved … (input Scope-Statement.md AI-simulated)`.

## Per-step protocol

For each step to be executed:

1. **Announce the step** (`▶ …`).
2. **Skip check.** In *only-steps-not-done* mode, if the run-log shows the step `Done`, mark `⊘ … (already done)` and move on. (In from-step / rerun modes, do not skip.)
3. **Resolve each declared input**, in this order:
   1. **Look on the shared folder** at the expected `[folder: …]` path (and the process-group folders `01-Initiating` … `05-Closing`, plus `_process/`). If found → use it and record the source as `folder`.
   2. **If missing and the input is `[connector]`** and a read connector is enabled → offer/pull it from email / Teams / SharePoint and record the source as `connector`.
   3. **If still missing and the input is `[simulate]`** → AI-generates a reasonable stand-in from what is already known (charter, prior deliverables, project context). Record the source as `AI-simulated` and flag it in the output.
   4. **Otherwise — default missing-input policy: ask, 30s, then skip.** Prompt the user to supply the file:

      > Step <N> needs **<input>**, which I can't find on the folder. Reply with the file (or a path) in the next 30 seconds, otherwise I'll skip this step and continue.

      Wait up to **30 seconds**. If the user supplies it → use it (source `user`). If **no reply within 30 seconds** — or the run is unattended — **skip the step**, record `Skipped (missing input)`, and continue. Never hard-stop the process. `[required]` inputs are always asked (never silently simulated) before a skip.
4. **Run the step** — draft the deliverable from the resolved inputs.
5. **Save the output** to the process-group folder as Markdown, and, when a `[simulate]` input was used, add a one-line "Inputs" note at the top of the deliverable naming any AI-simulated input so it isn't mistaken for verified data.
6. **Update the run-log row** for the step (status, run mode, input sources, output, timestamp).
7. **Report finish** (`✓ …` or `⊘ …`).

### Missing-input policy at a glance

```
input on shared folder?      ── yes ──►  use it (source: folder)
        │ no
        ▼
input [connector] + enabled? ── yes ──►  pull from connector (source: connector)
        │ no
        ▼
input marked [simulate]?     ── yes ──►  AI-simulate it (source: AI-simulated, flagged)
        │ no / not allowed / [required]
        ▼
ask user for the file, 30-second timeout
        │
   reply? ── yes ──►  use it (source: user)
        │ no (or unattended run)
        ▼
   SKIP the step (status: Skipped — missing input) and continue
```

## Unattended / autonomous runs

When the process is launched non-interactively (a scheduled task, a batch "run the whole process", or the user explicitly says "run start to finish with no input"):

- The **start-mode prompt** resolves immediately to its default — *only run steps not done*.
- Every **missing-input prompt** resolves immediately without waiting — `[connector]` inputs are pulled if a connector is live, `[simulate]` inputs are simulated, everything else is skipped.
- The process therefore completes end-to-end without pausing; the run-log captures exactly what was done, simulated, or skipped for later review.

## Run-log template (`_process/<skill-name>-run-log.md`)

The file is **written at the very start of the run** (step 1 of *How to run*), pre-seeded with every planned step as `Pending`, and each row is then updated in place as the step runs.

```markdown
# Run Log — <Process Name> (<skill-name>)

**Project:** <Project Name>
**Last run:** <date/time> · **Mode:** <starting | only-not-done | from-first | from-step N | rerun N> · **Unattended:** <yes/no>

| Step | Name | Status | Run mode | Inputs (source) | Output | Timestamp | Notes |
|------|------|--------|----------|-----------------|--------|-----------|-------|
| 1 | Develop Project Charter | Done | not-done | Charter-inputs.md (folder) | 01-Initiating/Project-Charter.md | 2026-08-13 09:14 | |
| 5 | Identify Stakeholders | Skipped (missing input) | not-done | Stakeholder-source (—) | — | 2026-08-13 09:16 | No file supplied within 30s |
| 8 | Create WBS | Pending | — | — | — | — | Seeded at run start; not yet reached |

**Status values:** `Pending` (seeded at start, not yet run) · `Done` · `Skipped (missing input)` · `Skipped (already done)` · `Simulated-input` · `Failed`

Any step still showing `Pending` after a run means the process did **not** end normally at that step — the pre-seeded log preserves exactly where it stopped.
```

Keep the run-log a living append-and-re-date file — one row per step per run, most-recent run at the top or clearly dated.

## Completion checklist

- [ ] Run-log written to disk at `_process/<skill-name>-run-log.md` **as the first action**, pre-seeded with every planned step as `Pending` (before parsing, prompting, or running any step)
- [ ] Run parameter parsed (or start-mode prompt shown with a 30-second timeout, defaulting to *only steps not done*)
- [ ] Every executed step announced (`▶`) and closed (`✓` / `⊘`) in the process dialog
- [ ] Each input resolved folder → connector → simulate → ask-30s → skip, with source recorded
- [ ] No step hard-stopped the process; unattended runs completed end-to-end
- [ ] AI-simulated inputs flagged in the deliverable and the run-log
- [ ] Run-log updated per step; closing summary written (done / skipped / simulated)
