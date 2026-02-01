from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.orchestrator import run_agent_pipeline

app = FastAPI(
    title="Agentic AI Task",
    description="Agentic AI system with planner, analyzer, retriever and writer agents",
    version="1.0"
)

@app.get("/")
def redirect_to_docs():
    return RedirectResponse(url="/docs")

@app.post("/run-agent")
def run_agent(query: str):
    return run_agent_pipeline(query)
