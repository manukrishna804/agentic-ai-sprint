# CareerForge AI – Development Notes

These notes document the concepts, implementation decisions, technologies and learning outcomes while developing CareerForge AI.

---

## Day 15 – Multi-Agent AI System

### Project Idea

Build a career intelligence assistant using multiple specialized AI agents.

Instead of asking one LLM to perform every task, divide the responsibilities among independent agents and orchestrate them using LangGraph.

### Core Concepts Learned

1. Agentic AI
2. Multi-agent architecture
3. LangGraph
4. Shared state management
5. Structured output
6. Prompt engineering
7. Parallel agent execution
8. Workflow orchestration
9. LLM integration using Groq
10. PDF processing

---

## 1. Groq API Integration

### Purpose

Connect Python applications to an LLM using the Groq API.

### Implementation

Library:

```python
from langchain_groq import ChatGroq
```

Initialize the model:

```python
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)
```

### Important Parameters

- `model`: Specifies the LLM.
- `temperature`: Controls response variability.
- `with_structured_output()`: Requests output following a Pydantic schema.

---

## 2. Shared State Management

File: `src/state.py`

LangGraph uses shared state to pass information between agents.

```python
from typing import TypedDict

class CareerForgeState(TypedDict, total=False):

    job_description: str
    resume_text: str

    job_analysis: dict
    resume_analysis: dict

    skill_gap_analysis: dict

    interview_questions: dict
    application_materials: dict

    final_report: dict
```

### Why Shared State?

Each agent reads relevant information from the state and returns its results.

For example:

- Job Analyst reads `job_description`.
- Resume Analyzer reads `resume_text`.
- Skill Gap Analyst reads `job_analysis` and `resume_analysis`.
- Interview Agent reads all three analysis outputs.

---

## 3. Structured Output with Pydantic

Pydantic helps define the expected structure of LLM responses.

Example:

```python
from pydantic import BaseModel, Field
from typing import List

class InterviewQuestions(BaseModel):

    technical_questions: List[str] = Field(
        description="Technical interview questions"
    )

    coding_questions: List[str] = Field(
        description="Coding questions"
    )

    project_questions: List[str] = Field(
        description="Project-related questions"
    )

    hr_questions: List[str] = Field(
        description="HR questions"
    )
```

### Benefits

- Consistent output structure.
- Easier integration with Python.
- Reduced manual response parsing.
- Better compatibility with downstream agents.

---

## 4. Job Analyst Agent

File: `src/agents/job_analyst.py`

### Responsibility

Analyze a job description and extract:

- Job title.
- Required experience.
- Technical skills.
- Soft skills.
- Responsibilities.
- Qualifications.

### Input

Job description text.

### Output

`job_analysis`

The output is stored as a dictionary using:

```python
result.model_dump()
```

---

## 5. Resume Analyzer Agent

File: `src/agents/resume_analyzer.py`

### Responsibility

Analyze resume content and extract:

- Candidate name.
- Email.
- Education.
- Technical skills.
- Soft skills.
- Projects.
- Experience.
- Achievements.

### Input

Extracted resume text.

### Output

`resume_analysis`

### PDF Extraction

File: `src/tools/pdf_extractor.py`

Library:

```python
import fitz
```

PyMuPDF extracts text from PDF documents.

Basic implementation:

```python
document = fitz.open(pdf_path)

extracted_text = ""

for page in document:
    extracted_text += page.get_text() + "\n"

document.close()
```

Note: Scanned PDFs may need OCR because they do not necessarily contain extractable text.

---

## 6. Skill Gap Analyst Agent

File: `src/agents/skill_gap.py`

### Responsibility

Compare job requirements against the candidate's resume.

### Output Categories

1. Matching skills.
2. Missing skills.
3. Additional skills.
4. Skill recommendations.
5. Overall assessment.

### Example

Job requirements:

```text
Python
FastAPI
PostgreSQL
Docker
Machine Learning
```

Candidate skills:

```text
Python
FastAPI
PostgreSQL
Machine Learning
OpenCV
```

Potential output:

```text
Matching:
Python, FastAPI, PostgreSQL, Machine Learning

Missing:
Docker

Additional:
OpenCV
```

Important: A skill not mentioned in a resume is not necessarily a skill the candidate lacks. Treat this as a resume evidence gap until verified.

---

## 7. Interview Preparation Agent

File: `src/agents/interview_prep.py`

### Responsibility

Generate personalized interview questions using job and candidate information.

