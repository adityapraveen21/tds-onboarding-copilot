from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI

import os
from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-oss-20b:free",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0
)


class OnBoardingState(TypedDict):
    project_name: str
    kt_document: str

    project_summary: str
    learning_plan: str

    quiz: str
    quiz_answers: str

    knowledge_gaps: str
    mentor_questions: str

    readiness_score: str
    chat_history: str
    chat_response: str
    


def summary_node(state):

    kt = state["kt_document"]

    prompt = f"""
You are an onboarding expert.

Read the KT document and create:

1. Project Objective
2. Client Information
3. Business Goal
4. Important KPIs
5. Key Stakeholders

KT Document:

{kt}

Return plain text only.
Do NOT use HTML.
Do NOT use <br> tags.
Use normal new lines.
"""

    response = llm.invoke(prompt)

    return {
        "project_summary": response.content
    }
    
def learning_plan_node(state):

    summary = state["project_summary"]

    prompt = f"""
Based on this project summary:

{summary}

Create a 5-day onboarding roadmap
for a new TDS.

Keep it practical.
Return plain text only.
Do NOT use HTML.
Do NOT use <br> tags.
Use normal new lines.
"""

    response = llm.invoke(prompt)

    return {
        "learning_plan": response.content
    }

def onboarding_chat_node(state):

    prompt = f"""
You are an AI Onboarding Mentor.

You are helping a newly joined Trainee Decision Scientist.

Project Name:
{state["project_name"]}

KT DOCUMENT:
{state["kt_document"]}

PROJECT SUMMARY:
{state["project_summary"]}

LEARNING PLAN:
{state["learning_plan"]}

KNOWLEDGE GAPS:
{state["knowledge_gaps"]}

READINESS REPORT:
{state["readiness_score"]}

Conversation History:
{state["chat_history"]}

User:
{state["chat_response"]}

Answer naturally.

If the answer exists in the KT document,
base your answer on it.

If it doesn't,
give your best explanation while clearly stating
that it wasn't mentioned in the KT.

Keep answers concise.
"""

    response = llm.invoke(prompt)

    new_history = (
        state["chat_history"]
        + f"\nUser: {state['chat_response']}"
        + f"\nAssistant: {response.content}"
    )

    return {
        "chat_response": response.content,
        "chat_history": new_history
    }

def quiz_node(state):

    summary = state["project_summary"]

    prompt = f"""
Using this project summary:

{summary}

Generate 10 onboarding questions
for a new team member.
Return plain text only.
Do NOT use HTML.
Do NOT use <br> tags.
Use normal new lines.
"""

    response = llm.invoke(prompt)

    return {
        "quiz": response.content
    }
    

def knowledge_gap_node(state):

    kt = state["kt_document"]
    quiz = state["quiz"]
    answers = state["quiz_answers"]

    prompt = f"""
You are a project onboarding reviewer.

KT DOCUMENT:
{kt}

QUIZ QUESTIONS:
{quiz}

USER ANSWERS:
{answers}

Compare the user's answers against the KT document.

Identify:

1. Knowledge gaps
2. Weak concepts
3. Topics requiring further study

Return clear bullet points.
Return plain text only.
Do NOT use HTML.
Do NOT use <br> tags.
Use normal new lines.
"""

    response = llm.invoke(prompt)

    return {
        "knowledge_gaps": response.content
    }

def readiness_score_node(state):

    kt = state["kt_document"]
    answers = state["quiz_answers"]

    prompt = f"""
You are an onboarding evaluator.

KT DOCUMENT:
{kt}

USER ANSWERS:
{answers}

Evaluate the user's readiness.

Provide:

1. Readiness Score (0-100)
2. Strengths
3. Weaknesses
4. Recommendation

Format professionally.

Return plain text only.
Do NOT use HTML.
Do NOT use <br> tags.
Use normal new lines.
"""

    response = llm.invoke(prompt)

    return {
        "readiness_score": response.content
    }

def mentor_questions_node(state):

    gaps = state["knowledge_gaps"]

    prompt = f"""
The employee has the following knowledge gaps:

{gaps}

Generate 10 intelligent questions
they should ask their mentor.

The questions should help them:

- understand the business better
- understand project workflows
- avoid common mistakes
- become productive faster

Return only the questions.

Return plain text only.
Do NOT use HTML.
Do NOT use <br> tags.
Use normal new lines.
"""

    response = llm.invoke(prompt)

    return {
        "mentor_questions": response.content
    }

graph = StateGraph(OnBoardingState)
graph.add_node("summary", summary_node)
graph.add_node("learning_plan", learning_plan_node)
graph.add_node("quiz", quiz_node)
graph.add_node("knowledge_gap", knowledge_gap_node)
graph.add_node("mentor_questions",mentor_questions_node)
graph.add_node("readiness_score",readiness_score_node)
graph.add_node(
    "chat",
    onboarding_chat_node
)


graph.add_edge(START,"summary")
graph.add_edge("summary","learning_plan")
graph.add_edge("learning_plan","quiz")
graph.add_edge("quiz","knowledge_gap")
graph.add_edge("knowledge_gap","readiness_score")
graph.add_edge("readiness_score","mentor_questions")
graph.add_edge("mentor_questions",END)
app = graph.compile()