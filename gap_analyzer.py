from llm import generate_response


def analyze_gap(
    resume_analysis,
    jd_analysis
):

    prompt = f"""
You are a Career Gap Analysis Agent.

Candidate Resume Analysis:

{resume_analysis}

Job Description Analysis:

{jd_analysis}

Perform a detailed comparison.

Return:

1. Match Score (0-100)

2. Matching Skills

3. Missing Skills

4. Experience Gaps

5. Strengths For This Role

6. Weaknesses For This Role

7. Learning Recommendations

8. Final Hiring Assessment

Be detailed and professional.
"""

    return generate_response(
        prompt
    )