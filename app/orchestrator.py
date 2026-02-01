from app.agents.planner import planner_agent
from app.agents.analyzer import analyzer_agent
from app.agents.retriever import retriever_agent
from app.agents.writer import writer_agent

def run_agent_pipeline(query: str):
    plan = planner_agent(query)
    analysis = analyzer_agent(query)

    context = retriever_agent(query)

    final_answer = writer_agent(query, context)

    return {
        "query": query,
        "plan": plan,
        "analysis": analysis,
        "final_answer": final_answer
    }
