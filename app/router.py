from typing import Literal
from pydantic import BaseModel, Field

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.prompts import ROUTER_SYSTEM

class Route(BaseModel):
    route: Literal["MATH", "TEXT"] = Field(..., description="Decisão do roteamento: MATH ou TEXT")

_router_prompt = ChatPromptTemplate.from_messages([
    ("system", ROUTER_SYSTEM),
    ("human", "{question}")
])

def make_router(model: str):
    llm = ChatOpenAI(model=model, temperature=0)
    structured = llm.with_structured_output(Route)
    chain = _router_prompt | structured
    return chain
