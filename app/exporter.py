import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from models import DeliveryArtefacts
from datetime import datetime


def export_artefacts(artefacts: DeliveryArtefacts) -> str:
    lines = []
    lines.append("=" * 60)
    lines.append("AI DISCOVERY TO DELIVERY ARTEFACTS")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("=" * 60)

    ps = artefacts.problem_statement
    lines.append("\n1. PROBLEM STATEMENT")
    lines.append("-" * 40)
    lines.append(f"Current state: {ps.current_state}")
    lines.append(f"Desired outcome: {ps.desired_outcome}")
    lines.append("Pain points:")
    for p in ps.pain_points:
        lines.append(f"  - {p}")
    lines.append("Success metrics:")
    for m in ps.success_metrics:
        lines.append(f"  - {m}")

    lines.append("\n2. USER PERSONAS")
    lines.append("-" * 40)
    for i, persona in enumerate(artefacts.personas, 1):
        lines.append(f"\nPersona {i}: {persona.role}")
        lines.append(f"Technical literacy: {persona.technical_literacy}")
        lines.append("Goals:")
        for g in persona.goals:
            lines.append(f"  - {g}")
        lines.append("Frustrations:")
        for f in persona.frustrations:
            lines.append(f"  - {f}")

    lines.append("\n3. USER STORY BACKLOG")
    lines.append("-" * 40)
    for i, story in enumerate(artefacts.user_stories, 1):
        priority = story.priority.upper()
        effort = story.effort
        lines.append(f"\nUS{i:02d} [{priority}] [{effort}]")
        lines.append(f"As a {story.as_a},")
        lines.append(f"I want {story.i_want},")
        lines.append(f"So that {story.so_that}.")
        lines.append("Acceptance criteria:")
        for ac in story.acceptance_criteria:
            lines.append(f"  - {ac}")

    ai = artefacts.ai_recommendation
    lines.append("\n4. AI CAPABILITY RECOMMENDATION")
    lines.append("-" * 40)
    lines.append(f"Recommended: {ai.capability}")
    lines.append(f"Rationale: {ai.rationale}")
    lines.append("Data requirements:")
    for d in ai.data_requirements:
        lines.append(f"  - {d}")
    lines.append("Implementation risks:")
    for r in ai.implementation_risks:
        lines.append(f"  - {r}")

    lines.append("\n" + "=" * 60)

    return "\n".join(lines)