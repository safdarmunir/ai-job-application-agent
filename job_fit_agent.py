from llm import generate_response


def evaluate_job_fit(
    resume_analysis,
    jd_analysis,
    gap_report
):

    prompt = f"""
You are an AI Career Advisor.

Resume Analysis:

{resume_analysis}

Job Description Analysis:

{jd_analysis}

Gap Analysis:

{gap_report}

Provide:

1. Recommendation (Apply / Maybe Apply / Not Recommended)

2. Match Strength

3. Missing Skills

4. Estimated Interview Chance

5. Action Plan

Keep it concise and professional.
"""

    return generate_response(
        prompt
    )