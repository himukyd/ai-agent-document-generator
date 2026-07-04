#  Python AI Autonomous Agent

An autonomous AI agent built with **FastAPI**, **LangChain**, and **Gemini** that accepts natural language requests, creates its own execution plan, performs the required tasks, and generates polished Microsoft Word (.docx) documents.

This project was built as part of a **Python AI Engineer – Autonomous Agents Build Challenge**.

---

##  Features

- Natural language request processing
- Autonomous task planning (TODO generation)
- Multi-step execution workflow
- Professional DOCX document generation
- FastAPI REST API
- Error handling and validation
- Modular Python architecture

---

##  Tech Stack

- Python 3.12+
- FastAPI
- LangChain
- Google Gemini API
- python-docx
- Pydantic
- Uvicorn

---

##  Project Structure

```
.
├── agent.py              # Agent workflow
├── main.py               # FastAPI application
├── models.py             # Request/Response models
├── utils.py              # Helper functions
├── outputs/              # Generated Word documents
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/<your-username>/python-ai-autonomous-agent.git

cd python-ai-autonomous-agent

python -m venv venv

source venv/bin/activate      # macOS/Linux

venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

##  Run

```bash
uvicorn main:app --reload
```

API:

```
POST /agent
```

Example Request

```json
{
  "request": "Create a project proposal for an AI-powered customer support chatbot."
}
```

---

##  Agent Workflow

1. Receive user request
2. Analyze intent
3. Generate task plan
4. Execute each task
5. Generate structured content
6. Export a professional DOCX document
7. Return API response with document location

---

## Engineering Improvement

**Multi-Step Planning**

The agent first generates its own execution plan before producing the final document. This improves reasoning, task decomposition, and overall output quality while keeping the workflow modular and extensible.

---

## Example Outputs

- Business Proposal
- Technical Design Document
- Meeting Minutes
- Project Plan
- SOP
- Product Specification
- Business Report

---

## Future Improvements

- Conversation Memory
- Tool Calling
- Retrieval-Augmented Generation (RAG)
- Reflection & Self-Verification
- Multi-Agent Architecture
- Streaming Responses
- Docker Deployment

---

## Author

**Himanshu**


Generative AI • Autonomous Agents • LangChain • FastAPI • RAG • LLM Engineering
