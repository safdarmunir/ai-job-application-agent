from llm import generate_response


def generate_cover_letter(
    resume_analysis,
    jd_analysis,
    gap_report
):

    prompt = f"""
You are a professional Cover Letter Writing Agent.

Candidate Analysis:

{resume_analysis}

Job Analysis:

{jd_analysis}

Gap Analysis:

{gap_report}

Write a professional cover letter.

Requirements:

1. Professional tone
2. Highlight strengths
3. Align experience with role
4. Show enthusiasm
5. Keep it concise
6. End with a call to action

Return only the cover letter.
"""

    return generate_response(
        prompt
    )