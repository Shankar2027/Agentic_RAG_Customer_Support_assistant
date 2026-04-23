from src.state import AgentState

def decide_to_generate(state: AgentState):
    print("---DECIDING NEXT STEP---")
    
    # If no context was retrieved from the PDF, go to Human Escalation
    if not state["context"] or len(state["context"]) == 0:
        print("DECISION: ESCALATE TO HUMAN")
        return "escalate"
    
    # If context exists, proceed to generate the answer
    print("DECISION: GENERATE ANSWER")
    return "generate"