---
name: "pm-security"
description: "Solicit the security constraints, goals and requirements during planning with a structured set of questions, recommend best practices for the customer's domain, industry and business model, and record them for design, testing and risk. A chained sub-skill of pm-planning, run after requirements are collected and before pm-design. Use when the user says 'security', 'security requirements', 'security goals', 'security constraints', 'data protection', 'privacy', 'compliance requirements', or 'run pm-security'."
---

# PM Security

Find out **what the solution must protect, what limits apply and what must be true** before it
is designed. A chained sub-skill of `pm-planning`, run after Collect Requirements
(`pm-requirements`) and before `pm-design`.

| This skill | `pm-design` |
|---|---|
| **What** security is needed: constraints, goals, requirements | **How** it is met: the security design |

**Deliverable:** `02-Planning/Security-Requirements.md`

## Inputs

- `02-Planning/Product-Requirements-Document.md` — requirements `[folder] [required]`
- `01-Initiating/Project-Charter.md`, `Stakeholder-Register.md` — context and who to ask `[folder]`
- Contract, SOW, client security policy or questionnaire `[folder] [connector]`
- `02-Planning/Tools-and-Technology.md` — environments and tools, if it exists `[folder]`

Offer `pm-redact` before reading client documents. **Never ask for or record passwords, keys,
tokens or details of unfixed weaknesses in a live system.**

## Step 1 — Prepare

Read the inputs and fill in any answers they already give, with the source. Ask who can answer
on security. Offer either to ask the questions here, a few at a time, or to produce a
questionnaire to send. Never send it yourself.

## Step 1a — Profile the customer

Confirm these before recommending anything. They decide how strict to be.

1. **Customer type:** government or public body, regulated business, other business, non-profit?
2. **Domain and industry:** for example defence, health, finance, education, retail, construction.
3. **Business model:** B2B, B2C, B2G, marketplace, subscription software, internal system?
4. **Size and capability:** staff numbers; is there anyone responsible for IT or security?
5. **Where** the customer, its users and its data are.
6. **What data** is handled: public, internal, personal, financial, health, government classified.
7. **Who relies on it:** do their customers or contracts impose security requirements?

8. **Certifications (customer only):** does the customer's company hold ISO certification, or is it trying to get it
   (for example ISO 27001 security, ISO 9001 quality, ISO 27701 privacy, ISO 42001 AI)?
   Does it hold or want any other certification or attestation (for example SOC 2, PCI DSS,
   Cyber Essentials, CyberSecure Canada, FedRAMP, CMMC)?

Do not ask about the supplier's own certifications: they belong to the sales process, not the
project.

For each one, record: **status** (certified, in progress, planned, lapsed, none), scope,
certification body, expiry or next audit date, or target date.

- **Certified:** ask for the policies and controls in scope; the project must follow them and
  keep audit evidence. Check whether this project and its systems fall in scope.
- **In progress or planned:** align recommendations and timing with the certification work.
- **None:** do not assume one is wanted. Raise it only if a contract, law or customer needs it.

Record certification status as stated; ask for the certificate if it matters to a requirement.
Pass ISO 9001 or other quality certifications to `pm-qualityplan`.

Propose a **security posture** and let the user confirm or change it:

| Posture | Typical customer | Approach |
|---|---|---|
| **High assurance** | Government, defence, critical infrastructure, suppliers to them | Mandated controls, formal assessment and authorisation, evidence for each control. Little flexibility |
| **Regulated** | Health, finance, insurance, anyone taking card payments | Obligations fixed; method flexible where the rule allows; audit evidence kept |
| **Standard** | Mid-size business, B2B software | Recognised framework chosen by risk and customer demand |
| **Proportionate** | Small business with low-sensitivity data | Essential controls first; flexible, low-cost, using what the platform already provides |

**The strictest factor wins.** A small business that supplies government, or holds health or
card data, is not "proportionate" for that data. Flexible never means no controls.

## Step 2 — Ask the questions

Ask only what is not already answered. Accept "don't know": record it as an open question with
an owner. Do not answer for the user.

### Constraints — what limits us

1. Which laws and regulations apply, and in which countries?
2. Which standards, certifications or audits must be met (for example ISO 27001, SOC 2, PCI DSS)?
3. Which client or company security policies apply? Please share them.
4. Where must data be stored and processed? Any residency limits?
5. Which platforms, identity provider, hosting or tools are mandated or forbidden?
6. Are there contract terms on security, privacy, audit rights or breach notification?
7. Who may access the systems and data: staff, contractors, suppliers, offshore, AI tools?
8. What time, budget, skill or legacy-system limits affect security?

### Goals — what we are trying to achieve

