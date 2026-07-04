
from typing import List, TypedDict
from pydantic import BaseModel, Field


# Request Model

class AgentRequest(BaseModel):
    request: str = Field(
        ...,
        description="Natural language request from the user."
    )



# Response Model

class AgentResponse(BaseModel):
    status: str
    plan: List[str]
    summary: str
    document: str



# LangGraph State

class AgentState(TypedDict):
    request: str

    plan: List[str]

    # Executor output
    report: str

    # Generated document path
    document: str