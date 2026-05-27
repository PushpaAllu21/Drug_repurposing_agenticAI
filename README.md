# 🧬 Retrieval-Augmented Agentic Biomedical AI System

An AI-powered biomedical research assistant for **drug repurposing research** using:

- Hybrid Retrieval (Vector Search + BM25)
- Agentic AI Workflow
- Knowledge Graph Reasoning
- Biomedical NLP
- Evidence-Grounded Hypothesis Generation

---

# 🚀 Project Overview

This project combines:

## Stage 1 — Retrieval-Augmented Generation (RAG)

- PubMed literature retrieval
- Biomedical document chunking
- Embedding generation
- FAISS vector database
- Hybrid retrieval using BM25 + vector search

with

## Stage 2 — Agentic Biomedical Intelligence

- Multi-agent workflow orchestration
- Biomedical entity extraction
- Knowledge graph construction
- Pathway analysis
- Drug matching
- Hypothesis generation
- Validation and reporting

The system analyzes biomedical literature and generates evidence-grounded drug repurposing insights.

---

# 🧠 Final Architecture

```text
User Query
    ↓
Hybrid Retrieval Pipeline
    ↓
Top Biomedical Evidence Chunks
    ↓
Biomedical Entity Extraction
    ↓
Knowledge Graph Construction
    ↓
Pathway Analysis
    ↓
Drug Matching
    ↓
Hypothesis Generation
    ↓
Validation
    ↓
Final Biomedical Report
```

---

# ⚙️ Features

## 🔍 Hybrid Retrieval

- FAISS vector search
- BM25 keyword retrieval
- Evidence ranking
- Semantic biomedical retrieval

---

## 🤖 Agentic Workflow

The project contains multiple AI agents:

- Planner Agent
- Literature Agent
- Entity Extraction Agent
- Pathway Analysis Agent
- Drug Matching Agent
- Hypothesis Agent
- Validation Agent
- Report Agent

---

## 🕸️ Biomedical Knowledge Graph

The system builds a biomedical graph connecting:

- Drugs
- Diseases
- Proteins
- Genes
- Pathways

with confidence-aware relationships.

---

## 🧬 Biomedical NLP

The project supports biomedical entity extraction for:

- Drugs
- Genes
- Diseases
- Proteins
- Pathways

from PubMed literature.

---

## 💊 Drug Repurposing Intelligence

The system generates:

- candidate drugs
- pathway associations
- biological mechanisms
- evidence-grounded hypotheses
- validation summaries

for biomedical research exploration.

---

# 🏗️ Tech Stack

## AI / NLP

- Python
- LangChain
- Transformers
- Groq LLM API

## Retrieval

- FAISS
- BM25
- Sentence Transformers

## Knowledge Graph

- NetworkX

## Frontend

- Streamlit

## Data Sources

- PubMed APIs
- Biomedical literature

---

# 📁 Project Structure

```text
RAGproject/
│
├── agents/
├── app/
├── embeddings/
├── knowledge_graph/
├── logs/
├── main_pipeline/
├── memory/
├── pipelines/
├── reports/
├── retrieval/
├── src/
├── tools/
│
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# ⚡ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Drug_repurposing_agenticAI.git
```

```bash
cd Drug_repurposing_agenticAI
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

# ▶️ Run Agentic Pipeline

```bash
python -m main_pipeline.stage2_agentic_pipeline
```

---

# 🌐 Run Streamlit App

```bash
streamlit run app/streamlit_app.py
```

---

# 📊 Example Workflow

Input:

```text
Suggest repurposing candidates for pancreatic cancer
```

Output:

- Retrieved biomedical evidence
- Extracted entities
- Knowledge graph relationships
- Pathway analysis
- Candidate drugs
- Evidence-grounded hypotheses
- Final biomedical report

---

# 📈 Current Capabilities

✅ Hybrid Retrieval  
✅ Biomedical RAG  
✅ Agentic AI Workflow  
✅ Knowledge Graph Reasoning  
✅ Drug Repurposing Analysis  
✅ Biomedical Entity Extraction  
✅ Evidence Grounding  
✅ Streamlit UI  

---

# 🔮 Future Improvements

- Neo4j graph database
- Clinical trial integration
- BioBERT / SciSpacy NER
- LangGraph orchestration
- Graph-guided retrieval
- DrugBank integration
- Advanced evidence ranking
- Multi-agent memory systems

---

# 🎯 Learning Outcomes

This project helped explore:

- Retrieval-Augmented Generation (RAG)
- Agentic AI systems
- Biomedical NLP
- Knowledge Graphs
- Hybrid Retrieval
- Evidence-grounded reasoning
- Workflow orchestration
- Drug repurposing research pipelines

---

# 📌 Disclaimer

This project is intended for:
- educational purposes
- AI research exploration
- biomedical literature analysis

It is NOT a clinical decision-making system.

---

# 👨‍💻 Author

Pushpa Allu

Biomedical AI | Agentic AI | RAG Systems | Knowledge Graphs