1. What are the most important things to protect?
2. What would be the worst security outcome for the business?
3. Rank confidentiality, integrity and availability for this solution.
4. How much security risk is acceptable, and who accepts it?
5. What must users and customers be able to trust?
6. How will we know security is good enough to go live?

### Requirements — what must be true

| Area | Questions |
|---|---|
| Data | What personal, financial, health or sensitive data is held? How is it classified? How long is it kept, and how is it deleted? |
| Identity and sign-in | Who signs in? Single sign-on? Multi-factor? Password and session rules? |
| Access | Which roles exist and what may each see and do? Who approves and reviews access? |
| Protection | What must be encrypted, in transit and at rest? How are secrets managed? |
| Integrations | Which systems connect, what data moves and how do they authenticate? |
| Logging and monitoring | What must be logged, who reviews it, how long is it kept? |
| Availability and recovery | How much downtime and data loss is tolerable? Backup and restore expectations? |
| Incidents | Who must be told, how quickly? Who leads the response? |
| Testing | Is code scanning, vulnerability scanning or penetration testing needed? By whom, and when? |
| Third parties | Which suppliers hold or access data? What assurance is required of them? Which certifications must third-party products, platforms and services in the design hold (for example ISO 27001, SOC 2, PCI DSS, FedRAMP), and are they current? |
| Operations | Patching, leaver access removal, security training? |

Follow up where an answer opens a new question.

## Step 2a — Recommend best practices

Recommend practices that fit the profile. Start points, **to be checked, not assumed**:

| Situation | Frameworks to consider |
|---|---|
| US federal government and its cloud suppliers | NIST SP 800-53, FedRAMP; CMMC for defence contractors |
| Other governments | The national or provincial government security standard that applies |
| Card payments | PCI DSS |
| US health data | HIPAA |
| Personal data | The privacy law where the people are (for example GDPR, PIPEDA) |
| B2B software and service providers | ISO 27001, SOC 2 |
| Web applications | OWASP ASVS |
| Small organisations | CIS Controls Implementation Group 1; CyberSecure Canada; Cyber Essentials (UK) |

**Before recommending, search the web** for the current version and status of each framework
or law you name, prefer the issuing body's own page, and record the source and date. Rules
change: report a proposed change as proposed. If you cannot search, say the list is unverified.

**Essential controls for every posture:** multi-factor sign-in, least-privilege access with
leaver removal, timely patching, encrypted data, tested backups, logging, an incident contact
and plan, and security awareness.

By business model, also raise:

- **B2C:** consent, privacy notice, account takeover and fraud protection, data requests
- **B2B / subscription software:** tenant separation, single sign-on, customer audit requests
- **B2G:** data residency, personnel screening, procurement security clauses
- **Marketplace:** seller and buyer verification, payment handling, abuse reporting
- **Internal system:** integration with the company identity provider, role reviews

Present each recommendation as:

| Practice | Why it fits this customer | Must / Should / Could | Source or obligation | Effort (Low / Medium / High) | Accept? |
|---|---|---|---|---|---|

Mark which are **obligations** (stated by law or contract) and which are **advice**. Keep the
list short enough for the customer to act on. Only accepted items become `SEC` requirements.
Record declined advice, with who accepted the risk.

## Step 3 — Write the requirements

Turn answers into testable statements, show them and **wait for confirmation**.

| ID | Type (Constraint / Goal / Requirement) | Statement | Priority (MoSCoW) | Source | Linked REQ | How verified | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| SEC-001 | | | | | | | | Draft |

Mark your own suggestions **Proposed** until a person accepts them. Record legal and
regulatory obligations **as stated by the user or client**; you are not giving legal advice or
certifying compliance, and a qualified person should review the result.

## Step 4 — Save and hand off

Save `Security-Requirements.md`: context · customer profile and posture · certifications and their status · recommendations accepted and declined · constraints · goals · requirements · open questions
· conflicts · approvers · `Version | Date | Author | Status`. Mark it confidential and ask who
may see it.

Then:

- requirements for the product → add to the PRD and RTM through `pm-requirements`
- design → `pm-design` (Security Design must trace to each `SEC` ID, including the certifications required of third-party products and services)
- gaps and concerns → list as potential issues (not risks)
- verification → `pm-testing` (security test cases)
- add a short `## Security` summary and link to the Project Management Plan
- offer `pm-acceptance` once reviewed and at version 1.0

On an agile project, agree the constraints, goals and baseline requirements in planning, then
revisit them each iteration. A change to an approved security requirement goes through
`pm-changecontrol`.

---

## Run log

Every run appends a row to **`_process/pm-security-run-log.md`**. Create the file if it does not exist,
with the standard header used by the other PM run-logs:

```markdown
# Run Log — pm-security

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

When this skill runs as a chained step of `pm-planning` (or another process skill), write **both**: the caller's row is written by the caller through `pm-runcontroller`, and this skill writes its own row here.
