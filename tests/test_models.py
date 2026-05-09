import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))

from models import (
    ProblemStatement, UserPersona, UserStory,
    AIRecommendation, DeliveryArtefacts, DiscoveryState
)


def test_problem_statement_valid():
    ps = ProblemStatement(
        current_state="Manual process takes 14 days",
        pain_points=["Slow", "Error-prone"],
        desired_outcome="Automated in 3 days",
        success_metrics=["Under 3 days", "Less than 5% errors"]
    )
    assert ps.current_state == "Manual process takes 14 days"
    assert len(ps.pain_points) == 2


def test_user_story_valid():
    story = UserStory(
        as_a="mortgage analyst",
        i_want="automated data extraction",
        so_that="I save time on manual entry",
        acceptance_criteria=["Data extracted in under 1 hour"],
        priority="must",
        effort="large"
    )
    assert story.priority == "must"
    assert story.effort == "large"


def test_ai_recommendation_valid():
    ai = AIRecommendation(
        capability="generation",
        rationale="Best fit for document generation",
        data_requirements=["Historical data"],
        implementation_risks=["Data quality"]
    )
    assert ai.capability == "generation"


def test_discovery_state_defaults():
    state = DiscoveryState(original_problem="Test problem")
    assert state.question_count == 0
    assert state.is_complete is False
    assert state.answers == {}


def test_discovery_state_completion():
    state = DiscoveryState(
        original_problem="Test problem",
        question_count=3,
        is_complete=True
    )
    assert state.is_complete is True