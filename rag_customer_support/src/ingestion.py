import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def ingest_pdf(file_path):
    print(f"Loading {file_path}...")
    loader = PyPDFLoader(file_path)
    data = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
    chunks = text_splitter.split_documents(data)
    
    # This creates the 'chroma_db' folder automatically
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"),
        persist_directory="./chroma_db"
    )
    print("Success! Vector database created in ./chroma_db")

if __name__ == "__main__":
    # Change 'knowledge_base.pdf' to your actual file name
    ingest_pdf("./data/knowledge_base.pdf")