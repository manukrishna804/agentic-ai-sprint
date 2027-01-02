# 🌐 WebPilot AI – Intelligent Browser Automation Agent

> Can an AI agent understand a task, navigate a website, collect the required information, and verify the results — without manually writing browser automation scripts?

**WebPilot AI** is an intelligent browser automation agent that converts natural-language instructions into browser actions. It uses Groq-powered planning and information extraction, Playwright for browser interaction, and a reflection mechanism to verify whether the requested task has been completed.

Instead of writing separate automation scripts for every website, users can provide a URL and describe what they want in plain English.

---

## 🚀 Overview

WebPilot AI follows an agentic workflow to automate website interaction:

1. **Understand** – Interpret the user's natural-language instruction.
2. **Plan** – Generate a structured execution plan.
3. **Navigate** – Open the target website using Playwright.
4. **Execute** – Perform the required browser actions.
5. **Extract** – Collect the requested information using an LLM.
6. **Reflect** – Check whether the extracted results satisfy the task.
7. **Replan** – If the task is incomplete, generate an improved plan and retry within a bounded iteration limit.

The agent can return structured information in JSON format, making the results easier to inspect and reuse.

---

## ✨ Key Features

- **Natural Language Instructions:** Describe browser tasks using simple English.
- **AI Task Planning:** Groq generates structured plans based on the user's request.
- **Browser Automation:** Playwright controls Chromium to navigate and interact with websites.
- **Dynamic Data Extraction:** Extract different fields depending on the task.
- **Reflection Mechanism:** An AI reflection step checks whether the task is complete.
- **Bounded Replanning:** The agent can reconsider its plan when the result is incomplete, with a maximum iteration limit.
- **URL Security Validation:** Validates URLs and blocks localhost and private-network destinations.
- **Structured Output:** Uses Pydantic to validate extracted data.
- **Execution Logs:** Displays browser execution information and errors.
- **Streamlit Interface:** Provides a simple interface for submitting tasks and viewing results.
- **JSON and CSV Export:** Makes extracted information available in reusable formats.

---

## 🏗️ Architecture

```text
                 USER
                   |
                   v
       +-----------------------+
       |   Streamlit Interface |
       |   URL + Instructions  |
       +-----------------------+
                   |
                   v
       +-----------------------+
       |    URL Validation     |
       |    Security Layer     |
       +-----------------------+
                   |
                   v
       +-----------------------+
       |      AI Planner       |
       |   Groq GPT-OSS-20B    |
       +-----------------------+
                   |
                   v
       +-----------------------+
       |   Browser Executor    |
       |   Playwright +        |
       |      Chromium         |
       +-----------------------+
                   |
                   v
       +-----------------------+
       |   Website Content     |
       |   and Browser Logs    |
       +-----------------------+
                   |
                   v
       +-----------------------+
       |   AI Data Extractor   |
       |   Groq + Pydantic     |
       +-----------------------+
                   |
                   v
       +-----------------------+
       |   Reflection Agent    |
       |   Task Verification   |
       +-----------------------+
                   |
             Task Complete?
                /     \
              Yes      No
               |        |
               v        v
          Structured  Replan
            Output   (Max 3
               |    Iterations)
               v
       +-----------------------+
       |   JSON / CSV Output   |
       +-----------------------+
```

---

## 🧠 Agent Workflow

### 1. Planning Agent

The planner receives the user's instruction and generates a structured task plan.

The plan includes:

- Task description
- Search keyword, when required
- Browser actions
- Requested output fields
- Reasoning behind the plan

Example:

```json
{
  "task": "Extract book information from the website",
  "keyword": "",
  "actions": [
    "navigate",
    "extract"
  ],
  "output_fields": [
    "title",
    "price",
    "availability"
  ],
  "reasoning": "Navigate to the website and collect book details."
}
```

### 2. Browser Execution Agent

The browser executor uses Playwright to perform the actions selected by the planner.

Supported actions:

| Action | Description |
|---|---|
| `navigate` | Open the target website |
| `search` | Search using a website search field |
| `extract` | Collect relevant webpage content |
| `screenshot` | Capture a screenshot of the webpage |

The executor also records execution logs and errors.

### 3. Data Extraction Agent

The extraction agent processes the collected webpage content and converts it into structured information.

It dynamically extracts the fields requested by the planner instead of relying on a fixed output format.

Pydantic is used to validate the extraction result.

### 4. Reflection Agent

The reflection agent evaluates the extracted information against the original user instruction.

It checks whether the result is sufficient to consider the task complete.

If the task is incomplete, feedback is passed back to the planner for another attempt.

### 5. Replanning Loop

WebPilot AI supports bounded replanning.

