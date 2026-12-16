---
name: "pm-redact"
description: "Convert an incoming PDF, DOCX, XLSX, meeting transcript, or email to Markdown and produce a redacted, project-safe version: strip passwords/secrets, genericize every company to \"Client\"/\"Supplier\", remove bank details, addresses, personal emails and last names (keep names as first-name + last-initial), and change financial figures to [amount] — while preserving the work, requirements, and terms the team needs. Use WHENEVER reading, ingesting, or summarising an incoming document, meeting, or email that may carry client/supplier-confidential, commercial, credential, or personal information, especially before sharing it with the team or copying it into deliverables. Trigger on \"redact\", \"mask\", \"sanitise\", \"hide client/supplier info\", \"team-safe/project-safe version\", or when another PM skill needs to read an external contract, SOW, invoice, or proposal. Prefer this over a raw file read for any contract, SOW, invoice, or credential-bearing document."
---

# PM — Redact (pm-redact)

Turns an incoming document — or a meeting transcript / email — into a **project-safe Markdown version** the delivery team can work from without being exposed to company identities, credentials, bank details, personal contact information, or commercial figures. The team needs **the context of the work** — scope, requirements, deliverables, terms — and nothing that belongs in a secure channel.

**Why this exists.** The project needs to know *what the work is*, not *who the parties are, how to pay them, or how to log into their systems*. Sensitive material moves through the proper channels, never through project deliverables:
- Passwords / secrets / keys → the password manager / secrets tool.
- Company, bank, and payment details → the finance system and signed contracts held by authorised parties.
- Contact details → the Stakeholder Register / team roster (the single source), keyed by first-name + last-initial.
- Code and requirements → the git repositories.

This skill is the **front door** for any other PM skill that reads an external contract, SOW, invoice, statement, or proposal (e.g. `pm-initiating`, `pm-planning`, `pm-requirements`, `pm-transcripts`). Redact first, then work from the `.md`.

---

## Before you start — consider a separate project and local processing

Two structural choices reduce exposure further, on top of the redaction rules below. Recommend them to the user; they are choices for the user/project setup, not something this skill can enforce on its own:

1. **Keep incoming source documents in a separate project from the main delivery project.** Store raw contracts, SOWs, invoices, transcripts, and emails in an intake project/folder that is distinct from the project workspace the team works in — not alongside redacted deliverables, and not shared with the wider team. This keeps unredacted material isolated by default: the main project workspace never has to hold an unredacted file even momentarily, and a mistake in one project doesn't expose the other.
2. **Consider running this skill with a local LLM instead of a cloud model.** Running this skill (or any AI processing) on Anthropic's cloud service means a copy of the document's source content is uploaded to Anthropic's U.S.-based servers to be read and processed, even though only the redacted output is kept. If document sovereignty, data residency, or a "raw source must never leave this machine/jurisdiction" requirement applies — for a particular client, contract, or region — perform Steps 1-2 (conversion and redaction) with a local/on-device LLM instead, and only bring the already-redacted `.md` output into a cloud-based session such as this one for anything downstream. Record which path was used (cloud or local) in the run log at Step 5 so the audit trail shows how the redaction was actually performed.

---

## Show your work

Narrate so the user always knows where they are:
- Announce each step on its own line, e.g. `▶ Step 1 — Convert to Markdown`.
- After producing a file, say what was produced and where, e.g. `✓ Saved 00-Sales/SOW-Phase1-REDACTED.md`.
- End by reporting the check result and the note sent to the originator.

---

## Start — call `pm-runcontroller`

**Before any step**, call **`pm-runcontroller`** (the PM run controller). It loads/creates the run log at `_process/pm-redact-run-log.md`, decides the run mode (only-not-done / from-first / from-step N), narrates each step's start and finish, and resolves each step's inputs (folder → connector → ask → skip) so a redaction run can go start-to-finish unattended. Honour any run parameter passed in (e.g. "rerun step 2"). If `pm-runcontroller` is unavailable, run the steps below yourself and still write the run log at the end.

The step list below is what the controller drives.

---

## Step 1 — Convert the document from external format to Markdown

Produce a faithful `.md` of the source **before** redacting — redaction is easier and auditable on text than on a binary, and you cannot redact what you did not read.

