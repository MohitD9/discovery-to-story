from dotenv import load_dotenv
from models import DiscoveryState
from groq import Groq
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.1-8b-instant"

GAPS = [
    "current_process",
    "user_types",
    "success_metrics"
]

MAX_QUESTIONS = 3


def generate_question(state: DiscoveryState) -> str:
    answered = list(state.answers.keys())
    remaining = [g for g in GAPS if g not in answered]

    if not remaining:
        return None

    prompt = f"""You are a senior consultant running a discovery session.

Client problem: {state.original_problem}
Information already gathered: {state.answers}
Still need to understand: {remaining[0]}

Ask ONE short, specific clarifying question to understand {remaining[0]}.
Return only the question, nothing else."""

    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=MODEL,
        max_tokens=100,
        temperature=0.3
    )

    return response.choices[0].message.content.strip()


def update_state(
        state: DiscoveryState,
        question: str,
        answer: str) -> DiscoveryState:
    gap = GAPS[state.question_count]
    state.answers[gap] = answer
    state.question_count += 1
    state.is_complete = state.question_count >= MAX_QUESTIONS
    return state


def build_summary(state: DiscoveryState) -> str:
    summary = f"Original problem: {state.original_problem}\n"
    for key, value in state.answers.items():
        summary += f"{key}: {value}\n"
    return summary
