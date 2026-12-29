# 🚀 JobRadar AI – Automated Job Discovery with n8n

**Day 25 of my 30-Day Agentic AI Sprint**

Can one Telegram message replace hours of manual job searching?

**JobRadar AI** is an automated job discovery workflow built using **n8n**. It allows users to search for job opportunities directly through Telegram and automatically receive relevant listings with application links.

Instead of manually browsing job portals, users simply send their preferred role, work mode, and location. JobRadar AI handles the rest!

---

## 🎯 Project Overview

JobRadar AI automates the job discovery process by connecting Telegram with the Adzuna Jobs API through an n8n workflow.

### Example Input

Send the following message to the Telegram bot:

```text
Python Developer, Any, Kochi
```

JobRadar AI automatically:

1. Extracts the job role, work mode, and location.
2. Fetches job listings using the Adzuna API.
3. Processes and evaluates the retrieved opportunities.
4. Calculates keyword-based relevance scores.
5. Filters and ranks suitable job listings.
6. Removes duplicate opportunities.
7. Sends the top 5 matching jobs to Telegram with application links.

### Example Search Requests

```text
Python Developer, Any, Kochi
AI Engineer Intern, Remote, India
Backend Developer, Onsite, Bengaluru
Data Scientist, Any, India
Machine Learning Engineer, Remote, India
```

**Input format:**

`Role, Work Mode, Location`

Supported work modes: `Remote`, `Onsite`, `Hybrid`, and `Any`.

---

## ⚙️ Workflow Architecture

```text
             TELEGRAM BOT
                  |
                  v
           Telegram Trigger
                  |
                  v
       Extract Search Parameters
                  |
                  v
          Search Jobs – Adzuna
                  |
                  v
        Filter & Rank Top 5 Jobs
                  |
                  v
       Format Telegram Message
                  |
                  v
          Telegram Send Message
                  |
                  v
          JOB RESULTS RECEIVED
```

### Workflow Components

| Component | Responsibility |
|---|---|
| Telegram Trigger | Receives job-search requests from users. |
| Extract Search Parameters | Extracts role, work mode, location, and Telegram chat ID. |
| Adzuna API | Retrieves job listings based on the requested role and location. |
| Filter & Rank Top 5 Jobs | Processes listings, calculates relevance scores, filters results, and removes duplicates. |
| Format Telegram Message | Generates structured job notifications using JavaScript. |
| Telegram Send Message | Delivers job results directly to the user. |

---

## 🧠 Key Implementations

### 1. Dynamic Search Parameter Extraction

The workflow extracts three parameters from a single Telegram message:

- Job Role
- Work Mode
- Location

This allows users to search dynamically without modifying the workflow.

### 2. Adzuna API Integration

Integrated the Adzuna Jobs API using n8n's HTTP Request node.

The API retrieves job listings based on the requested role and location.

### 3. JavaScript-Based Job Matching

Implemented custom JavaScript logic to evaluate job relevance.

The matching process considers:

- Job title keyword matching.
- Job description keyword matching.
- Internship and trainee-related keywords.
- Location matching.
- Work mode detection.
- Job posting date.

Each listing receives a **keyword-based match score** to help rank relevant opportunities.

### 4. Smart Filtering and Fallback Strategy

Instead of returning no results immediately when exact matches are unavailable, JobRadar AI uses a three-level filtering strategy.

| Priority | Matching Strategy | Conditions |
|---|---|---|
| 1 | Exact Matches | Score ≥ 50, requested location and work mode, posted within 30 days. |
| 2 | Close Alternatives | Score ≥ 50, posted within 30 days, relaxed location and work-mode requirements. |
| 3 | Broader Alternatives | Score ≥ 30, posted within 90 days. |

The workflow selects up to five opportunities from the first tier that produces results.

This provides alternative opportunities when exact preferences cannot be satisfied.

### 5. Duplicate Removal and Ranking

- Removes duplicate listings using application URLs.
- Prioritizes higher relevance scores.
- Uses posting dates as a secondary sorting criterion.
- Selects up to five opportunities.

### 6. Automated Telegram Notifications

Job results are formatted into readable Telegram messages containing:

- Job title
- Company name
- Location
- Posting date
- Job age
- Match score
- Remote detection status
- Clickable application link

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| n8n | Workflow automation and orchestration |
| JavaScript | Job processing, scoring, filtering, and message formatting |
| Telegram Bot API | User interaction and job notifications |
| Adzuna Jobs API | Job listing retrieval |
| HTTP Request | External API integration |

---

## 📂 Repository Structure

```text
day-25-jobradar-ai/
│
├── README.md
│
├── workflow/
│   └── jobradar-ai-workflow.json
│
├── screenshots/
│   ├── workflow-overview.png
│   ├── telegram-search.png
│   └── job-results.png
│
├── docs/
│   ├── architecture.md
│   └── setup-guide.md
│
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites

Before setting up the workflow, you need:

- An n8n instance (cloud or self-hosted).
- A Telegram account.
- A Telegram bot created using BotFather.
- An Adzuna API account with API credentials.

### Step 1: Clone the Repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
```

Navigate to the project directory:

```bash
cd agentic-ai-sprint/day-25-jobradar-ai
```

### Step 2: Create a Telegram Bot

1. Open Telegram.
2. Search for `@BotFather`.
3. Create a new bot using `/newbot`.
4. Follow the instructions.
5. Copy the generated bot token.
6. Configure the Telegram credentials in n8n.

### Step 3: Configure Adzuna API

1. Create an account on Adzuna.
2. Obtain your API Application ID and Application Key.
3. Configure the credentials in the HTTP Request node.

The workflow uses the Adzuna API endpoint:

```text
https://api.adzuna.com/v1/api/jobs/in/search/1
```

Configure the required query parameters in the HTTP Request node.

### Step 4: Import the n8n Workflow

1. Open your n8n instance.
2. Select the workflow import option.
3. Import `workflow/jobradar-ai-workflow.json`.
4. Configure the Telegram and Adzuna credentials.
5. Save the workflow.

### Step 5: Execute the Workflow

Send a message to your Telegram bot:

```text
Python Developer, Any, Kochi
```

The workflow will process the request and return matching job opportunities.

---

## 📊 Current Features

- [x] Telegram-based job search
- [x] Dynamic role, location, and work-mode extraction
- [x] Adzuna API integration
- [x] Automated job listing retrieval
- [x] JavaScript-based relevance scoring
- [x] Location and work-mode filtering
- [x] Three-level fallback matching
- [x] Duplicate job removal
- [x] Top 5 job selection
- [x] Automated Telegram notifications
- [x] Direct application links

---

## ⚠️ Current Limitations

- Job discovery currently uses the Adzuna API.
- Match scores are heuristic keyword-based scores, not predictions of hiring probability.
- Remote and hybrid detection depends on keywords in the available job information.
- Listings classified as onsite are not independently verified as onsite.
- Job availability depends on the external API.
- The current workflow performs searches when a user sends a Telegram request; scheduled job alerts are not yet implemented.
- Broader fallback results may not satisfy the original location or work-mode preferences.

---

## 🔮 Future Enhancements

Planned improvements include:

- [ ] Multi-platform job discovery.
- [ ] Scheduled daily job notifications.
- [ ] Resume-based job matching.
- [ ] AI-powered job relevance analysis.
- [ ] Skill gap identification.
- [ ] Job application tracking.
- [ ] Database integration for previously discovered jobs.
- [ ] Personalized job recommendations.

---

## 🎥 Project Demo

A demonstration video showcasing the complete workflow will be added here.

---

## 👨‍💻 Developer

**Manu Krishna C K**

B.Tech Information Technology | 2023–2027

Interested in AI/ML Engineering, Agentic AI, and Workflow Automation.

- GitHub: https://github.com/manukrishna804
- LinkedIn: https://www.linkedin.com/in/manukrishna-c-k/
- Portfolio: https://manu-s-dev-portfolio-97ov.vercel.app/

---

## 📌 30-Day Agentic AI Sprint

This project is part of my **30-Day Agentic AI Sprint**, where I explore practical implementations of AI, automation, APIs, agents, and intelligent workflows.

🔗 **Main Repository:**  
https://github.com/manukrishna804/agentic-ai-sprint

---

⭐ If you find this project interesting, consider giving the repository a star!