| Source | How to convert |
|--------|----------------|
| **PDF** | `pdftotext -layout <file> out.txt` (or the `pdf` skill). Scanned/image PDFs → OCR via the `pdf` skill first. Rebuild the extracted text as clean Markdown (headings, tables, lists) mirroring the document. |
| **DOCX** | The `docx` skill, or `pandoc <file> -t gfm`. Preserve headings, tables, numbered clauses. |
| **XLSX** | The `xlsx` skill; render each sheet as a Markdown table (one section per sheet), keeping headers and row labels. Cell values are assessed in Step 2. |
| **Meeting transcript** | Already text (or via `pm-transcripts`). Keep speaker turns, but reduce speaker names per Step 2. |
| **Email** | Capture subject/body. Treat headers (From/To/Cc), signatures, and direct-dial numbers as items to redact in Step 2. |

Convert the **whole** document, not a summary — a partial read risks leaking something you never saw.

## Step 2 — Redact

Apply these rules across the converted text. The principle: **keep the work and the terms; remove identity, credentials, contact, and money.**

1. **Passwords, secrets, keys, keystore/credential material** — remove entirely. Never reproduce a password, token, connection string, private key, or keystore detail. Replace with `[secret removed — share via the password/secrets tool]`.
2. **Company identification — client *and* suppliers** — replace every company name, trading name, group name, logo/letterhead reference, company registration number, and VAT number with the generic role: **"Client"** for the customer, **"Supplier"** for a vendor/partner. If several suppliers appear, disambiguate minimally (e.g. "Supplier (delivery partner)", "Supplier (bank)") without naming them.
3. **Bank details** — remove account numbers, sort codes, IBAN/BIC, and named bank institutions → `[bank details removed]` (or "the Client's nominated bank" where a reference is needed for the work).
4. **Addresses** — remove postal and site addresses → `[address removed]`.
5. **Personal email addresses & contact routing** — never print an email address, phone, or other personal contact detail in the output. Remove it and, in its place, **link the person to the Stakeholder Register / team roster by their first-name + last-initial** (e.g. `Janet L. — see Stakeholder Register`). The Stakeholder Register / team roster is the **single source of contact details**: whenever you *have* an email/contact for someone, or later *need* one to act (e.g. to notify the originator or a stakeholder), resolve it there keyed by first-name + last-initial, rather than embedding the address in a deliverable. If the person is not yet in the register/roster, note "add to roster" rather than pasting their raw contact.
6. **Names** — remove **last names**; keep the style **first name + last initial** (e.g. `Janet Lastwood` → `Janet L.`, `David Shuster` → `David S.`). Keep role titles alongside (e.g. "Janet L. (Project Manager)"). Applies to client and supplier people alike, and matches the key used by the Stakeholder Register / team roster (rule 5) so references line up.
7. **Financial information** — replace all monetary figures — `$`/£/€ amounts, contract totals, day/hourly rates, unit prices, cost-revealing day counts and effort estimates, payment-schedule amounts and instalment percentages, interest and fees — with **`[amount]`**. Strip stray currency symbols from headers whose values are redacted.

**Keep (do NOT remove)** — this is the value the team needs:
- Scope, deliverables, workstreams, requirements, acceptance criteria, milestones, obligations, and full terms & conditions.
- Non-financial numbers: item/record counts, resource-allocation percentages (e.g. "30% SME allocation"), completion-percentage milestones (e.g. "50% complete"), quantities, generic durations/notice periods that are contractual terms, and product/version names of technology.
- Public regulators and platform/technology vendors that are part of the work (e.g. tax authority, cloud platform) — these describe the work, not a private party. (A named commercial supplier the parties contract *with* still becomes "Supplier".)

When something is ambiguous — is this figure commercial? is this token a real name or a product? — prefer to redact and add a one-line note rather than leak.

**Use the Project Glossary if available.** If `03-Executing/Project-Glossary.md` exists, consult it to clean up and standardise terms — it is the project's language standard. Use it to tell a genuine product/technology name (keep) from a party name (redact), to apply the agreed generic labels and abbreviations consistently, and to resolve acronyms. When redaction settles a term (e.g. a canonical "Client"/"Supplier" mapping or a first-name + last-initial form), add or refine that term back into the glossary — it is a living document that needs no approval to update.

## Step 3 — Check and report

Prove nothing slipped through, then look beyond the fixed rules for anything else the context makes sensitive.

**Verify.** Scan every redacted file and investigate each hit:

