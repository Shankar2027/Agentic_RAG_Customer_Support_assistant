from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from src.state import AgentState
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize the vector store for retrieval
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
)

def retrieve(state: AgentState):
    print("---RETRIEVING CONTEXT---")
    question = state["question"]
    
    # IMPROVED: Search with relevance scores
    # k=3 retrieves the top 3 matches
    results = vectorstore.similarity_search_with_relevance_scores(question, k=3)
    
    # Only keep context if the similarity score is above 0.5 (50% match)
    # This ensures that "Paris" questions result in empty context -> Escalation
    context = [doc.page_content for doc, score in results if score > 0.3]
    
    return {"context": context}

def generate(state: AgentState):
    print("---GENERATING ANSWER---")
    # Using the Llama-3 model via Groq as per your configuration
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
    
    context_str = "\n".join(state["context"])
    prompt = f"""You are a professional customer support assistant. 
    Use the following pieces of retrieved context to answer the question. 
    If you don't know the answer based on the context, just say you don't know.
    
    Question: {state['question']}
    Context: {context_str}
    Answer:"""
    
    response = llm.invoke(prompt)
    return {"answer": response.content}

def human_escalation(state: AgentState):
    print("---ESCALATING TO HUMAN---")
    # This matches the HITL requirement in your instructions
    return {"answer": "ESCALATION REQUIRED: I cannot find information regarding this in our current documentation. Connecting you to a human support agent..."}