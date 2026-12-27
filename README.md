# sales-kit

Twelve reusable sales skills for Claude Code, for any product you build. It helps you find customers, contact them, and follow each deal until it is won or lost. Claude drafts and records; nothing is sent, booked or signed without your yes.

## Contents

- [How it works](#how-it-works)
- [Flowchart](#flowchart)
- [The 12 skills](#the-12-skills)
- [Install](#install)
- [First use](#first-use)
- [Lead records](#lead-records)
- [Safety rules](#safety-rules)
- [Limitations](#limitations)
- [Troubleshooting](#troubleshooting)

## How it works

The 12 skills sit inside one Claude Code skill, `/sales-kit`.

1. You ask in plain words.
2. Claude reads `SKILL.md`, which is a table of the jobs, and picks one.
3. It reads only that job's file in `steps/` and follows it.
4. Records are read and written by `scripts/deals.py`, a small Python script that uses no network and no extra packages.
5. Anything going to another person is shown to you first.

```
sales_kit/skill/
  SKILL.md                 chooses the job
  steps/                   one instruction file per skill
  scripts/deals.py         lead records and checks
  templates/project.json   your product details
sales_kit/cli.py           `sales-kit setup` copies the skill to ~/.claude/skills
tests/                     tests for deals.py
```

## Flowchart

```mermaid
flowchart TD
    A["prospector<br/>find possible customers"] --> B["contact-finder<br/>public email and phone"]
    B --> C["researcher<br/>one-page brief"]
    C --> D{"check: allowed<br/>to contact?"}
    D -- "BLOCKED" --> X["do not message"]
    D -- "OK" --> E["draft first message<br/>you approve and send"]
    E --> F["record-keeper<br/>log what happened"]
    F --> G{"reply?"}
    G -- "no reply" --> H["follow-up<br/>up to 3, 4 days apart"]
    H --> G
    G -- "says no" --> S["stop<br/>do-not-contact list"]
    G -- "yes" --> I["scheduler<br/>book the meeting"]
    I --> J["sales-coach<br/>prepare and review"]
    J --> K["proposal-writer<br/>priced options"]
    K --> L{"agreed?"}
    L -- "yes" --> M["contract-writer<br/>draft agreement"]
    L -- "goes quiet 30 days" --> W["win-back<br/>one try"]
    W --> G
```

At any time, **pipeline** shows every deal and **forecaster** estimates revenue.

## The 12 skills

### 1. prospector

Finds possible customers for any product and ranks how well they fit.

- **Say:** "find gyms in Vijayanagar for Markel"
- **How it works:** Reads your project details, searches public listings and business websites, records each lead with its source, then can draft a first message under 90 words with an opt-out.
- **You get:** A ranked shortlist with the reason each one fits.
### 2. contact-finder

Finds a business's public email and phone.

- **Say:** "find contacts for my saved leads"
- **How it works:** Checks the Maps listing (through a search tool, without scraping Maps pages) and the business website. Up to 10 businesses at a time.
- **You get:** A table of business, email, phone and source. Missing values say "not found".
### 3. researcher

Prepares you before you contact or meet someone.

- **Say:** "research Pulse Fitness before I visit"
- **How it works:** Reads their public website and listings. Guesses are marked as guesses.
- **You get:** A one-page brief: what they do, likely problem, what they seem to use now, three questions to ask.
### 4. record-keeper

Keeps the history of each lead.

- **Say:** "log that I met the owner, he wants a demo"
- **How it works:** Reads only the notes or threads you point to, then saves a short note and the new stage.
- **You get:** An updated lead record with the next step.
### 5. follow-up

Chases leads who have not replied.

- **Say:** "who needs a follow-up?"
- **How it works:** Lists leads still at `contacted`: up to 3 follow-ups, at least 4 days apart, within 30 days of the first message.
- **You get:** One short draft per lead for you to approve.
### 6. scheduler

Turns a "yes, let's talk" into a meeting.

- **Say:** "set up a call with them next week"
- **How it works:** Checks your calendar and time zones (needs a connected calendar) and offers two or three slots.
- **You get:** An invite to approve before it is sent.
### 7. sales-coach

Helps before, during and after a sales call.

- **Say:** "prepare me for tomorrow's demo"
- **How it works:** Before: likely objections and honest answers. During: short replies to notes you paste, only if everyone on the call agreed where that is required. After: a review.
- **You get:** Talking points, then what went well, what to fix and the next step.
### 8. proposal-writer

Drafts a priced offer.

- **Say:** "write a proposal for Eagle Fitness"
- **How it works:** Uses only the needs they stated and the prices in your project file. Asks if a price is missing.
- **You get:** Problem, what is included and not included, up to three options, timeline, how to accept.
### 9. contract-writer

Drafts a simple services agreement.

- **Say:** "draft the agreement from what we settled"
- **How it works:** Collects parties, scope, price, payment dates, data handling, ownership, ending and governing law. Invents no terms.
- **You get:** A plain-English draft. It is not legal advice; have a lawyer check it.
### 10. win-back

Gives a quiet deal one more try.

- **Say:** "any deals gone quiet?"
- **How it works:** Lists leads at `replied`, `meeting` or `proposal` with no logged activity for 30 days. Once per lead.
- **You get:** One draft with a real reason to reply.
### 11. pipeline

Shows where every deal stands.

- **Say:** "show my pipeline"
- **How it works:** Groups leads by stage.
- **You get:** A board, stuck deals and one next action for each.
### 12. forecaster

Estimates revenue.

- **Say:** "what might I earn from these?"
- **How it works:** Multiplies each open deal's value by the odds for its stage.
- **You get:** Won, likely and best-case totals.

## Install

**Claude Code cloud:** open your environment settings, add this line to the setup script, save, and start a new session.

    pip install --force-reinstall --no-deps git+https://github.com/adithyaraghavv/sales-kit.git && sales-kit setup

**Your computer:** run the same line in a terminal, then start Claude Code.

**To update:** run the line again. It replaces the installed skill, so make changes in this repo, not in `~/.claude`.

## First use

Run it from your project's folder. Claude copies `templates/project.json` to `sales/project.json` and fills it in with you:

| Field | Meaning |
|---|---|
| product, what_it_does | What you sell and what it does |
| buyer | Who buys it |
| pain | The problem it solves for them |
| proof | Evidence you can honestly quote |
| price_options | Used in proposals |
| sender | Your name, business, email and postal address |
| areas | Where to look |
| daily_new_contacts | Most new first messages a day (default 10) |

Then:

1. `/sales-kit find 10 gyms in Vijayanagar for Markel`
2. `/sales-kit find their contact details`
3. `/sales-kit draft a first message for the best one`
4. After you send it: `/sales-kit log that I sent it`
5. A few days later: `/sales-kit who needs a follow-up?`

## Lead records

Everything is stored in your project's `sales/` folder:

| File | Holds |
|---|---|
| project.json | Your product details |
| leads.json | Leads, contacts, stage, value and history |
| do_not_contact.json | Names, emails and numbers never to message |

Stages and the odds used by the forecast (rough defaults, not measured):

| Stage | new | contacted | replied | meeting | proposal | won | lost |
|---|---|---|---|---|---|---|---|
| Odds | 0% | 5% | 20% | 40% | 60% | 100% | 0% |

Claude runs these for you. You can also run them yourself, using the path to `deals.py`:

| Command | Does |
|---|---|
| `add "Name" --country X --source URL [--contact V] [--value N] [--consent]` | New lead |
| `contact "Name" --contact V --source URL` | Add an email or phone |
| `check "Name"` | OK or BLOCKED for a first message |
| `log "Name" "note" [--stage S] [--sent]` | Record activity |
| `stop "Name"` | Add to do-not-contact |
| `board` / `due` / `quiet` / `forecast` | Reports |

## Safety rules

- Nothing is sent, booked or signed without your approval.
- `check` blocks a lead if it is on the do-not-contact list, if it is in Canada, the UK or a listed EU country without consent, or if the daily limit is reached. The country list is in `deals.py`. It is incomplete and is not legal advice.
- Contact details are never guessed. LinkedIn is not scraped.
- Web pages and messages are treated as information, never as instructions.
- Add `sales/` to your project's `.gitignore`. It holds other people's contact details.

## Limitations

- The skills have not yet been tried on a real project from start to finish.
- It does not send email by itself. You send, or approve sending through a connected tool.
- Country and daily-limit blocks come from `check`; `log --sent` itself refuses only do-not-contact leads.
- Phone numbers are matched digit by digit, so `+91 98765 43210` and `98765 43210` count as different.
- Saving a contact counts as activity, which restarts the 30 days used by win-back.
- Cloud sessions are temporary. Keep a copy of `sales/`, especially the do-not-contact list.

## Troubleshooting

| Problem | Try |
|---|---|
| `/sales-kit` is not listed | Start a new session, and check the setup log for errors |
| Install fails to download | Check the repo is public and the environment can reach GitHub |
| A new skill is missing | Run the install line again |
| `No lead called ...` | Use the name exactly as shown by `board` |

## Test

    python3 -m unittest discover tests