- Maximum iterations: **3**
- Incomplete results are passed back as feedback.
- The planner can generate an updated execution plan.
- The process stops when the task is completed or the iteration limit is reached.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM-powered planning, extraction and reflection |
| GPT-OSS-20B | Language model used for AI tasks |
| Playwright | Browser automation |
| Chromium | Browser execution |
| Streamlit | User interface |
| Pydantic | Structured output validation |
| python-dotenv | Environment variable management |
| Pandas | Data handling and CSV export |

---

## 📁 Project Structure

```text
day-28-webpilot-ai/
│
├── browser_agent/
│   ├── __init__.py
│   ├── planner.py
│   ├── browser.py
│   ├── extractor.py
│   ├── reflector.py
│   ├── agent.py
│   └── security.py
│
├── outputs/
│   └── screenshots/
│
├── app.py
├── test_agent.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

### Main Components

- `planner.py` – Generates structured browser execution plans.
- `browser.py` – Executes browser actions using Playwright.
- `extractor.py` – Extracts and validates structured website information.
- `reflector.py` – Evaluates task completion.
- `agent.py` – Coordinates the agent workflow and replanning loop.
- `security.py` – Validates URLs before browser execution.
- `app.py` – Streamlit application.
- `test_agent.py` – Command-line agent testing.

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
```

### 2. Navigate to the Project

```bash
cd agentic-ai-sprint/day-28-webpilot-ai
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright Chromium

```bash
playwright install chromium
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

---

## ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

Enter:

1. The website URL.
2. A natural-language instruction describing the task.

Run the agent and inspect the extracted results.

---

## 🧪 Example Tasks

### Example 1: Extract Book Information

**Website:**

https://books.toscrape.com

**Instruction:**

```text
Extract all books displayed on the homepage.
Collect each book's title, price, availability and product URL.
Return the results in structured JSON.
```

**Expected output fields:**

- Title
- Price
- Availability
- Product URL

The current implementation has been tested on this website and successfully extracted book information.

### Example 2: Extract Quotes and Authors

**Website:**

https://quotes.toscrape.com

**Instruction:**

```text
Extract all quotes displayed on the homepage.
Collect each quote and its author's name.
Return the results in structured JSON.
```

**Expected output fields:**

- Quote
- Author

The current implementation has been tested on this website and successfully extracted quote and author information.

---

## 📊 Output Formats

WebPilot AI supports structured JSON output and CSV export.

Example JSON:

```json
{
  "items": [
    {
      "quote": "The world as we have created it is a process of our thinking.",
      "author": "Albert Einstein"
    },
    {
      "quote": "It is our choices that show what we truly are.",
      "author": "J.K. Rowling"
    }
  ]
}
```

The extracted information can also be exported as a CSV file for further analysis.

*Example output is illustrative; actual extracted records depend on the website content.*

---

## 🔐 Security Considerations

WebPilot AI includes basic URL validation before browser execution.

The security layer:

- Allows HTTP and HTTPS URLs.
- Rejects localhost destinations.
- Blocks private and non-global IP addresses.
- Checks resolved host addresses to reduce SSRF risks.

**Note:** This is a basic security layer, not a complete SSRF prevention solution. Redirects, DNS rebinding and network-level restrictions require additional protection in production environments.

---

## 🚧 Current Limitations

- Browser actions are limited to the tools currently implemented.
- Search-field detection may vary across websites.
- Some websites may block automated browser access.
- Dynamic pages may require additional waiting or interaction logic.
- Extraction quality depends on the available webpage content and LLM response.
- Replanning is bounded to a maximum of three iterations.
- URL validation provides basic protection but is not a complete production-grade security solution.

---

## 🔮 Future Improvements

- Support more browser interaction tools such as clicking buttons and filling forms.
- Improve search-field detection across different website layouts.
- Add multi-page crawling and pagination support.
- Introduce persistent task memory.
- Add human approval for sensitive browser actions.
- Improve retry handling and browser recovery.
- Add execution history and downloadable task reports.
- Strengthen SSRF protection and browser isolation.

---

## 🎯 Learning Outcomes

Through this project, I explored and implemented:

- AI-powered task planning
- Browser automation using Playwright
- LLM-based structured information extraction
- Pydantic data validation
- Reflection-based task verification
- Bounded agent replanning
- URL validation and basic SSRF protection
- Building an interactive agent application with Streamlit

---

## 👨‍💻 Author

**Manukrishna C.K**

B.Tech Information Technology  
Government Engineering College, Palakkad

- GitHub: https://github.com/manukrishna804
- LinkedIn: https://www.linkedin.com/in/manukrishna-c-k/

---

⭐ **Part of my 30-Day Agentic AI Sprint**

Exploring and building practical AI agent systems through hands-on implementation.