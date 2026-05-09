import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))

from models import (
    ProblemStatement, UserPersona, UserStory,
    AIRecommendation, DeliveryArtefacts
)
from exporter import export_artefacts


def get_sample_artefacts():
    return DeliveryArtefacts(
        problem_statement=ProblemStatement(
            current_state="Manual process takes 14 days",
            pain_points=["Slow", "Error-prone"],
            desired_outcome="Automated in 3 days",
            success_metrics=["Under 3 days"]
        ),
        personas=[UserPersona(
            role="Mortgage Analyst",
            goals=["Save time"],
            frustrations=["Manual entry"],
            technical_literacy="medium"
        )],
        user_stories=[UserStory(
            as_a="mortgage analyst",
            i_want="automated data extraction",
            so_that="I save time",
            acceptance_criteria=["Data extracted in 1 hour"],
            priority="must",
            effort="large"
        )],
        ai_recommendation=AIRecommendation(
            capability="generation",
            rationale="Best fit for automation",
            data_requirements=["Historical data"],
            implementation_risks=["Data quality"]
        )
    )


def test_export_contains_problem_statement():
    output = export_artefacts(get_sample_artefacts())
    assert "PROBLEM STATEMENT" in output


def test_export_contains_user_stories():
    output = export_artefacts(get_sample_artefacts())
    assert "USER STORY BACKLOG" in output


def test_export_contains_ai_recommendation():
    output = export_artefacts(get_sample_artefacts())
    assert "AI CAPABILITY RECOMMENDATION" in output


def test_export_contains_personas():
    output = export_artefacts(get_sample_artefacts())
    assert "USER PERSONAS" in output


def test_export_is_string():
    output = export_artefacts(get_sample_artefacts())
    assert isinstance(output, str)
    assert len(output) > 100