# sales-kit

Twelve reusable sales skills for Claude Code, for any project. Claude drafts and records; nothing is sent, booked or signed without your yes.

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

At any time: **pipeline** shows every deal by stage, and **forecaster** estimates revenue.

## Skills

| Skill | What it does |
|---|---|
| prospector | Finds and scores possible customers |
| contact-finder | Finds a business's public email and phone |
| researcher | Writes a brief before you make contact |
| record-keeper | Logs emails, calls and notes |
| follow-up | Drafts follow-ups for leads who have not replied |
| scheduler | Turns scheduling replies into invites |
| sales-coach | Helps before and after a sales call |
| proposal-writer | Drafts a priced proposal |
| contract-writer | Drafts a simple agreement (not legal advice) |
| win-back | Re-opens quiet deals, once each |
| pipeline | Shows deals by stage |
| forecaster | Estimates revenue from open deals |

## Install

In a Claude Code cloud environment, add this line to the setup script:

    pip install --force-reinstall --no-deps git+https://github.com/adithyaraghavv/sales-kit.git && sales-kit setup

Then start a new session and type `/sales-kit`.

On your own computer, run the same line in a terminal.

## Use

Ask in plain words, for example:

- `/sales-kit find gyms in Vijayanagar for Markel`
- `/sales-kit find contacts for my saved leads`
- `/sales-kit who needs a follow-up?`

Run it from your project's folder. The first time, fill in `sales/project.json` with Claude.

## Safety rules

- Nothing is sent without your approval.
- `check` blocks anyone on the do-not-contact list, and leads in Canada, the UK or listed EU countries without a consent flag. The list is in `scripts/deals.py` and is not legal advice.
- New first messages are capped at 10 a day by default.
- Email addresses are never guessed.

## Your data

Records are kept in `sales/` inside your project. Add `sales/` to that project's `.gitignore`. Cloud sessions are temporary, so keep a copy of your records somewhere lasting.

## Test

    python3 -m unittest discover tests
