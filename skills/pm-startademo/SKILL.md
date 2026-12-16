---
name: pm-startademo
description: Start a demo/pilot project by interviewing the project manager for the seed material a real client would normally supply, then draft a Statement of Work (SOW) from the answers. Asks six framing questions — company profile, business problem, proposed solution, budget/investment, cost of inaction, and optional supporting materials — then produces an SOW in Markdown that withholds the company name and generalizes any named vendor to "Supplier" from the start (budget figures are kept, as a target, not masked). Use when the user says "start a demo", "start a demo project", "spin up a demo/pilot", "create a sample/practice project", or needs a synthetic SOW to seed pm-initiating without a real client engagement. Produces 00-Sales/SOW-Draft.md.
---

# PM — Start a Demo (pm-startademo)

Gives a project manager who wants to **try the PM skills without a real client engagement** a fast way to generate the one input every downstream skill needs: a Statement of Work. Six short questions stand in for the business case, sales conversation, and SOW a real client would hand over. The answers are drafted straight into an SOW — **already anonymized**, so the output can go directly into `pm-initiating` without a separate `pm-redact` pass.

**Why this exists.** `pm-initiating` (Develop Project Charter) expects a business case / SOW as input. On a real engagement that document arrives from the client and goes through `pm-redact` first. For a demo, walkthrough, or practice run there is no real document and no real client — this skill fills that gap by interviewing the user directly and writing the SOW in already-redacted form, so a demo project can go from a blank folder to a running Charter in one sitting.

## Runs under pm-runcontroller

**Before Step 1**, call **`pm-runcontroller`**. It loads/creates the run log at `_process/pm-startademo-run-log.md`, decides the run mode, and narrates each step's start and finish. Every input in this skill is `[ask] [required]` — there is no folder or connector to source from, since the whole point is that nothing exists yet.

## Show your work

- Announce each step on its own line, e.g. `▶ Step 1 — Interview`.
- Ask the six questions **one at a time**, in order, waiting for an answer before moving on. Don't dump all six at once.
- After drafting, show the full SOW and ask the user to confirm or edit before saving.
- After saving, state what was produced and where, and name the next step (`pm-initiating`).

---

## Naming & redaction rules — applied from the start, not after

This SOW is written **already project-safe**, using the same placeholders as `pm-redact` produces, so no separate redaction pass is needed:

1. **Never write the real company name.** If the user names their company (or a real client they're roleplaying) while answering, do not carry it into the SOW. Refer to the company throughout as **"Company."**
2. **Any named vendor, agency, or delivery partner → "Supplier."** If more than one is mentioned, disambiguate minimally without naming it (e.g. "Supplier (delivery partner)", "Supplier (hosting)").
3. **The key stakeholder named in Q1 → first name + last initial only** (e.g. "Priya K."), matching the Stakeholder Register convention used elsewhere in this plugin. If the user gives only a first name, use that alone.
4. **Budget figures are kept, not masked.** Per this skill's purpose, cost information supplied in Q4 is a target/estimate for a demo, not a real commercial figure — write it in plainly. (This differs from `pm-redact` and `pm-initiating`'s redacted mode, which mask real financial figures; here there is nothing sensitive to protect.)
5. **Title the SOW from the work, not the company.** Derive a short generic project title from the proposed solution/outcome (e.g. "Website Relaunch," "CRM Implementation," "Field Service Mobile App") — never "<Company Name> Project."

If the check above ever turns up a real name that slipped through, fix it before saving — don't rely on a later pass to catch it.

---

## Step 1 — Interview the Project Manager

**Purpose:** Collect the six inputs a real client's SOW and sales conversation would otherwise supply.

Ask these questions in order, one at a time, in conversational language (the wording below is guidance for what to draw out, not a script to read verbatim):

1. **Company profile** — "Describe the company in a few sentences: what's their business, how big are they, where are they located, and who's the key stakeholder?"
2. **Business problem** — "Describe the business problem: what does the company want to do, what outcome are they after, and why are they doing this now?"
3. **Proposed solution** — "Describe the proposed change or solution in a few sentences."
4. **Budget** — "Describe the budget and any cost constraints — where is the investment coming from?"
5. **Cost of inaction** — "What happens if they don't do this project or change? What's their motivation?"
6. **Optional supporting materials** — "Anything else to add — workshop notes, draft business requirements, other background? Optional, skip if none."

Take answers as free text; don't force a rigid format. If an answer is thin, ask one clarifying follow-up before moving on rather than inventing detail — this is meant to reflect what the user actually knows about their demo scenario.

**Output:** six raw answers, held in-session (not yet saved).

---

## Step 2 — Draft & Confirm the SOW

**Purpose:** Turn the six answers into a Statement of Work, applying the naming & redaction rules as you write — not as a cleanup pass afterward.

**Process steps**
1. Apply the naming & redaction rules above while drafting every section — check each sentence for a slipped-through real name before it goes in the draft.
2. Map each answer to its section (1:1, per the template below).
3. Derive the SOW title from the solution/outcome (rule 5).
4. Show the full draft to the user and ask them to confirm or edit before saving.

**SOW template (`.md`):**

```markdown
# Statement of Work — <Generic Project Title>
*Draft — synthetic input material for a demo/practice project. Company name withheld; vendors shown as "Supplier."*

## 1. Company Overview
<Q1 answer, redacted: business, size, geography, key stakeholder as "First-name L.">

## 2. Business Problem & Desired Outcome
<Q2 answer: what Company wants to do, the outcome sought, why now>

## 3. Proposed Change / Solution
<Q3 answer>

## 4. Investment & Budget
<Q4 answer — figures kept as a target, not masked; note funding source if given>

## 5. Cost of Inaction
<Q5 answer: what happens if Company does not proceed; their underlying motivation>

## 6. Supporting Materials
<Q6 answer if provided, else "None supplied.">

## 7. Next Steps
Feed this SOW into `pm-initiating` (Develop Project Charter) as the business case / SOW input. No `pm-redact` pass is required — this document was written project-safe from the start.

*Draft | <date> | Prepared with pm-startademo*
```

**Output:** confirmed SOW draft, ready to save.

---

## Step 3 — Save & Hand Off

**Purpose:** Persist the SOW and point the user to the next process.

**Process steps**
1. Ensure `00-Sales/` exists (create if missing — this is the client-input folder `pm-projectclean` already anticipates alongside `00-Design`).
2. Save the confirmed draft as `00-Sales/SOW-Draft.md` (or a name the user prefers; don't overwrite an existing SOW-Draft without asking).
3. Update the run log at `_process/pm-startademo-run-log.md`.
4. Tell the user the file is saved and suggest running `pm-initiating` next, pointing it at `00-Sales/SOW-Draft.md` as the business case / SOW input.

**Output**
- `00-Sales/SOW-Draft.md`
- `_process/pm-startademo-run-log.md`
