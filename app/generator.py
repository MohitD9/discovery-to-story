import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import json
from groq import Groq
from models import (
    ProblemStatement, UserPersona, UserStory,
    AIRecommendation, DeliveryArtefacts
)
from dotenv import load_dotenv
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.1-8b-instant"


def call_llm(prompt: str, max_tokens: int = 800) -> str:
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=MODEL,
        max_tokens=max_tokens,
        temperature=0.3
    )
    return response.choices[0].message.content.strip()


def parse_json(text: str) -> dict:
    start = text.find("{")
    end = text.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError(f"No JSON found in response: {text}")
    return json.loads(text[start:end])


def parse_json_list(text: str) -> list:
    start = text.find("[")
    end = text.rfind("]") + 1
    if start == -1 or end == 0:
        raise ValueError(f"No JSON list found in response: {text}")
    return json.loads(text[start:end])


def generate_problem_statement(summary: str) -> ProblemStatement:
    prompt = (
        "Based on this discovery session, write a consulting problem statement.\n\n"
        f"{summary}\n\n"
        "Return ONLY valid JSON — no markdown, no explanation:\n"
        '{{"current_state": "one sentence", "pain_points": ["p1", "p2", "p3"], '
        '"desired_outcome": "one sentence", "success_metrics": ["m1", "m2", "m3"]}}'
    )
    return ProblemStatement(**parse_json(call_llm(prompt)))


def generate_personas(summary: str) -> list:
    prompt = (
        "Based on this discovery session, identify 2 user personas.\n\n"
        f"{summary}\n\n"
        "Return ONLY valid JSON list — no markdown, no explanation:\n"
        '[{{"role": "title", "goals": ["g1", "g2"], "frustrations": ["f1", "f2"], '
        '"technical_literacy": "low"}}, '
        '{{"role": "title", "goals": ["g1", "g2"], "frustrations": ["f1", "f2"], '
        '"technical_literacy": "medium"}}]'
    )
    data = parse_json_list(call_llm(prompt))
    return [UserPersona(**p) for p in data]


def generate_user_stories(summary: str) -> list:
    prompt = (
        "Based on this discovery session, write 6 user stories in Agile format.\n\n"
        f"{summary}\n\n"
        "Return ONLY valid JSON list — no markdown, no explanation.\n"
        "priority must be one of: must, should, could, wont\n"
        "effort must be one of: small, medium, large\n\n"
        '[{{"as_a": "user type", "i_want": "feature", "so_that": "benefit", '
        '"acceptance_criteria": ["ac1", "ac2"], "priority": "must", "effort": "medium"}}]'
    )
    data = parse_json_list(call_llm(prompt, 1200))
    return [UserStory(**s) for s in data]


def generate_ai_recommendation(summary: str) -> AIRecommendation:
    prompt = (
        "Based on this problem, recommend the best AI capability to use.\n\n"
        f"{summary}\n\n"
        "capability must be one of: RAG, classification, generation, summarisation, agentic\n\n"
        "Return ONLY valid JSON — no markdown, no explanation:\n"
        '{{"capability": "generation", "rationale": "explanation", '
        '"data_requirements": ["d1", "d2"], "implementation_risks": ["r1", "r2"]}}'
    )
    return AIRecommendation(**parse_json(call_llm(prompt)))


def generate_all(summary: str) -> DeliveryArtefacts:
    print("Generating problem statement...")
    problem_statement = generate_problem_statement(summary)

    print("Generating personas...")
    personas = generate_personas(summary)

    print("Generating user stories...")
    user_stories = generate_user_stories(summary)

    print("Generating AI recommendation...")
    ai_recommendation = generate_ai_recommendation(summary)

    return DeliveryArtefacts(
        problem_statement=problem_statement,
        personas=personas,
        user_stories=user_stories,
        ai_recommendation=ai_recommendation
    )