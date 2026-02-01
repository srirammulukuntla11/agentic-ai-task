# Agentic AI Task – Multi-Agent System

## Overview
This project demonstrates an **Agentic AI system** where a complex user task is handled using multiple specialized agents.  
Each agent has a clear responsibility, and an orchestrator coordinates them to produce a final response.

The goal of this task is to showcase **agent orchestration, task decomposition, and system design**, not model accuracy.

---

## What is Agentic AI?
Agentic AI refers to AI systems composed of multiple autonomous agents that:
- Plan tasks
- Analyze intent
- Retrieve information
- Generate final responses

Instead of one monolithic model, responsibility is divided among agents.

---

## System Architecture

# Agentic AI Task – Multi-Agent System

## Overview
This project demonstrates an **Agentic AI system** where a complex user task is handled using multiple specialized agents.  
Each agent has a clear responsibility, and an orchestrator coordinates them to produce a final response.

The goal of this task is to showcase **agent orchestration, task decomposition, and system design**, not model accuracy.

---

## What is Agentic AI?
Agentic AI refers to AI systems composed of multiple autonomous agents that:
- Plan tasks
- Analyze intent
- Retrieve information
- Generate final responses

Instead of one monolithic model, responsibility is divided among agents.

---

## System Architecture

# Agentic AI Task – Multi-Agent System

## Overview
This project demonstrates an **Agentic AI system** where a complex user task is handled using multiple specialized agents.  
Each agent has a clear responsibility, and an orchestrator coordinates them to produce a final response.

The goal of this task is to showcase **agent orchestration, task decomposition, and system design**, not model accuracy.

---

## What is Agentic AI?
Agentic AI refers to AI systems composed of multiple autonomous agents that:
- Plan tasks
- Analyze intent
- Retrieve information
- Generate final responses

Instead of one monolithic model, responsibility is divided among agents.

---

## System Architecture

User Query
↓
Planner Agent → breaks task into steps
↓
Analyzer Agent → understands intent
↓
Retriever Agent → fetches relevant context (optional)
↓
Writer Agent → produces final response

The **Orchestrator** manages execution order and data flow between agents.

---

## Folder Structure

agentic_ai_task/
│
├── app/
│ ├── main.py # FastAPI entry point
│ ├── orchestrator.py # Controls agent execution
│ └── agents/
│ ├── planner.py # Task planning
│ ├── analyzer.py # Intent analysis
│ ├── retriever.py # Context retrieval
│ ├── writer.py # Response generation
│ └── init.py
│
├── queues/ # Placeholder for async queues
├── requirements.txt
├── README.md
└── .gitignore


---

## Workflow Explanation

1. **User submits a complex task**
2. **Planner Agent** identifies subtasks
3. **Analyzer Agent** extracts intent and context
4. **Retriever Agent** gathers supporting information
5. **Writer Agent** generates the final response
6. The orchestrator combines outputs into one result

---

## Technology Stack
- Python
- FastAPI
- Modular Agent Design
- Optional Local LLM (FLAN-T5 small)

---

## How to Run the Project

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload

Open browser:
http://127.0.0.1:8000/docs
