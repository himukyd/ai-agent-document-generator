from langgraph.graph import StateGraph, START, END

from models import AgentState
from utils import call_llm, generate_docx


# Planner Node (LLM Call #1)

def planner(state: AgentState):

    prompt = f"""
You are an Autonomous AI Planner.

User Request:
{state["request"]}

Your task is to create an execution plan.

Rules:
- Break the request into 4-6 high-level tasks.
- Keep tasks short.
- Return ONLY a numbered list.

Example:

1. Understand requirements
2. Create outline
3. Generate content
4. Review output
"""

    response = call_llm(prompt)

    plan = []

    for line in response.splitlines():

        line = line.strip()

        if line:
            line = line.lstrip("0123456789.- ")

            if line:
                plan.append(line)

    return {
        "plan": plan
    }



# Executor Node (LLM Call #2)

def executor(state: AgentState):

    execution_plan = "\n".join(
        [f"{i+1}. {task}" for i, task in enumerate(state["plan"])]
    )

    prompt = f"""
You are an expert business assistant.

User Request:

{state["request"]}

Execution Plan:

{execution_plan}

Follow every task in the execution plan.

Generate one complete professional document.

The document should include:

- Proper Heading
- Executive Summary
- Main Content
- Timeline (if needed)
- Budget (if applicable)
- Risks (if applicable)
- Conclusion

Return ONLY the document.
"""

    report = call_llm(prompt)

    return {
        "report": report
    }


# Reflection Node (LLM Call #3)

def reflection(state: AgentState):

    prompt = f"""
You are a Senior Reviewer.

Review the following document.

Check for:

- Grammar
- Professional tone
- Missing sections
- Repetition
- Formatting
- Completeness

Improve the document wherever necessary.

Return ONLY the improved version.

Document:

{state["report"]}
"""

    final_report = call_llm(prompt)

    document = generate_docx(final_report)

    return {
        "report": final_report,
        "document": document
    }



# Build LangGraph


builder = StateGraph(AgentState)

## create nodes 
builder.add_node("planner", planner)
builder.add_node("executor", executor)
builder.add_node("reflection", reflection)

## edges 
builder.add_edge(START, "planner")
builder.add_edge("planner", "executor")
builder.add_edge("executor", "reflection")
builder.add_edge("reflection", END)

graph = builder.compile()