### Four Categories

1. Technical questions.
2. Coding questions.
3. Project questions.
4. HR questions.

Current target: 5 questions per category.

Total: 20 questions.

### Important Learning

The prompt must explicitly instruct the LLM not to invent candidate experience or project implementation details.

---

## 8. Application Writer Agent

File: `src/agents/application_writer.py`

### Responsibility

Generate personalized job application materials.

### Outputs

1. Cover letter.
2. Application email.
3. Resume improvement suggestions.

### Important Learning

Application materials must be grounded in verified resume information.

Never invent:

- Internship responsibilities.
- Technologies used.
- Project features.
- Performance metrics.
- Academic achievements.

Human verification is necessary before submitting generated applications.

---

## 9. LangGraph Workflow

File: `src/graph.py`

### What is LangGraph?

LangGraph is a framework for building stateful, multi-step LLM workflows.

It allows us to define:

- Nodes.
- Edges.
- Shared state.
- Workflow execution.
- Conditional routing.
- Parallel execution.

### Nodes

In CareerForge AI, each specialized agent is registered as a graph node.

```python
workflow.add_node("job_analyst", job_analyst_agent)

workflow.add_node("resume_analyzer", resume_analyzer_agent)

workflow.add_node("skill_gap", skill_gap_agent)

workflow.add_node("interview_prep", interview_prep_agent)

workflow.add_node("application_writer", application_writer_agent)
```

### Edges

Start independent agents:

```python
workflow.add_edge(START, "job_analyst")

workflow.add_edge(START, "resume_analyzer")
```

Connect analysis agents:

```python
workflow.add_edge("job_analyst", "skill_gap")

workflow.add_edge("resume_analyzer", "skill_gap")
```

Connect output-generation agents:

```python
workflow.add_edge("skill_gap", "interview_prep")

workflow.add_edge("skill_gap", "application_writer")
```

End workflow:

```python
workflow.add_edge("interview_prep", END)

workflow.add_edge("application_writer", END)
```

Compile:

```python
careerforge_graph = workflow.compile()
```

Execute:

```python
final_state = careerforge_graph.invoke(initial_state)
```

### Important Concept: Parallel Execution

Job Analyst and Resume Analyzer do not depend on each other.

Therefore, they can execute independently.

LangGraph waits for both branches before executing Skill Gap Analyst.

Interview Preparation and Application Writer also execute independently after skill gap analysis.

---

## 10. Streamlit Frontend

File: `frontend/app.py`

### Purpose

Provide an interactive interface for CareerForge AI.

### Main Components

- Page configuration.
- Sidebar.
- Resume PDF uploader.
- Job description input.
- Analyze button.
- Progress indicators.
- Job analysis display.
- Resume analysis display.
- Skill gap results.
- Interview questions.
- Application materials.

### Run Command

```powershell
streamlit run frontend/app.py
```

---

## 11. Environment Configuration

### `.env`

```env
GROQ_API_KEY=your_groq_api_key
```

### `.env.example`

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never upload `.env` to GitHub.

---

## 12. Useful Commands

Activate environment:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Test individual agents:

```powershell
python -m src.test_job_analyst

python -m src.test_resume_analyzer

python -m src.test_skill_gap

python -m src.test_interview_prep

python -m src.test_application_writer
```

Test complete graph:

```powershell
python -m src.test_graph
```

Run application:

```powershell
streamlit run frontend/app.py
```

---

## 13. Current Development Status

| Component | Status |
|---|---|
| Project setup | Completed |
| Groq API integration | Completed |
| Shared state | Completed |
| Job Analyst | Completed |
| Resume Analyzer | Completed |
| PDF extractor | Implemented |
| Skill Gap Analyst | Completed |
| Interview Preparation | Completed |
| Application Writer | Completed |
| LangGraph orchestration | Completed |
| Streamlit frontend | Implemented; integration testing pending |

---

## 14. Future Development Ideas

- Improve factual grounding of generated responses.
- Add resume download functionality.
- Add cover letter PDF generation.
- Add interview answer evaluation.
- Add job recommendation functionality.
- Add conversation history.
- Add persistent storage.
- Add OCR support for scanned resumes.
- Add secure file handling and deletion.
- Deploy the application.

---

## Key Takeaway

The main learning outcome is understanding how multiple specialized AI agents can cooperate through a shared state and a graph-based workflow.

CareerForge AI demonstrates the transition from a basic LLM application to a multi-agent system that performs several dependent and independent tasks.