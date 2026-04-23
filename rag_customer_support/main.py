import os
from dotenv import load_dotenv
from src.graph import build_graph

load_dotenv()

def main():
    app = build_graph()
    
    print("--- RAG Customer Support Bot Active ---")
    user_input = input("How can I help you today? ")
    
    inputs = {"question": user_input}
    config = {"configurable": {"thread_id": "1"}}
    
    # Run the graph
    for output in app.stream(inputs, config):
        for key, value in output.items():
            print(f"Node '{key}' completed.")
            
    print("\nFinal Answer:", value.get("answer"))

if __name__ == "__main__":
    main()