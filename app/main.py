from dotenv import load_dotenv
from exporter import export_artefacts
from generator import generate_all
from discovery import generate_question, update_state, build_summary
from models import DiscoveryState
import streamlit as st
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

st.set_page_config(page_title="Discovery to User Stories", layout="wide")
st.title("AI Discovery to Delivery Artefacts")
st.caption("From client problem to sprint-ready artefacts in minutes")

# initialise session state
if "stage" not in st.session_state:
    st.session_state.stage = "input"
if "state" not in st.session_state:
    st.session_state.state = None
if "current_question" not in st.session_state:
    st.session_state.current_question = None
if "artefacts" not in st.session_state:
    st.session_state.artefacts = None

# Stage 1 — Problem Input
if st.session_state.stage == "input":
    st.subheader("Step 1 — Describe the client problem")
    problem = st.text_area(
        "What problem is the client trying to solve?",
        placeholder="Our invoice processing takes 3 days manually across 6 teams...",
        height=120)
    if st.button("Start Discovery") and problem:
        state = DiscoveryState(original_problem=problem)
        st.session_state.state = state
        st.session_state.current_question = generate_question(state)
        st.session_state.stage = "discovery"
        st.rerun()

# Stage 2 — Discovery Questions
elif st.session_state.stage == "discovery":
    st.subheader("Step 2 — Discovery")
    state = st.session_state.state
    st.info(f"**Problem:** {state.original_problem}")
    st.progress(state.question_count / 3)
    st.write(f"**Question {state.question_count + 1} of 3:**")
    st.write(st.session_state.current_question)

    answer = st.text_input("Your answer", key=f"answer_{state.question_count}")

    if st.button("Next") and answer:
        state = update_state(state, st.session_state.current_question, answer)
        st.session_state.state = state

        if state.is_complete:
            st.session_state.stage = "generating"
        else:
            st.session_state.current_question = generate_question(state)
        st.rerun()

# Stage 3 — Generating
elif st.session_state.stage == "generating":
    st.subheader("Generating artefacts...")
    with st.spinner("Analysing problem and generating delivery artefacts..."):
        summary = build_summary(st.session_state.state)
        artefacts = generate_all(summary)
        st.session_state.artefacts = artefacts
        st.session_state.stage = "artefacts"
    st.rerun()

# Stage 4 — Display Artefacts
elif st.session_state.stage == "artefacts":
    st.subheader("Step 3 — Delivery Artefacts")
    artefacts = st.session_state.artefacts

    tabs = st.tabs([
        "Problem Statement",
        "User Personas",
        "User Stories",
        "AI Recommendation"
    ])

    with tabs[0]:
        ps = artefacts.problem_statement
        st.write(f"**Current state:** {ps.current_state}")
        st.write(f"**Desired outcome:** {ps.desired_outcome}")
        st.write("**Pain points:**")
        for p in ps.pain_points:
            st.write(f"- {p}")
        st.write("**Success metrics:**")
        for m in ps.success_metrics:
            st.write(f"- {m}")

    with tabs[1]:
        for persona in artefacts.personas:
            with st.expander(f"{persona.role} — {persona.technical_literacy} technical literacy"):
                st.write("**Goals:**")
                for g in persona.goals:
                    st.write(f"- {g}")
                st.write("**Frustrations:**")
                for f in persona.frustrations:
                    st.write(f"- {f}")

    with tabs[2]:
        for i, story in enumerate(artefacts.user_stories, 1):
            with st.expander(f"US{i:02d} [{story.priority.upper()}] [{story.effort}] — As a {story.as_a}"):
                st.write(f"**I want:** {story.i_want}")
                st.write(f"**So that:** {story.so_that}")
                st.write("**Acceptance criteria:**")
                for ac in story.acceptance_criteria:
                    st.write(f"- {ac}")

    with tabs[3]:
        ai = artefacts.ai_recommendation
        st.metric("Recommended AI Capability", ai.capability)
        st.write(f"**Rationale:** {ai.rationale}")
        st.write("**Data requirements:**")
        for d in ai.data_requirements:
            st.write(f"- {d}")
        st.write("**Implementation risks:**")
        for r in ai.implementation_risks:
            st.write(f"- {r}")

    st.divider()

    # Export
    output = export_artefacts(artefacts)
    st.download_button(
        label="Export all artefacts",
        data=output,
        file_name="delivery_artefacts.txt",
        mime="text/plain"
    )

    if st.button("Start new session"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
