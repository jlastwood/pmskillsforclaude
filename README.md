# PM Skills for Claude

<a href="https://buymeacoffee.com/thepmmonitor"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="40"></a>

PM Skills help you run a project with Claude, from the first idea to close-out. Each skill walks you through one piece of project management: it asks questions, drafts the document or record, and waits for you to confirm.

The set follows the PMBOK 6 structure of 5 process groups, 10 knowledge areas and 49 processes, with an iterative way of delivering.

**You stay in charge.** The skills prepare and recommend. People approve, decide, sign and send.

**Run these skills from Claude Code on desktop.** This README describes plugin version **0.2.27**.

## Introduction: how PM Skills help, and what they save

### How they help

A project manager's week is split between judgement work (deciding, negotiating, leading people) and administration (writing up, chasing, reconciling and reporting). PM Skills take on most of the administration so the project manager can spend more time on the judgement work.

- **Drafting.** Charters, plans, registers, status reports and close-out records are drafted from what is already in the project folder, so the project manager edits rather than writes from a blank page.
- **Processing communications.** `pm-transcripts` turns a meeting transcript into actions, decisions and changes, files each one with the skill that owns that record, and flags potential issues. `pm-google` does the same search across project mail and documents.
- **Keeping records consistent.** Each record has one owning skill, so the Risk Register, Decision Log and change register stay in one format and are updated the same way every time.
- **Weekly control.** `pm-monitoring`, `pm-statusreport`, `pm-costreport` and `pm-qualityreport` gather the evidence and produce the Red/Amber/Green view, CPI and SPI, so the weekly review starts from a finished draft.
- **Knowing what to do next.** `pm-executing` checks the project folder and tells you what is due, overdue or missing.
- **Showing the process was followed.** Every run is logged, and `pm-maturityassessment` turns those logs into evidence for audits, clients and lessons learned.

### Will it reduce the time a project manager spends and bills?

**For most projects, yes, on the administrative share of the role.** The saving comes from tasks that are mostly writing, collating and reformatting:

| Task | Without the skills | With the skills |
|---|---|---|
| Writing plans and registers | Written from scratch or adapted from a template | Drafted from the charter and earlier plans, then reviewed |
| Meeting follow-up | Notes typed up, actions and decisions copied into each log | Transcript processed, items filed, project manager checks them |
| Weekly status and cost reporting | Data gathered from several places and reformatted | Report drafted from the logs, registers and timesheets |
| Change, risk and decision logging | Entered by hand, often late | Picked up from the meeting or email that surfaced it |
| Audit and close-out evidence | Assembled at the end | Built up as you go in the run logs |

**What it does not reduce:**

- **Time spent with people.** Meetings, workshops, negotiation, escalation and team leadership take as long as they did.
- **Decisions and approvals.** People still approve, decide, sign and send.
- **Review time.** Every draft needs to be read before it is approved. This is new work, and it is smaller than writing the draft, but it is not zero.
- **Learning and set-up.** The first project takes longer while the folder, connectors and team are set up.

**What this means for billing:**

- **Time and materials:** fewer project manager hours on administration should mean fewer hours billed, provided the time saved is not simply absorbed by other work.
- **Fixed price:** the price does not change, but the same management effort costs less to deliver, which protects the margin.
- **Either way:** the project manager's time moves towards stakeholders, risk and delivery, which is where it has the most effect on the outcome.

**Measure it, don't assume it.** How much time is saved depends on the size of the project, how much of its communication is captured (transcripts, email) and how the project manager works. To see the real effect on your project, record project manager hours by activity with `pm-timerecord`, compare them with a similar project run without the skills, and track the cost through `pm-costreport`.

## Before you start

1. **Install the `pm-skills` plugin** in Claude.
2. **Give Claude your project folder.** It should have these folders:

   | Folder | What goes in it |
   |---|---|
   | `01-Initiating` | Charter, stakeholders, project profile |
   | `02-Planning` | Plans, requirements, schedule, cost baseline |
   | `03-Executing` | Team roster, decisions, meetings, issues, timesheets |
   | `04-Monitoring` | Status, quality and risk reports, change register |
   | `05-Closing` | Close-out records and lessons learned |
   | `_process` | Run logs: every skill adds a row each time it runs |

