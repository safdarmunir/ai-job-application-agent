import os
import re
import time
import streamlit as st

from workflow import run_job_application_workflow
from docx_exporter import save_docx

# ==================================
# Page Config
# ==================================

st.set_page_config(
    page_title="AI Job Application Agent",
    page_icon="💼",
    layout="wide"
)

# ==================================
# Sidebar
# ==================================

with st.sidebar:

    st.title(
        "💼 AI Job Application Agent"
    )

    st.markdown("""
### Features

✅ Resume Analysis

✅ Job Description Analysis

✅ Gap Analysis

✅ ATS Match Score

✅ Job Fit Recommendation

✅ Resume Tailoring

✅ Cover Letter Generation

✅ Interview Preparation

### Model

Qwen via Ollama
""")

# ==================================
# Main UI
# ==================================

st.title(
    "💼 AI Job Application Agent"
)

st.write(
    "Upload your resume and paste a job description to generate a tailored application package."
)

# ==================================
# Resume Upload
# ==================================

uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)

# ==================================
# Job Description
# ==================================

job_description = st.text_area(
    "📋 Job Description",
    height=250,
    placeholder="""
AI Engineer

Requirements:
- Python
- LangChain
- LangGraph
- FastAPI
- Docker
- RAG
"""
)

# ==================================
# Analyze Button
# ==================================

if st.button(
    "🚀 Analyze Application"
):

    if uploaded_file is None:

        st.warning(
            "Please upload a resume."
        )

    elif not job_description.strip():

        st.warning(
            "Please enter a job description."
        )

    else:

        try:

            start_time = time.time()

            with st.spinner(
                "Analyzing Resume and Job Description..."
            ):

                os.makedirs(
                    "resumes",
                    exist_ok=True
                )

                os.makedirs(
                    "outputs",
                    exist_ok=True
                )

                # Save uploaded resume

                resume_path = os.path.join(
                    "resumes",
                    uploaded_file.name
                )

                with open(
                    resume_path,
                    "wb"
                ) as f:

                    f.write(
                        uploaded_file.getbuffer()
                    )

                # Run workflow

                result = run_job_application_workflow(
                    resume_path,
                    job_description
                )

                # Save DOCX files

                save_docx(
                    result["tailored_resume"],
                    "outputs/tailored_resume.docx"
                )

                save_docx(
                    result["cover_letter"],
                    "outputs/cover_letter.docx"
                )

                # Save TXT files

                with open(
                    "outputs/tailored_resume.txt",
                    "w",
                    encoding="utf-8"
                ) as f:

                    f.write(
                        result["tailored_resume"]
                    )

                with open(
                    "outputs/cover_letter.txt",
                    "w",
                    encoding="utf-8"
                ) as f:

                    f.write(
                        result["cover_letter"]
                    )

                with open(
                    "outputs/interview_questions.txt",
                    "w",
                    encoding="utf-8"
                ) as f:

                    f.write(
                        result["interview_questions"]
                    )

                with open(
                    "outputs/job_fit.txt",
                    "w",
                    encoding="utf-8"
                ) as f:

                    f.write(
                        result["job_fit"]
                    )

            elapsed = round(
                time.time() - start_time,
                2
            )

            # ==================================
            # Match Score
            # ==================================

            gap_report = result["gap_report"]

            match = re.search(
                r"Match Score.*?(\d+)\s*/\s*100",
                gap_report,
                re.IGNORECASE | re.DOTALL
            )

            if match:

                score = int(
                    match.group(1)
                )

            else:

                score = 0

            st.success(
                f"✅ Analysis Complete in {elapsed} seconds"
            )

            if score >= 80:

                st.success(
                    f"🎯 Excellent Match ({score}%)"
                )

            elif score >= 60:

                st.warning(
                    f"🎯 Moderate Match ({score}%)"
                )

            else:

                st.error(
                    f"🎯 Low Match ({score}%)"
                )

            st.info(
                f"⏱ Processing Time: {result['processing_time']} seconds"
            )

            # ==================================
            # Job Fit Recommendation
            # ==================================

            with st.expander(
                "🚀 Job Fit Recommendation",
                expanded=True
            ):

                st.markdown(
                    result["job_fit"]
                )

            # ==================================
            # Resume Analysis
            # ==================================

            with st.expander(
                "📄 Resume Analysis"
            ):

                st.markdown(
                    result["resume_analysis"]
                )

            # ==================================
            # JD Analysis
            # ==================================

            with st.expander(
                "📋 Job Description Analysis"
            ):

                st.markdown(
                    result["jd_analysis"]
                )

            # ==================================
            # Gap Analysis
            # ==================================

            with st.expander(
                "🎯 Gap Analysis",
                expanded=True
            ):

                st.markdown(
                    result["gap_report"]
                )

            # ==================================
            # Tailored Resume
            # ==================================

            with st.expander(
                "✍️ Tailored Resume"
            ):

                st.markdown(
                    result["tailored_resume"]
                )

                st.download_button(
                    label="⬇ Download Tailored Resume",
                    data=result["tailored_resume"],
                    file_name="tailored_resume.txt",
                    mime="text/plain"
                )

            # ==================================
            # Cover Letter
            # ==================================

            with st.expander(
                "📨 Cover Letter"
            ):

                st.markdown(
                    result["cover_letter"]
                )

                st.download_button(
                    label="⬇ Download Cover Letter",
                    data=result["cover_letter"],
                    file_name="cover_letter.txt",
                    mime="text/plain"
                )

            # ==================================
            # Interview Questions
            # ==================================

            with st.expander(
                "🎤 Interview Questions"
            ):

                st.markdown(
                    result["interview_questions"]
                )

                st.download_button(
                    label="⬇ Download Interview Questions",
                    data=result["interview_questions"],
                    file_name="interview_questions.txt",
                    mime="text/plain"
                )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# ==================================
# Footer
# ==================================

st.divider()

st.caption(
    "Built with Ollama • Qwen • Streamlit • Multi-Agent Architecture"
)