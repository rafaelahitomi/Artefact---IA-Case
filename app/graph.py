from typing import TypedDict, Literal, Optional
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, SystemMessage

from .llm import get_llm
from .tools import calculator
from .prompts import ROUTER_PROMPT, MATH_EXTRACT_PROMPT, CHAT_PROMPT

class AgentState(TypedDict):
    question: str
    route: Optional[Literal["MATH", "CHAT"]]
    math_expression: Optional[str]
    answer: Optional[str]

llm = get_llm()

def router_node(state: AgentState) -> AgentState:
    q = state["question"]
    msg = [
        SystemMessage(content=ROUTER_PROMPT.format(question=q)),
        HumanMessage(content=q),
    ]
    resp = llm.invoke(msg).content.strip().upper()
    route = "MATH" if "MATH" in resp else "CHAT"
    return {**state, "route": route}

def extract_math_node(state: AgentState) -> AgentState:
    q = state["question"]
    msg = [
        SystemMessage(content=MATH_EXTRACT_PROMPT.format(question=q)),
        HumanMessage(content=q),
    ]
    expr = llm.invoke(msg).content.strip()
    if expr.upper() == "IMPOSSIVEL":
        return {**state, "math_expression": None, "answer": "Não consegui extrair uma expressão matemática válida."}
    return {**state, "math_expression": expr}

def calc_node(state: AgentState) -> AgentState:
    expr = state.get("math_expression")
    if not expr:
        return state
    try:
        result = calculator(expr)
        return {**state, "answer": f"O resultado de `{expr}` é **{result}**."}
    except Exception as e:
        return {**state, "answer": f"Erro ao calcular `{expr}`: {e}"}

def chat_node(state: AgentState) -> AgentState:
    q = state["question"]
    msg = [
        SystemMessage(content=CHAT_PROMPT.format(question=q)),
        HumanMessage(content=q),
    ]
    resp = llm.invoke(msg).content.strip()
    return {**state, "answer": resp}

def route_condition(state: AgentState) -> str:
    return state["route"] or "CHAT"

def build_graph():
    g = StateGraph(AgentState)

    g.add_node("router", router_node)
    g.add_node("extract_math", extract_math_node)
    g.add_node("calc", calc_node)
    g.add_node("chat", chat_node)

    g.set_entry_point("router")

    g.add_conditional_edges(
        "router",
        route_condition,
        {
            "MATH": "extract_math",
            "CHAT": "chat",
        },
    )

    g.add_edge("extract_math", "calc")
    g.add_edge("calc", END)
    g.add_edge("chat", END)

    return g.compile()
