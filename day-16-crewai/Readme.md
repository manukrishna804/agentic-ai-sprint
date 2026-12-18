# AI Career Analyzer – Multi-Agent System

A multi-agent AI application built using **CrewAI, Groq LLM and Streamlit** that analyzes job descriptions, evaluates candidate profiles, identifies skill gaps and generates personalized career recommendations.

This project is part of my **30-Day Agentic AI Placement Sprint**.

## Features

- **Job Description Analysis:** Extracts technical skills, soft skills, essential requirements and preferred qualifications.
- **Candidate Skill Matching:** Compares candidate skills with job requirements and identifies strong, partial, missing and unverified skills.
- **Career Recommendations:** Generates a 7-day learning roadmap, practical project recommendations, technical interview questions and resume improvement suggestions.
- **Streamlit Interface:** Provides a simple web interface for entering job descriptions and candidate profiles.
- **Report Download:** Allows users to download the generated career analysis report in Markdown format.

## Multi-Agent Architecture

The application uses three specialized AI agents working sequentially.

| Agent | Responsibility |
|---|---|
| Job Description Analyst | Analyzes job descriptions and extracts requirements. |
| Candidate Skill Matcher | Compares candidate profiles with job requirements and identifies skill gaps. |
| Career Recommendation Advisor | Generates learning roadmaps, project ideas and interview preparation recommendations. |

### Workflow

```text
             USER INPUT
                  |
          +-------+-------+
          |               |
    Job Description   Candidate Profile
          |               |
          +-------+-------+
                  |
                  v
       AGENT 1: JOB ANALYST
                  |
          Job Analysis Report
                  |
                  v
       AGENT 2: SKILL MATCHER
                  |
         Skill Matching Report
                  |
                  v
       AGENT 3: CAREER ADVISOR
                  |
                  v
          FINAL CAREER REPORT
                  |
                  v
            STREAMLIT UI
                  |
             Download
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CrewAI | Multi-agent orchestration framework |
| Groq | LLM inference provider |
| GPT-OSS-20B | Language model |
| Streamlit | Web application interface |
| python-dotenv | Environment variable management |

## Project Structure

```text
day-16-crewai/
│
├── config/
│   ├── __init__.py
│   └── llm_config.py
│
├── agents/
│   ├── __init__.py
│   └── career_agents.py
│
├── tasks/
│   ├── __init__.py
│   └── career_tasks.py
│
├── crew/
│   ├── __init__.py
│   └── career_crew.py
│
├── app.py
├── main.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── notes.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd day-16-crewai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API key

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your API key to GitHub.

### 5. Run the terminal application

```bash
python main.py
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## How to Use

1. Open the Streamlit application.
2. Paste the complete job description.
3. Enter the candidate profile, including education, technical skills, projects and experience.
4. Click **Analyze My Profile**.
5. Wait for the three agents to complete their tasks.
6. Review the generated career improvement report.
7. Download the report in Markdown format.

## Learning Outcomes

Through this implementation, I explored:

- Creating specialized AI agents using CrewAI.
- Defining agent roles, goals and backstories.
- Assigning tasks to agents.
- Passing task context between agents.
- Implementing sequential multi-agent workflows.
- Integrating Groq LLM with CrewAI.
- Connecting a CrewAI backend to a Streamlit frontend.
- Organizing an AI application using modular Python packages.

## Future Improvements

- Implement deterministic Python-based skill matching and scoring.
- Introduce structured JSON outputs using Pydantic.
- Add separate dashboard tabs for individual agent reports.
- Visualize candidate skill matches using charts.
- Generate downloadable PDF reports.
- Add persistent storage for previous analyses.
- Compare CrewAI with another agentic AI framework.

## Important Note

The skill-match percentage and career recommendations are AI-generated estimates. They should be reviewed rather than treated as definitive assessments of a candidate's abilities.

---

**Project:** 30-Day Agentic AI Placement Sprint  
**Day:** 16 – CrewAI Implementation  
**Status:** Basic multi-agent application with Streamlit UI implemented.