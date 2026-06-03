from llm import generate_response


def generate_interview_questions(
    resume_analysis,
    jd_analysis,
    gap_report
):

    prompt = f"""
You are an AI Interview Coach.

Candidate Analysis:

{resume_analysis}

Job Analysis:

{jd_analysis}

Gap Analysis:

{gap_report}

Generate:

1. 10 Technical Questions
2. 5 Behavioral Questions
3. 5 HR Questions
4. Suggested Answers

Be detailed and professional.
"""

    return generate_response(prompt)