3. **Connect your communications and project tools (recommended).** A read connection lets the skills find decisions, changes, meeting notes and progress. For Gmail and Google Drive, run `pm-google`.

   Your project tools are identified in planning (`pm-operations`). Some are needed during planning, such as the wiki, specs and backlog, and can be connected then. Others, such as code editors and deployment pipelines, are not available until they are set up at the beginning of executing:

   | Area | Tools |
   |---|---|
   | Planning and knowledge | Project and backlog tracking, wiki and specs |
   | Communication | Communications (meetings), email, messaging |
   | Build | Version control, code editors, AI coding assistants, design tools |
   | Test and release | Bugs, test scripts, automated test, deployment and pipelines |
   | Oversight | Security, engineering analytics |

## How to use a skill

Ask for it by name, for example:

- "Run pm-initiating"
- "Run pm-planning"
- "Run pm-transcripts on this transcript"
- "What should I do next?" (`pm-executing`)

When you start a whole stage, you can choose to run everything, start from a later step, or run only what is not done yet:

- "Run pm-planning from step 5"
- "Rerun step 8"
- "Only run steps not done"

**Watch the defaults.** If you do not answer a prompt within about 30 seconds, or the run is unattended, the run carries on. It may skip a step, or fill a missing input with an AI-made stand-in where the skill allows it. Stand-ins are marked at the top of the document. Check them before you rely on them.

## A typical project

1. **Start.** `pm-initiating` creates the charter, stakeholder list, project profile, first project glossary and a draft Risk Register.
2. **Plan.** `pm-planning` builds the plan, calling the specialist planning skills as it goes.
3. **Execute.**
   - **First two weeks:** set up what the team needs to work.
     - **Team:** add people (`pm-onboarding`), agree how you will work (`pm-developteam`), and connect each person's tasks, calendar and email (`pm-collaborate`).
     - **Infrastructure:** buy or contract what you need and set up environments (`pm-procurement`).
     - **Testing:** create the test plan, collect the client's acceptance criteria and prepare test cases (`pm-testing`).
   - **Design (agile projects):** planning covers only the high-level design. Most design happens here, before each iteration is built (`pm-design`).
   - **Deliver (Team Members):** use `pm-executing` day to day and run `pm-testing` weekly. Record meetings and decisions, and record each delivery (`pm-delivery`).
   - **Accept (Product Owner):** review each delivery, then accept or reject it (`pm-acceptance`).
4. **Monitor.** Report progress, quality, risk and changes each week or iteration.
5. **Close.** `pm-closing` gets final acceptance and captures lessons learned.

No client documents yet? `pm-startademo` asks six questions and drafts a practice Statement of Work.

## Gates

A gate is what you need in place, and approved by people, before moving to the next phase.

| From | To | Gate | What must be approved |
|---|---|---|---|
| Initiating | Planning | **Charter** | The Project Charter |
| Planning | Executing | **Plans** | The Project Management Plan and its supporting plans |
| Executing | Closing | **Delivery and acceptance** | The work is delivered and formally accepted |

Monitoring and control has no gate of its own: it runs alongside the work.

## RACI

Who is involved in each phase, for the four human roles. **R** does the work, **A** is accountable, **C** is consulted, **I** is informed.

| Phase (main skill) | Product Owner | Process Owner | Architecture & Operations | Team Members | Who approves |
|---|---|---|---|---|---|
| Initiating (`pm-initiating`) | C | – | – | – | Sponsor approves the Charter |
| Planning (`pm-planning`) | C | C | R | C | Sponsor approves the baselines |
| Executing (`pm-executing`) | C | I | C | R | Team and project manager |
| Acceptance (`pm-acceptance`) | R | – | – | C | Product Owner accepts or rejects |
| Monitoring and control (`pm-monitoring`) | C | – | – | R | Project manager reviews the report |
| Closing (`pm-closing`) | C | R | – | C | Sponsor accepts close-out |

- **Product Owner:** owns the product being changed. This group includes functional managers and business process owners.
- **Process Owner:** the project managers, who own the project management process.
- **Architecture & Operations:** own the technical environment and tools, and are accountable for `pm-operations`, `pm-security` and `pm-design`.
- **Team Members:** deliver the work.

This table shows each phase's main skill. Other skills can differ. The [full RACI](references/PM-Agent-Personas-and-RACI.md) covers every skill and the agent personas that are accountable for most of them.

## The skills

### Starting

| Skill | Use it to |
|---|---|
| `pm-startademo` | Create a practice Statement of Work for a demo project |
| `pm-initiating` | Write the Project Charter, identify stakeholders, profile the project, start the glossary and draft the Risk Register |
| `pm-stakeholder` | Analyse who has influence, who uses the result and how to engage them |

