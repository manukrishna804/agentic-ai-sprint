# 🚀 CareerForge AI – Multi-Agent Career Intelligence System

CareerForge AI is an AI-powered career intelligence assistant built using Python, LangGraph, Groq and Streamlit.

It uses multiple specialized AI agents to analyze resumes against job descriptions, identify skill gaps, generate personalized interview questions and create professional job application materials.

The goal is to help candidates understand their suitability for a job and prepare more effectively for recruitment.

## 🎯 Project Objectives

- Analyze resumes and extract candidate information.
- Understand job descriptions and identify required skills.
- Compare candidate skills with job requirements.
- Identify matching skills and potential skill gaps.
- Generate personalized technical, coding, project and HR interview questions.
- Generate customized cover letters and application emails.
- Provide actionable resume improvement suggestions.

## 🏗️ System Architecture

CareerForge AI uses a multi-agent architecture orchestrated through LangGraph.

```text
                  USER INPUT
                      |
           +----------+----------+
           |                     |
           v                     v
      Job Description         Resume PDF
           |                     |
           v                     v
      Job Analyst          Resume Analyzer
           |                     |
           +----------+----------+
                      |
                      v
               Skill Gap Analyst
                      |
             +--------+--------+
             |                 |
             v                 v
       Interview Agent   Application Writer
             |                 |
             v                 v
       Interview Prep    Application Materials
             |                 |
             +--------+--------+
                      |
                      v
                 FINAL OUTPUT
```

### AI Agents

| Agent | Responsibility |
|---|---|
| Job Analyst | Extracts job title, experience, skills, responsibilities and qualifications. |
| Resume Analyzer | Extracts candidate information, education, skills, projects and experience. |
| Skill Gap Analyst | Compares resume skills with job requirements. |
| Interview Preparation Agent | Generates personalized interview questions. |
| Application Writer Agent | Generates cover letters, application emails and resume suggestions. |

### Workflow Execution

1. The user uploads a resume in PDF format.
2. The user provides a job description.
3. PyMuPDF extracts text from the uploaded resume.
4. Job Analyst and Resume Analyzer execute independently.
5. Skill Gap Analyst compares their results.
6. Interview Preparation Agent generates interview questions.
7. Application Writer generates application materials.
8. Streamlit displays the final results.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration and prompt management |
| Groq API | Large Language Model inference |
| Pydantic | Structured AI outputs |
| PyMuPDF | PDF text extraction |
| Streamlit | Interactive frontend |
| python-dotenv | Environment variable management |

### LLM

Currently configured model:

`openai/gpt-oss-120b`

The model is accessed through the Groq API using `ChatGroq`.

## 📁 Project Structure

```text
day-15-careerforge-ai/
│
├── README.md
├── notes.md
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── state.py
│   ├── graph.py
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── job_analyst.py
│   │   ├── resume_analyzer.py
│   │   ├── skill_gap.py
│   │   ├── interview_prep.py
│   │   └── application_writer.py
│   │
│   ├── tools/
│   │   └── pdf_extractor.py
│   │
│   ├── utils/
│   │   └── test_groq.py
│   │
│   ├── test_state.py
│   ├── test_job_analyst.py
│   ├── test_resume_analyzer.py
│   ├── test_skill_gap.py
│   ├── test_interview_prep.py
│   ├── test_application_writer.py
│   └── test_graph.py
│
├── frontend/
│   └── app.py
│
├── data/
│   └── uploaded_resume.pdf
│
└── outputs/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

Navigate into the project:

```bash
cd day-15-careerforge-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run frontend/app.py
```

The Streamlit interface will open in your browser.

## 🧪 Testing Individual Agents

Run individual agent tests from the project root:

```bash
python -m src.test_state

python -m src.test_job_analyst

python -m src.test_resume_analyzer

python -m src.test_skill_gap

python -m src.test_interview_prep

python -m src.test_application_writer
```

### Test the Complete LangGraph Workflow

```bash
python -m src.test_graph
```

## 📊 Current Features

- [x] Groq API integration
- [x] Shared state management using TypedDict
- [x] Job Description Analyst Agent
- [x] Resume Analyzer Agent
- [x] PDF text extraction
- [x] Skill Gap Analyst Agent
- [x] Interview Preparation Agent
- [x] Application Writer Agent
- [x] LangGraph workflow orchestration
- [x] Parallel execution of independent agents
- [x] Streamlit frontend implementation

## 🔮 Future Improvements

- Resume parsing with improved extraction accuracy.
- Better grounding of generated content in verified resume information.
- Resume and cover letter PDF downloads.
- Interview question difficulty levels.
- Interview answer evaluation.
- Job recommendation system.
- Persistent storage for previous analyses.
- Improved error handling and validation.
- Secure handling of uploaded resumes.
- Deployment to a cloud platform.

## ⚠️ Current Limitations

- AI-generated information may contain inaccuracies and should be verified.
- Scanned PDFs may require OCR.
- Resume analysis depends on the quality of extracted text.
- The current prototype does not maintain persistent user accounts.
- Generated application materials require human review before submission.

## 👨‍💻 Author

**Manu Krishna C K**

B.Tech Information Technology  
Government Engineering College Palakkad

GitHub: https://github.com/manukrishna804

LinkedIn: https://www.linkedin.com/in/manu-krishna-c-k/

---

*CareerForge AI – Turning resumes into career intelligence.*