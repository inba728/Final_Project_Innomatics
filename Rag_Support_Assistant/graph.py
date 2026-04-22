from langgraph.graph import StateGraph
from typing import TypedDict
from rag_pipeline import get_answer
from hitl import escalate_to_human

class State(TypedDict):
    query: str
    response: str

def process_node(state):
    answer, docs = get_answer(state["query"])

    if answer == "ESCALATE":
        return {"response": "ESCALATE"}

    return {"response": answer}

def output_node(state):
    if state["response"] == "ESCALATE":
        human = escalate_to_human(state["query"])
        return {"response": human}
    
    return state

def build_graph():
    builder = StateGraph(State)

    builder.add_node("process", process_node)
    builder.add_node("output", output_node)

    builder.set_entry_point("process")
    builder.add_edge("process", "output")

    return builder.compile()