### Planning

| Skill | Use it to |
|---|---|
| `pm-planning` | Build the overall Project Management Plan |
| `pm-scopeplan` | Decide how scope will be defined and controlled |
| `pm-requirements` | Collect and prioritise requirements, trace them and draft the test plan |
| `pm-security` | Ask about security constraints, goals and requirements, and recommend practices that fit the customer |
| `pm-design` | Turn requirements into design documents: architecture, data model, user interface, outputs and reports, and security. High level only on agile projects |
| `pm-resourceplan` | Work out which roles you need and who is responsible for what |
| `pm-scheduleplan` | Build the schedule, critical path and milestones |
| `pm-msproject` | Produce files you can import into Microsoft Project |
| `pm-costplan` | Capture cost goals and constraints and set the cost baseline |
| `pm-qualityplan` | Set quality standards, tests and the Definition of Done |
| `pm-operations` | Identify the project tools, technology and environments |
| `pm-communication` | Plan who hears what, when and how |
| `pm-procurementplanning` | Decide what to buy or contract |

### Executing

| Skill | Use it to |
|---|---|
| `pm-executing` | Find out what to do next and run team ceremonies |
| `pm-onboarding` | Add people, equipment and licences to the roster |
| `pm-offboarding` | Remove someone and hand over their work |
| `pm-collaborate` | Help a team member set up their tasks, calendar and email |
| `pm-developteam` | Agree ways of working and plan training |
| `pm-manageteam` | Set up the meeting and reporting calendar |
| `pm-procurement` | Choose suppliers, record agreements and get them ready |
| `pm-design` | Detail the design before each iteration (agile projects) |
| `pm-testing` | Create the test plan and test cases, then run the weekly test cycle |
| `pm-delivery` | Record a delivery (publish, present, test results) and send it for acceptance |
| `pm-transcripts` | Turn a transcript (VTT, Google Meet or Meetily export) into actions, questions, decisions and changes, with potential issues flagged, attendance and sentiment (it does not record) |
| `pm-decisions` | Keep the Decision Log |
| `pm-acceptance` | Ask for sign-off and record the answer |
| `pm-timerecord` | Import timesheets from CSV or Excel |

### Monitoring and control

| Skill | Use it to |
|---|---|
| `pm-monitoring` | Review every knowledge area weekly with a Red/Amber/Green report |
| `pm-statusreport` | Produce the status report you circulate |
| `pm-qualityreport` | Score quality and start the quality actions that are due |
| `pm-costreport` | Track actual cost against the cost goals, with CPI and SPI |
| `pm-riskmanagement` | Keep the Risk Register and review risks weekly |
| `pm-changecontrol` | Log, assess and decide change requests |

### Closing

| Skill | Use it to |
|---|---|
| `pm-closing` | Close contracts, get final acceptance and record lessons learned |

### Helpers

| Skill | Use it to |
|---|---|
| `pm-runcontroller` | Control which steps run (stage runs call it for you) |
| `pm-google` | Read project mail and files from Gmail and Google Drive, without changing them |
| `pm-redact` | Make a team-safe copy of a contract, email or transcript |
| `pm-maturityassessment` | Score how well the project follows the 49 processes |
| `pm-closesession` | Save a short record of your working session (only when named) |
| `pm-projectclean` | Empty a test project. **This permanently deletes documents** |

## How the skills map to PMBOK

Every one of the 49 PMBOK 6 processes is carried out by at least one skill. Where two skills share a process, each does part of it; for example, `pm-statusreport` circulates the status and `pm-monitoring` does the full weekly control review.

