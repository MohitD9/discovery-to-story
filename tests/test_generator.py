import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

from generator import (
    generate_problem_statement,
    generate_personas,
    generate_user_stories,
    generate_ai_recommendation
)

SUMMARY = """Original problem: Invoice processing takes 3 days manually
current_process: Teams manually key invoices into Excel
user_types: Finance analysts and managers
success_metrics: Process completed in under 4 hours"""


def test_generate_problem_statement():
    result = generate_problem_statement(SUMMARY)
    assert result.current_state
    assert len(result.pain_points) > 0
    assert result.desired_outcome
    assert len(result.success_metrics) > 0


def test_generate_personas():
    result = generate_personas(SUMMARY)
    assert len(result) > 0
    assert result[0].role
    assert result[0].technical_literacy in ["low", "medium", "high"]


def test_generate_user_stories():
    result = generate_user_stories(SUMMARY)
    assert len(result) > 0
    assert result[0].as_a
    assert result[0].priority in ["must", "should", "could", "wont"]
    assert result[0].effort in ["small", "medium", "large"]


def test_generate_ai_recommendation():
    result = generate_ai_recommendation(SUMMARY)
    assert result.capability in ["RAG", "classification", "generation", "summarisation", "agentic"]
    assert result.rationale
    assert len(result.data_requirements) > 0