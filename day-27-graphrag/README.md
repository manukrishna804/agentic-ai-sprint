# 🧠 KnowledgeGraph AI

### Transform unstructured text into knowledge graphs and retrieve answers using GraphRAG.

KnowledgeGraph AI is a dynamic GraphRAG application that converts user-provided text into structured knowledge graphs using LLM-powered entity and relationship extraction.

Users can submit their own information, automatically build a knowledge graph, visualize connected entities, and ask natural-language questions based on the stored knowledge.

## 🚀 Features

- **Dynamic Knowledge Ingestion:** Submit arbitrary text through the Streamlit interface.
- **Entity Extraction:** Automatically identify people, organizations, technologies, products, locations, and other entities using Groq.
- **Relationship Extraction:** Identify meaningful relationships between extracted entities.
- **Graph Storage:** Store entities and relationships dynamically in Neo4j.
- **Interactive Visualization:** Explore the generated knowledge graph using PyVis.
- **Graph-Based Retrieval:** Retrieve relevant entities and connected relationships using Cypher queries.
- **AI-Powered Question Answering:** Generate answers using Groq based on retrieved graph context.
- **Multi-Hop Retrieval:** Retrieve information across connected relationships.

## 🏗️ Architecture

```text
             User Input
                 |
                 v
          Streamlit Frontend
                 |
                 v
           Groq LLM
                 |
          Entity Extraction
                 |
       Relationship Extraction
                 |
                 v
            Neo4j Database
                 |
          Knowledge Graph
                 |
          +------+------+
          |             |
          v             v
      PyVis Graph   Cypher Retrieval
                        |
                        v
                   Graph Context
                        |
                        v
                     Groq LLM
                        |
                        v
                  AI Generated Answer
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Groq API |
| Graph Database | Neo4j Aura |
| Graph Query Language | Cypher |
| Graph Visualization | PyVis |
| Database Driver | Neo4j Python Driver |

## 📂 Project Structure

```text
day-27-graphrag/
│
├── app.py
├── .env
├── requirements.txt
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── graph_builder.py
│   ├── graph_storage.py
│   ├── graph_visualizer.py
│   ├── ingestion.py
│   ├── llm_extractor.py
│   └── graphrag_engine.py
│
├── test_ingestion.py
├── test_graphrag.py
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
```

```bash
cd agentic-ai-sprint/day-27-graphrag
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

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
NEO4J_URI=your_neo4j_uri
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_neo4j_password

GROQ_API_KEY=your_groq_api_key
```

Add your actual credentials locally. Never commit your `.env` file.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💡 How It Works

### Step 1: Add Knowledge

Enter any text into the Streamlit interface.

Example:

```text
Microsoft was founded by Bill Gates and Paul Allen.
Microsoft developed Windows.
Windows is an operating system.
Microsoft is headquartered in Redmond.
```

### Step 2: Extract Knowledge

Groq automatically extracts entities:

- Bill Gates
- Paul Allen
- Microsoft
- Windows
- Redmond

It also extracts relationships:

```text
Bill Gates  --FOUNDED--> Microsoft
Paul Allen  --FOUNDED--> Microsoft
Microsoft   --DEVELOPED--> Windows
Microsoft   --HEADQUARTERED_IN--> Redmond
```

### Step 3: Store in Neo4j

The extracted entities and relationships are automatically stored in Neo4j.

### Step 4: Visualize the Graph

Explore the generated knowledge graph through the PyVis visualization interface.

### Step 5: Ask Questions

Ask natural-language questions such as:

- Who founded Microsoft?
- Which company developed Windows?
- Where is Microsoft headquartered?
- Who founded the company that developed Windows?

The system retrieves relevant graph relationships and uses Groq to generate an answer.

## 🔍 Example Use Case

**Input:**

```text
Elon Musk founded SpaceX.
SpaceX developed Falcon 9.
Falcon 9 uses reusable rocket technology.
SpaceX is headquartered in Texas.
```

**Question:**

Who founded the company that developed Falcon 9?

**Answer:**

Elon Musk founded SpaceX, the company that developed Falcon 9.

## 🎯 Project Objective

The objective of KnowledgeGraph AI is to demonstrate how Large Language Models and graph databases can work together to transform unstructured information into structured, interconnected knowledge and support relationship-based question answering.

## 👨‍💻 Developer

**Manu Krishna**

B.Tech Information Technology | 2023–2027

GitHub: [@manukrishna804](https://github.com/manukrishna804)


---

**KnowledgeGraph AI | Turning Text into Connected Knowledge.**