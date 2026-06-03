from langgraph.graph import StateGraph, END

from state import JobApplicationState

from resume_parser import extract_resume_text
from resume_analyzer import analyze_resume
from jd_analyzer import analyze_job_description
from gap_analyzer import analyze_gap
from resume_tailor import tailor_resume
from cover_letter import generate_cover_letter
from interview_agent import generate_interview_questions


def resume_node(state):

    print("\nRESUME NODE RECEIVED:")
    print(state)

    resume_text = extract_resume_text(
        state["resume_path"]
    )

    state["resume_analysis"] = analyze_resume(
        resume_text[:4000]
    )

    return state


def jd_node(state):

    state["jd_analysis"] = analyze_job_description(
        state["job_description"]
    )

    return state


def gap_node(state):

    state["gap_report"] = analyze_gap(
        state["resume_analysis"],
        state["jd_analysis"]
    )

    return state


def tailor_node(state):

    state["tailored_resume"] = tailor_resume(
        state["resume_analysis"],
        state["jd_analysis"],
        state["gap_report"]
    )

    return state


def cover_letter_node(state):

    state["cover_letter"] = generate_cover_letter(
        state["resume_analysis"],
        state["jd_analysis"],
        state["gap_report"]
    )

    return state


def interview_node(state):

    state["interview_questions"] = generate_interview_questions(
        state["resume_analysis"],
        state["jd_analysis"],
        state["gap_report"]
    )

    return state


graph = StateGraph(
    JobApplicationState
)

graph.add_node(
    "resume",
    resume_node
)

graph.add_node(
    "jd",
    jd_node
)

graph.add_node(
    "gap",
    gap_node
)

graph.add_node(
    "tailor",
    tailor_node
)

graph.add_node(
    "cover",
    cover_letter_node
)

graph.add_node(
    "interview",
    interview_node
)

graph.set_entry_point(
    "resume"
)

graph.add_edge(
    "resume",
    "jd"
)

graph.add_edge(
    "jd",
    "gap"
)

graph.add_edge(
    "gap",
    "tailor"
)

graph.add_edge(
    "tailor",
    "cover"
)

graph.add_edge(
    "cover",
    "interview"
)

graph.add_edge(
    "interview",
    END
)

app = graph.compile()