from typing import TypedDict


class EmailState(TypedDict):
    sender: str
    subject: str
    body: str
    task: str
    result: str
def decide_task(state: EmailState):
    task = state["task"].lower()

    if task == "classify":
        return "classify"

    elif task == "summarize":
        return "summarize"

    elif task == "reply":
        return "reply"

    else:
        return "unknown"
from agent.email_agent import (
    classify_email,
    summarize_email,
    generate_reply
)


def classify_node(state: EmailState):
    result = classify_email(
        state["sender"],
        state["subject"],
        state["body"]
    )

    return {"result": result}


def summarize_node(state: EmailState):
    result = summarize_email(
        state["sender"],
        state["subject"],
        state["body"]
    )

    return {"result": result}


def reply_node(state: EmailState):
    result = generate_reply(
        state["sender"],
        state["subject"],
        state["body"]
    )

    return {"result": result}
from langgraph.graph import StateGraph, START, END


def build_email_agent():

    graph = StateGraph(EmailState)

    # Add nodes
    graph.add_node("classify", classify_node)
    graph.add_node("summarize", summarize_node)
    graph.add_node("reply", reply_node)

    # Start by deciding which task to perform
    graph.add_conditional_edges(
        START,
        decide_task,
        {
            "classify": "classify",
            "summarize": "summarize",
            "reply": "reply",
        }
    )

    # Connect each node to the end
    graph.add_edge("classify", END)
    graph.add_edge("summarize", END)
    graph.add_edge("reply", END)

    return graph.compile()