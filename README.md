
-----

````markdown
# Agentic RAG Customer Support Assistant 🚀
### Built with LangGraph, ChromaDB, and Llama-3 (Groq)

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/Framework-LangChain-green.svg)](https://www.langchain.com/)
[![Innomatics](https://img.shields.io/badge/Internship-Innomatics_Research_Labs-red.svg)](https://www.innomatics.in/)

## 📌 Project Overview
This project is a production-grade **Retrieval-Augmented Generation (RAG)** system designed for automated customer support. Unlike standard RAG pipelines, this assistant utilizes **Agentic Orchestration** via LangGraph to perform **Human-in-the-Loop (HITL)** escalation when a query falls outside the knowledge base.

### Key Features
* **Stateful Orchestration:** Uses LangGraph to manage complex decision-making nodes.
* **Relevance Filtering:** Implements a similarity-threshold gate to prevent LLM hallucinations.
* **Autonomous Escalation:** Automatically routes out-of-scope queries (e.g., general knowledge) to a human escalation node.
* **High-Speed Inference:** Powered by **Llama-3.3-70b** via Groq Cloud for near-instant responses.

## 🏗️ System Architecture
The system follows a modular architecture:
1.  **Ingestion:** PDF documents are processed, chunked (1000 chars, 100 overlap), and embedded using `all-MiniLM-L6-v2`.
2.  **Storage:** Vectors are stored in a local **ChromaDB** instance for persistence.
3.  **Graph Logic:** * `Retrieve`: Fetches context based on semantic similarity.
    * `Router`: Analyzes relevance scores.
    * `Generate`: Formulates a response if context is valid.
    * `Escalate`: Triggers if the confidence score is below the threshold.



## 🛠️ Tech Stack
* **Orchestration:** LangGraph, LangChain
* **LLM:** Llama-3.3-70b-Versatile (Groq)
* **Vector DB:** ChromaDB
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`)
* **Environment:** Python 3.10+

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.10 or higher
* A Groq Cloud API Key (Get it at [console.groq.com](https://console.groq.com/))

### 2. Installation
```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/rag_customer_support.git](https://github.com/YOUR_USERNAME/rag_customer_support.git)
cd rag_customer_support

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
````

### 3\. Configuration

Create a `.env` file in the root directory and add your credentials:

```env
GROQ_API_KEY=your_groq_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key_here
LANGCHAIN_PROJECT=RAG_Support_Assistant
```

### 4\. Running the System

```bash
# Step 1: Ingest the knowledge base
python -m src.ingestion

# Step 2: Run the Assistant
python main.py
```

## 🧪 Testing and Verification

| Scenario | Sample Query | Expected Outcome |
| :--- | :--- | :--- |
| **Valid Query** | "What is the refund policy?" | **Generate Node:** Returns 30-day policy from PDF. |
| **Out-of-Scope** | "What is the weather in Paris?" | **Escalate Node:** Triggers "Connecting to Human Agent". |

## 🛡️ Design Decisions & Challenges

  * **Threshold Tuning:** A similarity score threshold of **0.3** was implemented to balance between strict retrieval and flexible conversation.
  * **HITL Integration:** To maintain brand trust, the system is designed to admit ignorance rather than hallucinate, achieved through LangGraph's conditional routing.

## 👨‍💻 Author

**Mopur Shankar Reddy** *Agentic AI Intern | Innomatics Research Labs* [LinkedIn](https://www.google.com/search?q=https://www.linkedin.com/in/YOUR_PROFILE) | [GitHub](https://www.google.com/search?q=https://github.com/YOUR_USERNAME)

```
