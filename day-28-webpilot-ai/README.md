# 🌐 WebPilot AI – Intelligent Browser Automation Agent

An AI-powered browser automation agent that understands natural language instructions, generates execution plans, interacts with websites using Playwright, and extracts structured information using Large Language Models.

**Day 28 of my 30-Day Agentic AI Sprint 🚀**

---

## 🎯 Project Overview

What if you could simply tell an AI agent what information you need from a website and let it handle the browsing?

That's the idea behind **WebPilot AI**.

WebPilot AI combines Large Language Models with browser automation to transform natural language instructions into executable browser tasks.

Users provide a website URL and an instruction. The AI generates an execution plan, Playwright performs the browser actions, and another AI-powered extraction stage converts the collected content into structured JSON.

---

## ✨ Key Features

- 🧠 **AI Task Planning:** Converts natural language instructions into structured execution plans using Groq LLM.
- 🌐 **Browser Automation:** Uses Playwright to navigate websites, interact with search fields, and collect page content.
- 📊 **Structured Data Extraction:** Extracts meaningful information from website content using an LLM.
- ✅ **Data Validation:** Uses Pydantic to validate extracted results.
- 🔒 **URL Security Validation:** Blocks localhost, private IP addresses, and unsupported URL schemes.
- 📸 **Screenshot Support:** Captures browser screenshots when the execution plan includes the screenshot action.
- 📥 **JSON Export:** Allows users to download extracted information.
- 📈 **Performance Benchmarking:** Measures planning, browser execution, extraction, and total execution time.
- 🖥️ **Interactive Dashboard:** Provides a Streamlit interface to configure and execute browser tasks.

---

## 🏗️ System Architecture

```text
              USER
                |
                v
       Streamlit Dashboard
                |
                v
       Website URL + Instruction
                |
                v
          URL Validation
                |
                v
         AI Task Planner
           (Groq LLM)
                |
                v
        Structured Task Plan
                |
                v
       Playwright Browser Agent
                |
       +--------+---------+
       |        |         |
    Navigate  Search   Extract
       |        |         |
       +--------+---------+
                |
                v
          Website Content
                |
                v
       AI Structured Extractor
           (Groq LLM)
                |
                v
         Pydantic Validation
                |
                v
        Structured JSON Data
                |
        +-------+-------+
        |               |
        v               v
   Streamlit UI      JSON Export
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Playwright | Browser automation |
| Groq API | LLM-powered planning and extraction |
| Llama 3.3 70B | Language model |
| Streamlit | Interactive frontend |
| Pydantic | Structured data validation |
| Pandas | Data handling and analysis |
| Python-dotenv | Environment variable management |

---

## 📂 Project Structure

```text
day-28-webpilot-ai/
│
├── browser_agent/
│   ├── __init__.py
│   ├── browser.py
│   ├── planner.py
│   ├── extractor.py
│   └── security.py
│
├── outputs/
│   ├── screenshots/
│   └── results/
│       ├── extracted_data.json
│       └── benchmark.csv
│
├── .env
├── .env.example
├── .gitignore
├── app.py
├── benchmark.py
├── test_browser.py
├── test_planner.py
├── test_execution.py
├── test_extractor.py
├── test_full_pipeline.py
└── requirements.txt
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git

cd agentic-ai-sprint/day-28-webpilot-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Chromium

```bash
playwright install chromium
```

### 5. Configure Groq API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the Groq developer platform.

---

## 🚀 Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

### Example Input

**Website URL:**

```text
https://www.python.org
```

**Instruction:**

```text
Search for Python and extract the titles and descriptions of the search results.
```

### Expected Workflow

1. User provides a website URL and natural language instruction.
2. URL security validation checks the website address.
3. Groq generates a structured execution plan.
4. Playwright launches the browser and performs the planned actions.
5. Website content is collected.
6. Groq extracts relevant information.
7. Pydantic validates the structured output.
8. Results are displayed in the Streamlit dashboard.
9. Users can download the extracted information as JSON.

---

## 📈 Performance Benchmarking

WebPilot AI includes a benchmarking module to measure the execution time of different pipeline components.

Run:

```bash
python benchmark.py
```

### Sample Benchmark Results

| Metric | Execution Time |
|---|---:|
| AI Planning | 1.27 seconds |
| Browser Execution | 6.95 seconds |
| Structured Extraction | 2.58 seconds |
| **Total Execution** | **10.80 seconds** |
| Extracted Items | 6 |

*These are results from one benchmark run. Actual performance may vary depending on website response time and LLM API latency.*

Benchmark results are saved in:

```text
outputs/results/benchmark.csv
```

---

## 🔒 Security Considerations

The project includes basic URL validation to:

- Allow HTTP and HTTPS URLs.
- Reject localhost addresses.
- Reject non-public IP addresses.
- Reject unsupported URL schemes.
- Check domain resolution against private IP addresses.

**Note:** This is an initial security layer, not a complete SSRF defense. Production deployment requires stronger network-level egress controls, DNS rebinding protection, redirect validation, and additional browser restrictions.

Only use browser automation on websites you are authorized to access.

---

## 🔮 Future Improvements

- [ ] Support multiple browser search strategies.
- [ ] Add automatic screenshot capture.
- [ ] Implement more robust browser action planning.
- [ ] Add retry mechanisms for failed browser actions.
- [ ] Introduce semantic caching to reduce repeated LLM calls.
- [ ] Add streaming execution logs.
- [ ] Implement Redis-based task queues.
- [ ] Add multi-user support and tenant isolation.
- [ ] Deploy the application to a cloud platform.

---

## 🎓 Learning Outcomes

Through this project, I explored:

- Natural language-driven browser automation.
- Integrating LLMs with Playwright.
- Structured AI task planning.
- Extracting and validating unstructured website content.
- Building an interactive AI application with Streamlit.
- Measuring end-to-end agent performance.
- Implementing basic URL security validation.

---

## 👨‍💻 Author

**Manukrishna CK**

B.Tech Information Technology | AI/ML & Agentic AI Enthusiast

- GitHub: [manukrishna804](https://github.com/manukrishna804)
- LinkedIn: [Manu Krishna](https://www.linkedin.com/in/manu-krishna-c-k/)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Part of my 30-Day Agentic AI Sprint – Day 28 🚀**