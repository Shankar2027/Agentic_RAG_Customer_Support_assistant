from typing import List, TypedDict

class AgentState(TypedDict):
    question: str      # The user's query
    context: List[str] # Chunks retrieved from the PDF
    answer: str       # The LLM's response
    score: str        # To decide if we need a human ('yes' or 'no')