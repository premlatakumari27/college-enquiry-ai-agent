# pyrefly: ignore [missing-import]
from langgraph.graph import StateGraph, END

from state import CollegeState

from nodes.intent_classifier import intent_classifier
from nodes.admission_agent import admission_agent
from nodes.exam_agent import exam_agent
from nodes.fees_agent import fees_agent
from nodes.scholarship_agent import scholarship_agent
from nodes.general_agent import general_agent
from nodes.response_agent import response_agent


builder = StateGraph(CollegeState)

# Nodes
builder.add_node("Intent Classifier", intent_classifier)
builder.add_node("Admission Agent", admission_agent)
builder.add_node("Exam Agent", exam_agent)
builder.add_node("Fees Agent", fees_agent)
builder.add_node("Scholarship Agent", scholarship_agent)
builder.add_node("General Agent", general_agent)
builder.add_node("Response Agent", response_agent)

# Entry Point
builder.set_entry_point("Intent Classifier")


# Routing Function
def route(state: CollegeState):
    return state["intent"]


# Conditional Routing
builder.add_conditional_edges(
    "Intent Classifier",
    route,
    {
        "admission": "Admission Agent",
        "exam": "Exam Agent",
        "fees": "Fees Agent",
        "scholarship": "Scholarship Agent",
        "placement": "General Agent",
        "campus": "General Agent",
        "general": "General Agent",
    },
)

# All agents go to Response Agent
builder.add_edge("Admission Agent", "Response Agent")
builder.add_edge("Exam Agent", "Response Agent")
builder.add_edge("Fees Agent", "Response Agent")
builder.add_edge("Scholarship Agent", "Response Agent")
builder.add_edge("General Agent", "Response Agent")

# End
builder.add_edge("Response Agent", END)

graph = builder.compile()