```bash
grep -rn -iE "<real company names/variants>|<known last names>|@[A-Za-z0-9.-]+\.(com|co\.uk|net|org)|\+?[0-9][0-9 ()-]{8,}|[£$€][0-9]|[0-9],[0-9]{3}|IBAN|sort code|account (no|number)|password|secret|api[_ ]?key|BEGIN (RSA|PRIVATE)" <redacted-files>
```

Tune the pattern to the document. Confirm each hit is an intended non-financial number (e.g. an item count like `6,300`) or fix it. State plainly whether the scan is clean and list what you changed.

**Recommend other changes.** The rules above are a floor, not a ceiling. Given the specific document, actively flag anything else that should not sit in a project deliverable and say where it belongs instead — e.g. embedded credentials or connection strings (→ password/secrets tool), pricing or margin commentary (→ finance system), personal data beyond names (→ secure channel), source code or schema dumps (→ git repository), or signatures/wet-ink artefacts. Present these as recommendations for the user to confirm, rather than silently removing content that might be needed.

## Step 4 — Write out, delete the original, notify the originator

1. **Write** the redacted Markdown alongside the source with a clear suffix, e.g. `<name>-REDACTED.md`, in the same folder (or the folder the run specifies). Add a short confidentiality header: *"Project-safe version. Companies shown as Client/Supplier; names as first-name + last-initial; contact details via the Stakeholder Register / team roster; bank details, addresses, personal emails, credentials and financial figures removed. Sensitive items are handled via the password tool, finance system, and git repositories."*
2. **Delete the original** external file so the unredacted copy does not persist in the project workspace. (In Cowork, deletion may require an explicit file-delete permission — request it, then delete.) If deletion is genuinely blocked, move the original out of the shared project folder and say so.
3. **Notify the originator** — resolve their contact from the Stakeholder Register / team roster (by first-name + last-initial), then inform them that **their document was converted to Markdown and redacted for handling in this project**, that the original was removed from the project area, and that any company/bank/credential/personal details they need to share should go through the secure channels (password tool, finance system, git repositories, and the Stakeholder Register / team roster for contacts), not the project deliverables. If a messaging/email connector is available, offer to send it; otherwise produce the short note for the user to forward.

## Step 5 — Update the run log

Record in `_process/pm-redact-run-log.md`: source file(s), the generic labels used (Client / Supplier mapping), output file(s), the check result, any extra recommendations made, confirmation the original was deleted, and that the originator was notified. This keeps repeat runs consistent and gives an audit trail.

---

## Consistency across a project

Redaction must be **consistent across every document in the workspace** — one file saying "Client" while another still names the company defeats the purpose. Reuse the same Client/Supplier mapping and the same first-name + last-initial forms everywhere (matching the Stakeholder Register / team roster keys), and if other redacted deliverables already exist, match their conventions. The **Project Glossary** (`03-Executing/Project-Glossary.md`), where it exists, is the reference for this — check it for the agreed labels, abbreviations, and term standard, and grow it as new mappings are settled so every document draws from one source. Consider scanning sibling folders (`00-Sales/`, `01-Initiating/`, `02-Planning/`) for the same identifiers so the whole project stays project-safe, not just the one document you were handed.

## Completion checklist

- [ ] `pm-runcontroller` called; run log at `_process/pm-redact-run-log.md`
- [ ] Source converted **in full** to Markdown (PDF/DOCX/XLSX/transcript/email)
- [ ] Passwords/secrets/keys removed; companies → Client/Supplier; bank details, addresses removed; last names dropped to first-name + last-initial; financial figures → `[amount]`
- [ ] Emails/contacts not printed — linked to the Stakeholder Register / team roster by first-name + last-initial (or "add to roster")
- [ ] Work, requirements, and terms preserved; public regulator/technology names kept
- [ ] Verification scan run and reported clean (or residual noted); only intended non-financial numbers remain
- [ ] Extra context-specific recommendations surfaced (credentials → password tool, pricing → finance, code → git repo)
- [ ] Redacted `.md` saved with a clear suffix; **original deleted** (or moved out and noted)
- [ ] Originator notified (contact resolved via the register/roster) that their document was converted and redacted for project handling
- [ ] Run log updated with mapping, outputs, scan result, recommendations, deletion, and notification

Each redacted deliverable ends with a line noting it is a redacted, project-safe version and the date produced.
