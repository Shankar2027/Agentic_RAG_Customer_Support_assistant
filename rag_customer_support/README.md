
-----

````markdown
# 🤖 Agentic-RAG: Intelligent Customer Support with HITL
### Orchestrating LLM Reliability with LangGraph, ChromaDB, and Llama-3.3

![Banner](https://img.shields.io/badge/Innomatics-Final_Project-orange?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/Flow-LangGraph-blue?style=for-the-badge)
![Groq](https://img.shields.io/badge/Speed-Groq_Llama3-black?style=for-the-badge)

## 🌟 Executive Summary
In an era where LLM hallucinations can damage brand trust, **Agentic-RAG** provides a robust solution. This isn't just a chatbot; it's a **state-aware AI Agent**. By leveraging **LangGraph**, the system evaluates its own retrieval quality in real-time. If the knowledge base cannot confidently answer a user, the system autonomously triggers a **Human-in-the-Loop (HITL)** escalation path.

---

## 🏗️ System Architecture & Workflow

The intelligence of this system lies in its **Directed Acyclic Graph (DAG)** structure, which ensures that every query follows a strictly governed path of logic.

### Data Engineering Pipeline
1. **Semantic Ingestion:** PDF documentation is parsed and decomposed using `RecursiveCharacterTextSplitter`.
2. **Vector Space:** Chunks are mapped into a 384-dimensional vector space using `all-MiniLM-L6-v2`.
3. **Persistence:** Indexed data is managed locally via **ChromaDB** for rapid semantic retrieval.

### Agentic Decision Flow
- **Retrieve Node:** Fetches top-k relevant documentation chunks.
- **Conditional Router:** Evaluates the `Similarity Score`. 
- **Generation Node:** If `Score > 0.3`, the Llama-3 model synthesizes a professional response.
- **Escalation Node:** If `Score < 0.3`, the agent acknowledges its limitation and triggers the human hand-off.

---

## 🛠️ The Tech Stack
| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Brain** | Llama-3.3-70b (via Groq) | Advanced reasoning & response synthesis |
| **Orchestrator** | LangGraph | State management and conditional routing |
| **Memory** | ChromaDB | Persistent semantic vector storage |
| **Embeddings** | HuggingFace Transformers | Mathematical representation of text |
| **Observability** | LangSmith | Real-time tracing and debugging |

---

## 🚀 Deployment Guide

### 1. Environment Setup
```bash
git clone [https://github.com/YOUR_USERNAME/rag_customer_support.git](https://github.com/YOUR_USERNAME/rag_customer_support.git)
cd rag_customer_support
python -m venv myworld
source myworld/Scripts/activate  # Windows
pip install -r requirements.txt
````

### 2\. Configuration (`.env`)

```env
GROQ_API_KEY=ls_...
LANGCHAIN_API_KEY=lsv2_...
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=Innomatics_Final_Project
```

### 3\. Execution

```bash
# Ingest Knowledge Base
python -m src.ingestion

# Launch Assistant
python main.py
```

-----

## 🧪 Advanced Testing Scenarios

### ✅ The "Confused User" Test (OOD)

**Query:** *"How do I bake a chocolate cake?"*
**Logic:** The retriever finds a score of **-0.49**.
**Result:** `---ESCALATING TO HUMAN---`. The system maintains integrity by refusing to answer out-of-scope questions.

### ✅ The "Policy Expert" Test (In-Domain)

**Query:** *"What is the refund policy?"*
**Logic:** The retriever finds a high-confidence match in `knowledge_base.pdf`.
**Result:** `Final Answer: 30-day refund for unused products.`

-----

## 🛡️ Design Philosophy & Trade-offs

  - **Why LangGraph?** Traditional LangChain chains are linear. LangGraph allows for "cycles" and "conditional branching," making the AI behave like an agent rather than a simple script.
  - **Similarity Threshold:** A value of `0.3` was chosen through empirical testing to minimize False Negatives while maximizing Hallucination Protection.

-----

## 👨‍💻 Developer

**Mopur Shankar Reddy** *Agentic AI Intern | Innomatics Research Labs* 
