---
name: "pm-transcripts"
description: "Read the transcript of a conversation, presentation or recording (VTT preferred; Google Meet transcript documents and Meetily exports also accepted) and turn it into project records: call summary, actions, questions, decisions (via pm-decisions), changes (via pm-changecontrol) and risks, with a draft summary email in chat for the user to send. Checks pm-operations for the meeting tools (Microsoft Teams, Google Meet, local Meetily) and takes the meeting link from the calendar. Does not record or transcribe audio or video. Use when the user says 'transcript', 'VTT', 'process this meeting', 'summarise this call', 'presentation notes', 'Meetily', 'run pm-transcripts', or when pm-manageteam imports a previous call."
---

# PM — Transcripts (pm-transcripts)

Reads a **conversation, presentation or recording** and turns it into structured project
records: a call-summary document, actions/tasks, questions, and entries routed to the
**Decision Log**, the **Change Register** and the **Risk Register** — then drafts the
circulation email in the chat.

**This skill does not record or transcribe.** It reads the transcript file produced by the
meeting or recording tool; **VTT** (`.vtt`) is preferred. **It connects with a calendar if one
is provided.**

**Where things are read from/written to:**

| Artefact | Path | Owner |
|---|---|---|
| Call summaries | `03-Executing/Meetings/Client/` (any Client-team attendee) or `03-Executing/Meetings/Internal/` (Core/Internal team only) | this skill |
| Team Roster | `03-Executing/Team-Roster.md` | `pm-onboarding` |
| Project Glossary | `03-Executing/Project-Glossary.md` | `pm-planning` |
| Decision Log | `03-Executing/Decision-Log.md` | `pm-decisions` (Mode B — call it, don't write directly) |
| Change Register | `04-Monitoring/Change-Register.md` | `pm-changecontrol` (Mode B — call it, don't write directly) |
| Risk Register | `04-Monitoring/Risk-Register.md` | this skill appends new risks directly (per `pm-riskmanagement`'s entry template); its weekly run reassesses them |
| PRD | `02-Planning/Product-Requirements-Document.md` | `pm-requirements` — cross-reference only |
| Process Improvement Log | `03-Executing/Process-Improvement-Log.md` | `pm-changecontrol` / this skill appends Process improvement ideas |
| Team Events Calendar | `03-Executing/Team-Events-Calendar.md` | `pm-manageteam` — mark the occurrence processed here for a recurring meeting |

## Progress command

When the user says **"show your progress"**, **"progress?"**, **"where are you up to?"**,
or any equivalent, immediately output a progress checklist covering every step below — this
command is valid at any point during a run, don't wait until the end.

Format:

```
## pm-transcripts — Progress

| Step | Description | Status |
|------|-------------|--------|
| 0 | Load the Project Glossary | ✅ Done / 🔄 In progress / ⬜ Not started / ⏭️ Skipped — <reason> |
| 1 | Check the meeting tools and get the transcript | … |
| 2 | Match the calendar event and meeting link | … |
| 3 | Classify: Client-facing or Internal | … |
| 4 | Extract content | … |
| 5 | Mask sensitive figures | … |
| 6 | Check for duplicates | … |
| 7 | Classify items (tasks / questions / decisions / changes / risks) | … |
| 8 | Route decisions, changes, and risks; update actions/tasks | … |
| 9 | Escalation check | … |
| 10 | Write the call-summary document | … |
| 11 | Draft the summary email in chat | … |
```

Status values: **✅ Done**, **🔄 In progress**, **⬜ Not started**, **⏭️ Skipped** (say why,
e.g. "no glossary found", "no calendar provided", "internal
meeting, no escalation required"), **❌ Blocked** (one-line reason).

After the table, add one sentence on what's happening next.

---

## Step 0 — Load the Project Glossary (if present)

Before finding or processing any transcript, check for `03-Executing/Project-Glossary.md`
(established by `pm-planning`'s governance logs). If it exists, read it and keep its
canonical forms in mind through Step 4 (Extract the content).

Transcription and dictation tools routinely mangle proper names — people, company names —
and project-specific acronyms/jargon. Wherever a transcript renders something that's
clearly a garbled variant of a glossary entry (phonetically close, or an obvious
mis-transcription), use the glossary's canonical form in the summary, actions, and log
entries you write — don't propagate the garbled version. If a variant is ambiguous, leave
it as transcribed rather than guessing.

The glossary may also record the project's **written language standard**. Write in the
stated language variant.

If the glossary doesn't exist yet, don't block — proceed as normal, but note in your final
report that no glossary was found (suggest running `pm-planning` to establish one,
especially on projects with several external parties or recurring name-transcription
errors).

**Keep it current.** If you encounter a name/term variant during extraction that isn't yet
in the glossary — a new person, company, acronym, or a garbled form of one already listed —
add a row for it. Mention what you added when reporting back.

## Step 1 — Check the meeting tools and get the transcript

Read `02-Planning/Tools-and-Technology.md` (from `pm-operations`) for the team's **meeting**,
**messaging** and **collaboration** tools and any separate recording tool. Do not ask again for
what is recorded there. If the file is missing, ask, and suggest `pm-operations`.

Then ask for the transcript (attached, or its path), guided by the tool:

| Tool | Where the transcript comes from | Format to expect |
|---|---|---|
| **Microsoft Teams** | The meeting's Recap in Teams, or the calendar event | `.vtt` (preferred) or `.docx` |
| **Google Meet** | The organiser's Google Drive, saved as a document | Google Doc, or a `.docx` / `.txt` copy; `.vtt` if the user has one |
| **Meetily** (local recorder, may be used with either platform) | An export the user saves from Meetily | `.txt`, `.docx` or Markdown; `.vtt` if their version offers it |

Menus, formats and licence requirements change; if the user cannot find the export, check the
vendor's current help pages.

- **Privacy with a local recorder:** Meetily keeps recording on the user's machine, but reading
  its export in Claude sends that content to Anthropic's servers. Say so once, and offer
  redaction first (a local tool if the content must not leave the machine, otherwise
  `pm-redact`). Read only the file the user provides: never open the recorder's database or
  audio files.
- Given **only audio or video**, explain that this skill does not record or transcribe.
- With no transcript, ask for it. Never build content from a calendar invite or from memory.
- Several files (a stopped and restarted recording): confirm the order and treat them as one.

Confirm the **source type**: **Conversation** (meeting, call, interview), **Presentation**
(demo, briefing: also note presenter, material shown and audience questions) or **Recording**
(any other recorded session).

Take speaker labels, timestamps, duration and talk-time from the file. If it has no speaker
labels or timestamps, say what cannot be measured and ask who spoke; do not guess.

## Step 2 — Match the calendar event and meeting link

If a calendar is connected or supplied (Microsoft 365 / Outlook with Teams, Google Calendar
with Meet), find the matching event by date, time and title, and confirm it with the user.
**The meeting link is in the calendar event:** take it from there, along with the title, date,
scheduled time, invitees and recurring series. Do not construct or guess a link. Treat
invitees as **invited**, not proof of attendance.

With no calendar, ask the user for the title, date and attendees. Do not require a calendar.

Either way, check `03-Executing/Meetings/` for an existing summary of the same date and title,
and say if it was already processed.

## Step 3 — Classify: Client-facing or Internal

Check attendees against `03-Executing/Team-Roster.md`. Any attendee whose Roster row is
**Team = Client** (or whose name carries the `(Client)` suffix) → **Client-facing**. All
attendees Core/Internal/External team → **Internal**.

This determines both the storage folder (Step 10) and whether commercially sensitive
commentary needs masking before it reaches anything Client-visible.

## Step 4 — Extract the content

- **Date, time, actual duration** — duration from the transcript timestamps; date and start time from
  the calendar or the user. Note if it differs meaningfully from the scheduled time.
- **Speaker talk-time** — from cue timestamps per speaker; if there are none, from word counts, and say so.
- **Topic summary** — chronological, who was involved in each topic, with timestamps if
  available.
- **Sentiment** — overall tone, and specifically flag any speaker showing negative
  sentiment.
  Rate **Team** and **Client** sentiment separately (Positive / Neutral / Mixed / Negative, or
  Not present), each with the topic behind it; `pm-statusreport` reads these.
- **Questions and comments, action items, decisions, changes, risks/issues** — see Step 7
  for the classification rules.
- **Proper names and terms** — resolve against the glossary loaded in Step 0 as you go;
  don't defer this to a cleanup pass at the end.

## Step 5 — Mask sensitive figures

Before any extracted content is written to files — the summary document, actions, the
Decision Log/Change Register/Risk Register entries, or the drafted email in Step 11 — mask
these two categories everywhere they appear, using the same convention `pm-redact` applies:

- **Dollar amounts.** Replace any monetary figure (e.g. "$50,000", "$1.2M", "50k") with the
  italicized word *amount*. Mask only the figure/currency, keep the surrounding sentence —
  e.g. "budget is $50,000" → "budget is *amount*".
- **Third-party supplier/vendor company names** (not the Client, and not the project's own
  delivery organisation) — replace with "Supplier", or "Supplier A"/"Supplier B" if the
  meeting names more than one and distinguishing them matters to the record.

Unlike `pm-redact`, **do not** strip attendee names or contact details here — this is an
internal working record and the Team Roster already governs who may see it (Step 3). If the
transcript itself came from an external document that needs full redaction (e.g. a shared
recording with an external party's other commercial detail embedded), run it through
`pm-redact` first and work from that copy.

Apply the masking consistently across every downstream artefact, not just the summary doc.
If it's unclear whether a mentioned company is a third-party supplier vs. the Client or
your own organisation, ask rather than guessing.

## Step 6 — Before writing anything new: check for duplicates

**This is the step most likely to prevent a real mistake.** Project content is often
already captured before this skill runs — someone may have logged tasks or decisions live
during or right after the meeting. Before creating any new action, decision, change, or
risk entry, grep for the meeting's date and for keywords from each topic/action item in:

- `03-Executing/Decision-Log.md`
- `04-Monitoring/Change-Register.md`
- `04-Monitoring/Risk-Register.md`
- `02-Planning/Product-Requirements-Document.md` (requirement mentions)
- `03-Executing/Process-Improvement-Log.md`
- `03-Executing/Team-Events-Calendar.md` (has this occurrence already been marked processed?)

If a matching entry already exists, **update or cross-reference it** — don't create a
duplicate. Say explicitly, when reporting back, which items were already covered vs. newly
created.

## Step 7 — Classification rules

Work through these in order. **Questions is the widest net and the default** — when
something doesn't clearly meet the bar for a task, decision, change or risk, it is a
question or comment, not nothing.

**Question / comment** — a question raised, or a general remark made, about a task,
process, feature or way of working. The catch-all for **information that matters but isn't
yet actionable**: explicitly not a task, decision, change or risk.

Log a question when someone:
- asks how something works, whether something is possible, or what happens in a given case
- comments on a task, process or feature — an observation, preference, concern, comparison
- raises something the meeting moved past without landing on an answer

Capture, for each one: **what was asked or said, who raised it, and how it was resolved** —
one of:
- **Answered** — record the actual answer given, not just that it was answered.
- **Parked** — raised but not clearly resolved. Record it as parked and leave it visible.
  **Do not quietly drop it, and do not inflate it into a task or risk to make it feel
  resolved.**
- **Converted** — it turned out to need real work; note what it became and cross-reference.

**The moderator's standing obligation: every question should end up with explicit
information behind it.** If it wasn't answered in the meeting, it stays parked as an open
item for the moderator to follow up. When reporting back, call out the parked ones
specifically.

**Task / action item** — a discrete unit of work someone owns.

**Decision** — within the project team's own authority: contingency spend, optional-scope
calls, non-milestone-impacting schedule moves, resource swaps of similar cost, technical
decisions within current scope. If the choice would move an agreed **baseline** (scope,
schedule, cost, quality), it is **not** a decision — it's a **change**.

**Change** — an explicit request for change to scope, schedule, quality, or cost that falls
*outside* the project team's own authority/contingency. Changes to resources or
requirements alone are generally not change requests. If it can be absorbed within existing
constraints, it's a **decision**, not a change. A topic still at "investigating with the
client" (not yet a formal ask) is a **question** or follow-up task, not a change — promote
it only once actually raised as a request.

**Risk** — an unrealized flaw, gap, or exposure (scope, security, requirements, resource,
schedule, budget, vendor, compliance). Once it has actually occurred, it's an issue, not a
risk. A concern voiced in passing is a **question/comment** until there is an identifiable
exposure with a plausible impact.

**Requirements** — cross-reference an existing `REQ-ID` in the PRD whenever a meeting
discusses one; don't create a new requirements record here (that's `pm-requirements`'s job
— flag a genuinely new requirement to the user instead).

**Deliverables / work packages** — cross-reference the WBS (`02-Planning/WBS.md`) when a
meeting discusses a specific work package; this skill doesn't maintain its own deliverables
registry.

**Improvements** — **Product** (a feature idea deferred to a later phase — flag it for
`pm-requirements`/the PRD backlog) or **Process** (an idea for improving how the team
collaborates — append to `03-Executing/Process-Improvement-Log.md`).

## Step 8 — Route decisions, changes, and risks; update actions/tasks

- **Decisions** — for each one, **call `pm-decisions` (Mode B — Record a decision)**,
  passing the topic, options considered, the decision made, rationale, decider, and
  category. `pm-decisions` owns `03-Executing/Decision-Log.md` — don't write to it
  directly.
- **Changes** — for each one, **call `pm-changecontrol` (Mode B — Process a change)**,
  passing the description, reason, requester, and date. `pm-changecontrol` owns
  `04-Monitoring/Change-Register.md`, assigns the follow-up task, and sets the
  decision-due date — don't write to it directly.
- **Risks** — append a new row directly to `04-Monitoring/Risk-Register.md`, using
  `pm-riskmanagement`'s entry fields (Risk ID, Description, Likelihood, Impact, Risk Score,
  Category, Trigger, Status, Mitigation/Change Tasks, Owner, Notes) and an assigned
  strategy (Mitigate/Change/Accept/Transfer/Avoid). `pm-riskmanagement` doesn't offer a
  chained "record one risk" mode — its next scheduled run will reassess what you logged.
- **Actions/tasks** — record each in this meeting's own summary (Step 10's Actions/Tasks
  table). If the assignee has been set up via `pm-collaborate` and has their own `TASKS.md`,
  offer to add the action there too so it shows up in their personal task system. If an
  action clearly belongs to an existing WBS work package, reference that work package
  rather than treating it as a freestanding item.
- **Recurring meeting?** If this occurrence corresponds to a series entry in
  `03-Executing/Team-Events-Calendar.md` (a Standup/Planning/Delivery-Demo `pm-manageteam`
  scheduled), mark that entry **Processed** with this meeting's date — don't confuse this
  series marker with the individual actions/decisions/changes/risks that came *out of* the
  meeting's content (those are handled per the bullets above).

## Step 9 — Escalation

If high-severity risks or changes are raised, or overall sentiment is low, notify the
**Internal/Delivery PM** and the **Account Manager** (from the Team Roster / Charter) to
review the summary — unless both were already on the call, in which case a passive note in
the summary is enough.

Parked questions don't warrant escalation on their own, but list them explicitly when
reporting back so the moderator sees what's outstanding.

## Step 10 — Write the call-summary document

**Where:** `03-Executing/Meetings/Client/` if any Client-team attendee was present (Step 3),
otherwise `03-Executing/Meetings/Internal/`.

**Filename:** `YYYY-MM-DD_<short-title>-Summary.md` (or
`YYYY-MM-DD_<Person1>-<Person2>_<short-title>-Summary.md` for 1:1s).

**Remember:** dollar amounts and third-party supplier names must already be masked per Step
5 before this document is written.

**Template:**

```markdown
# <Meeting Title> — Call Summary

**Date:** <date>
**Time:** <start–end, timezone, if known> (scheduled <window> if different)
**Duration:** <from the transcript, or "Unknown">
**Type:** <Client-facing | Internal> — <Conversation | Presentation | Recording>
**Source:** <transcript file name> — <Microsoft Teams | Google Meet | Meetily | other>
**Meeting link:** <from the calendar event, otherwise "Not provided">
**Attendees (spoke or confirmed):** <list, roles>
**Invited, not confirmed as attending:** <list, "None", or "Unknown">

## Speaker Talk-Time
<table or list; state how it was measured>

## Summary
<chronological topic summary>

## Sentiment
* **Team:** <Positive | Neutral | Mixed | Negative | Not present> — <topic behind it>
* **Client:** <Positive | Neutral | Mixed | Negative | Not present> — <topic behind it>

<overall tone; call out any speaker with negative sentiment; note if inferred indirectly>

## Decisions
<new decisions logged via pm-decisions (with DEC-### IDs), or "None new" with a pointer to
what was reconfirmed>

## Changes
<new/potential changes logged via pm-changecontrol (with CR-### IDs), classified per Step
7, or "None raised">

## Questions
| # | Question / Comment | Raised by | Status | Answer / Disposition |
|---|---|---|---|---|
<one row each. Status is Answered, Parked, or Converted → action reference. For Answered,
record what was actually said. For Parked, say plainly that no clear answer was given.>

## Risks / Issues
<new Risk Register rows added (with R-### IDs), or "None new">

## Deferred / Future Items
<items noted but not actioned yet — Product improvements, WBS/PRD cross-references>

## Actions / Tasks
| # | Action | Owner | Reference |
|---|---|---|---|
<one row per item; mark which are new vs. already-tracked (Step 6); note if also added to
the owner's personal TASKS.md>

## Notes
<anything else worth recording, including limits such as unlabelled speakers or a partial file>

## History
- <date>: Call held (<attendees>), <time range>. <one-line rollup of key outputs>.
```

Tell the user what you're about to do (which meeting, what you found, what's new vs.
already covered) and get their go-ahead before writing files or calling `pm-decisions` /
`pm-changecontrol` / appending to the Risk Register. Include the parked questions in that
summary — they're the items most likely to need the moderator's judgement.

## Step 11 — Draft the summary email in chat

After the summary document is written, always produce the **circulation email as a draft in
the chat** — subject and body, ready for the user to copy into their mail client. Do not
open a mail client, do not build a compose deep link, do not write a launcher file, and do
not use a connected send or draft tool. The draft is chat output; what happens to it next
is the user's decision.

### 11.1 Write a condensed body — readable prose, no Markdown

**Do not put the summary file's raw Markdown in the email.** It renders as literal `#`,
`|`, `**`, and backtick characters in a mail client, and the full file is far longer than
anyone will read in an inbox. Write a **separate, condensed body**.

Rules for the body:
- **Plain text only.** No headings, tables, bold, backticks, or Markdown links. Use SHORT
  CAPITALISED LINES as section headers and blank lines to separate blocks. Hyphens for list
  items are fine.
- **Prose, not fragments.** Write decisions and outcomes as full sentences someone can
  understand without the source document.
- **Roughly 250–400 words**, and keep the body **under about 2,000 characters** — a summary
  read on a phone between meetings, not the full record.
- **Cover, in this order:** meeting title and date/time; who attended and who was invited
  but didn't; what was covered; decisions agreed (plain language, with IDs in parentheses);
  questions parked (the moderator needs these visible); next steps with owners and dates; a
  one-line note on whether any changes or risks were raised; the next session; and finally
  a pointer to the full summary file by path.
- Apply the Step 5 masking and the glossary's language standard here too.

### 11.2 Present the draft in chat

- **Subject** on its own line: `<Meeting title short form> (<date>) — call summary`
- **Recipients** — say who you'd suggest, but leave the actual To/Cc for the user to fill
  in. Only state recipients when the user has named them.
- **Body** in a fenced code block, so it copies out verbatim.

Then say plainly that nothing has been sent, and the body is ready to paste into a new
message.

### 11.3 Keep it short enough to be read

If the draft is running past roughly 2,000 characters, cut it rather than shipping
something that gets skimmed. The full detail is already in the summary document.

### 11.4 Nothing outside the chat

Do not open a mail client or any other app, do not build a compose deep link, do not write
an HTML launcher file, and do not use a connected send or draft-creation tool even if one is
available. If the user explicitly asks for it to be put somewhere else, do that instead —
this is a default, not a prohibition on following an instruction.

### 11.5 Never send

Drafting is fine unprompted. **Sending is not** — that requires the user's explicit
go-ahead. Leaving the draft in chat keeps the send decision entirely with them.

---

## Completion checklist

- [ ] Project Glossary loaded (or its absence noted)
- [ ] Meeting tools checked in `pm-operations` output; transcript read and source type confirmed
- [ ] Calendar event matched and meeting link taken from it, if a calendar was provided
- [ ] Classified Client-facing vs. Internal against the Team Roster
- [ ] Content extracted: talk-time, topic summary, sentiment, questions/actions/decisions/
      changes/risks
- [ ] Dollar amounts and third-party supplier names masked everywhere they appear
- [ ] Existing logs/registers checked for duplicates before writing anything new
- [ ] Decisions routed to `pm-decisions`, changes routed to `pm-changecontrol`, new risks
      appended to the Risk Register, actions recorded (and offered into the owner's
      `TASKS.md` where applicable)
- [ ] Recurring-meeting occurrence marked Processed in the Team Events Calendar, if
      applicable
- [ ] Escalation checked (high risk/change or low sentiment → PM + Account Manager)
- [ ] Call-summary document written to `03-Executing/Meetings/Client/` or `/Internal/`
- [ ] Circulation email drafted in chat (never sent) per Step 11

---

## Run log

Every run appends a row to **`_process/pm-transcripts-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-transcripts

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

`pm-maturityassessment` scores **10.2 Manage Communications; 13.3 Manage Stakeholder Engagement** from these rows — a run with no row counts as manual work, however good its output.
