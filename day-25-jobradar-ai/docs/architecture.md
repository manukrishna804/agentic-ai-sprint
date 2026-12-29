# JobRadar AI — System Architecture

## 1. Overview

**JobRadar AI** is an automated job-discovery workflow built with **n8n**, **Telegram Bot API**, and the **Adzuna Jobs API**.

A user sends a job-search request to a Telegram bot. The workflow extracts the requested role, work mode, and location; searches Adzuna; scores and filters the returned listings; ranks up to five opportunities; and sends the results back to Telegram with application links.

The current implementation is an **API-driven, rule-based automation system**. It uses keyword matching and workflow logic; it does not currently use an LLM or autonomous agent.

## 2. High-level architecture

```text
                         USER
                           |
                           | Telegram message
                           v
                  +-------------------+
                  |  Telegram Trigger |
                  +-------------------+
                           |
                           v
                +------------------------+
                | Extract Search         |
                | Parameters             |
                | role / work_mode /     |
                | location / telegram_id |
                +------------------------+
                           |
                           v
                +------------------------+
                | Search Jobs - Adzuna   |
                | HTTP Request           |
                +------------------------+
                           |
                           | Adzuna job results
                           v
                +------------------------+
                | Filter & Rank Top 5    |
                | - Extract job records  |
                | - Calculate score      |
                | - Detect remote terms  |
                | - Check location/mode  |
                | - Check posting age    |
                | - Remove duplicates   |
                | - Select up to 5 jobs  |
                +------------------------+
                           |
                           v
                +------------------------+
                | Format Telegram        |
                | Message                |
                +------------------------+
                           |
                           v
                +------------------------+
                | Telegram - Send        |
                | Message                |
                +------------------------+
                           |
                           v
                       USER
```

## 3. Workflow components

| Component | Responsibility |
|---|---|
| Telegram Trigger | Starts the workflow when the bot receives a message. |
| Extract Search Parameters | Parses the message into `role`, `work_mode`, `location`, and `telegram_id`. |
| Search Jobs - Adzuna | Calls the Adzuna API and retrieves job listings. |
| Filter & Rank Top 5 Jobs | Extracts jobs, calculates heuristic match scores, applies filters, removes duplicate URLs, and selects up to five listings. |
| Format Telegram Message | Builds a readable HTML-formatted Telegram message. |
| Telegram - Send Message | Sends the formatted results to the originating chat. |

## 4. Telegram input format

The current workflow expects three comma-separated values in this order:

```text
Role, Work Mode, Location
```

Examples:

```text
Python Developer, Any, Kochi
AI Engineer Intern, Remote, India
Backend Developer, Onsite, Bengaluru
```

The extraction node should map the values as follows:

- `role`: first comma-separated value
- `work_mode`: second comma-separated value
- `location`: third comma-separated value
- `telegram_id`: Telegram chat ID from the incoming message

Use `Any` when no work-mode restriction is required. The current parser expects the three values in the stated order.

## 5. Job discovery — Adzuna API

The HTTP Request node calls the Adzuna India job-search endpoint:

```text
GET https://api.adzuna.com/v1/api/jobs/in/search/1
```

The request uses query parameters configured in n8n:

| Parameter | Purpose |
|---|---|
| `app_id` | Adzuna application ID |
| `app_key` | Adzuna application key |
| `what` | Requested job role |
| `where` | Requested location |
| `results_per_page` | Maximum number of listings requested from the API |
| `sort_by` | Sort order; currently `date` |
| `max_days_old` | Maximum age requested from Adzuna; configure as `90` to support the workflow's 90-day fallback |

Keep API credentials in n8n credentials or protected configuration. Never commit real keys or tokens to Git.

## 6. Matching and ranking logic

The Code node processes the returned listings and calculates a **heuristic match score**.

### Role relevance

The requested role is split into keywords. Matching title keywords contribute up to 85 points, and matching description keywords contribute up to 15 points. The combined role score is adjusted and an experience-related bonus is applied for internship searches.

The resulting score is a keyword-based ranking indicator. It is **not** a probability of being hired or a guarantee that the job is suitable.

### Location matching

The workflow checks whether the requested location appears in the job's Adzuna location display name. `Any` disables the location restriction.

### Work-mode detection

The workflow looks for terms such as:

- `remote`
- `work from home`
- `work-from-home`
- `wfh`
- `telecommute`
- `anywhere`
- `distributed team`
- `remote option`

For `Remote`, a listing is considered a match if one of these terms appears in its title or description. This is a keyword-based approximation: a listing mentioning a remote option may still have office-based requirements. `Onsite` currently means that no remote keyword was detected; it is not authoritative verification of an onsite arrangement. `Hybrid` is checked using the word `hybrid`.

### Recency and fallback tiers

The current ranking logic uses three tiers:

| Tier | Conditions |
|---|---|
| Exact | Score at least 50, requested location matches, requested work mode matches, and listing is 0–30 days old |
| Close alternative | If no exact results exist: score at least 50 and listing is 0–30 days old; location and work-mode restrictions are relaxed |
| Broader alternative | If neither earlier tier returns results: score at least 30 and listing is 0–90 days old |

The workflow selects up to five jobs and sorts them by score, then by posting date.

**Important:** The broader-alternative tier intentionally relaxes location and work-mode restrictions. Users should read each listing's location and work-mode label before applying.

### Duplicate removal

Listings with missing URLs are discarded. Duplicate application URLs are removed before ranking.

## 7. Telegram result formatting

The formatter:

1. Reads the original search parameters.
2. Collects the selected job items from the previous node.
3. Displays the number of selected listings.
4. Shows the result category (exact, alternative, or broader alternative).
5. Includes job title, company, location, posting date, age, score, work-mode indication, and application URL.
6. Escapes HTML-sensitive characters before inserting text into the Telegram message.

The Telegram Send Message node uses the chat ID and formatted message, with **HTML** parse mode enabled.

## 8. Current limitations

- Adzuna is currently the only job source.
- Search coverage depends on the listings returned by Adzuna for the requested role and location.
- Match scores are keyword-based heuristics, not semantic or resume-based assessments.
- Remote and onsite classification is based on text keywords and may be inaccurate.
- The current fallback tiers can return jobs outside the requested location or work mode.
- The current workflow performs an instant search when a Telegram message arrives. Scheduled alerts, persistent job storage, and application tracking are not part of this implementation yet.
- Job availability and application links can change after a search.

## 9. Possible future enhancements

- Add additional job APIs or approved data providers.
- Store discovered jobs in PostgreSQL.
- Add persistent duplicate detection across separate searches.
- Add scheduled daily job digests.
- Add resume-based matching and skill-gap analysis.
- Add experience-level filtering.
- Add saved jobs and application-status tracking.
- Add a dashboard for search history and application progress.
- Add WhatsApp notifications through the official WhatsApp Business Platform, if configured.

## 10. Repository layout

```text
day-25-jobradar-ai/
├── README.md
├── workflow/
│   └── jobradar-ai-workflow.json
├── screenshots/
│   ├── workflow-overview.png
│   ├── telegram-search.png
│   └── job-results.png
├── docs/
│   ├── architecture.md
│   └── setup-guide.md
└── .gitignore
```