| Knowledge area | Initiating | Planning | Executing | Monitoring and control | Closing |
|---|---|---|---|---|---|
| **Integration** | 4.1 Charter: `pm-initiating` | 4.2 Project Management Plan: `pm-planning` | 4.3 Direct and manage work: `pm-delivery`, `pm-executing`<br>4.4 Manage knowledge: `pm-decisions`, `pm-executing` | 4.5 Monitor and control work: `pm-statusreport`, `pm-monitoring`<br>4.6 Change control: `pm-changecontrol` | 4.7 Close project or phase: `pm-closing` |
| **Scope** | | 5.1 Plan scope management: `pm-scopeplan`, `pm-requirements`<br>5.2 Collect requirements: `pm-requirements`<br>5.3 Define scope, 5.4 Create WBS: `pm-planning` | | 5.5 Validate scope: `pm-acceptance`<br>5.6 Control scope: `pm-monitoring` | |
| **Schedule** | | 6.1–6.5 Plan to develop schedule: `pm-scheduleplan` | | 6.6 Control schedule: `pm-monitoring` | |
| **Cost** | | 7.1–7.3 Plan, estimate, budget: `pm-costplan` | | 7.4 Control costs: `pm-costreport`, `pm-timerecord` | |
| **Quality** | | 8.1 Plan quality: `pm-qualityplan` | 8.2 Manage quality: `pm-qualityreport`, `pm-testing` | 8.3 Control quality: `pm-qualityreport`, `pm-testing` | |
| **Resource** | | 9.1 Plan resources, 9.2 Estimate resources: `pm-resourceplan` | 9.3 Acquire: `pm-onboarding`<br>9.4 Develop team: `pm-developteam`<br>9.5 Manage team: `pm-manageteam` | 9.6 Control resources: `pm-monitoring` | |
| **Communications** | | 10.1 Plan communications: `pm-communication` | 10.2 Manage communications: `pm-transcripts` | 10.3 Monitor communications: `pm-monitoring` | |
| **Risk** | | 11.1 Plan risk: `pm-planning`, `pm-riskmanagement`<br>11.2–11.5 Identify, analyse, plan responses: `pm-riskmanagement` (first draft called by `pm-initiating`) | 11.6 Implement responses: `pm-riskmanagement`, `pm-statusreport` | 11.7 Monitor risks: `pm-riskmanagement` | |
| **Procurement** | | 12.1 Plan procurement: `pm-procurementplanning` | 12.2 Conduct procurements: `pm-procurement` | 12.3 Control procurements: `pm-monitoring` | |
| **Stakeholder** | 13.1 Identify stakeholders: `pm-initiating`, `pm-stakeholder` | 13.2 Plan engagement: `pm-stakeholder`, `pm-communication` | 13.3 Manage engagement: communications (`pm-communication`, `pm-manageteam`), engagement and sentiment from meetings (`pm-transcripts`), changes (`pm-changecontrol`), stakeholder issues (`pm-statusreport`) | 13.4 Monitor engagement: `pm-monitoring` | |

The other skills support these processes rather than owning one: `pm-runcontroller`, `pm-msproject`, `pm-operations`, `pm-security`, `pm-design`, `pm-collaborate`, `pm-offboarding`, `pm-google`, `pm-redact`, `pm-startademo`, `pm-maturityassessment`, `pm-closesession` and `pm-projectclean`.

## Run logs and maturity

Every skill writes a row to `_process/<skill>-run-log.md` each time it runs: the step, whether it was **Done**, **Skipped** or **Failed** (with the reason), the output written and the time. The row is written even if a run stops part-way. Stage runs (`pm-initiating`, `pm-planning`, `pm-monitoring` and others) do this through `pm-runcontroller`.

`pm-maturityassessment` scores each of the 49 processes from these logs and the records on disk:

| Score | Meaning |
|---|---|
| 0 | No evidence |
| 1 | Records exist, but no skill run is logged (manual work) |
| 2 | A run is logged but was skipped, failed or produced nothing |
| 3 | Run once by a skill, with output |
| 4 | Run twice or more by a skill, with output |

## What you get

Most results are Markdown (`.md`) files, which open in any text editor and move easily between tools. Some weekly reports are web pages (`.html`), and schedule and timesheet data use `.csv`.

## Good habits

- **Read before you approve.** Drafts can contain mistakes or assumptions.
- **Redact sensitive documents first.** Run `pm-redact` on contracts, invoices and anything with personal or commercial details, and check the result. Processing in Claude sends the source content to Anthropic's servers; if it must not leave your machine, redact it with a local tool first.
- **Let each record have one owner.** For example, change the Risk Register through `pm-riskmanagement` and the Decision Log through `pm-decisions`.
- **Keep the run logs.** The maturity assessment uses them as evidence. Work done outside the skills leaves no row and scores as manual.
- **Back up before `pm-projectclean`.** There is no undo.

## Licence

[Apache 2.0](LICENSE). You are free to use, change and share these skills, including commercially, as long as you keep the [NOTICE](NOTICE) and credit **Janet Astwood** with a link to https://github.com/jlastwood/pmskillsforclaude.
