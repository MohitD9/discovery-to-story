from typing import List, Literal
from pydantic import BaseModel, Field
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))


class ProblemStatement(BaseModel):
    current_state: str = Field(description="What is happening now")
    pain_points: List[str] = Field(
        description="Key problems being experienced")
    desired_outcome: str = Field(description="What success looks like")
    success_metrics: List[str] = Field(
        description="How success will be measured")


class UserPersona(BaseModel):
    role: str
    goals: List[str]
    frustrations: List[str]
    technical_literacy: Literal["low", "medium", "high"]


class UserStory(BaseModel):
    as_a: str
    i_want: str
    so_that: str
    acceptance_criteria: List[str]
    priority: Literal["must", "should", "could", "wont"]
    effort: Literal["small", "medium", "large"]


class AIRecommendation(BaseModel):
    capability: Literal["RAG", "classification",
                        "generation", "summarisation", "agentic"]
    rationale: str
    data_requirements: List[str]
    implementation_risks: List[str]


class DeliveryArtefacts(BaseModel):
    problem_statement: ProblemStatement
    personas: List[UserPersona]
    user_stories: List[UserStory]
    ai_recommendation: AIRecommendation


class DiscoveryState(BaseModel):
    original_problem: str
    answers: dict = {}
    question_count: int = 0
    is_complete: bool = False
