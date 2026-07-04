
from fastapi import FastAPI, HTTPException

from agent import graph
from models import AgentRequest, AgentResponse

app = FastAPI(
    title="Autonomous AI Agent",
    version="1.0.0",
    description="Autonomous AI Agent using FastAPI + LangGraph + Gemini"
)


@app.get("/")
def home():
    return {
        "message": "Autonomous AI Agent is Running "
    }


@app.post("/agent", response_model=AgentResponse)
def run_agent(request: AgentRequest):

    try:

        initial_state = {
            "request": request.request,
            "plan": [],
            "report": "",
            "document": ""
        }

        result = graph.invoke(initial_state)

        return AgentResponse(
            status="success",
            plan=result["plan"],
            summary=result["report"][:300] + "...",
            document=result["document"]
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )