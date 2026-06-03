from llm import generate_response


def analyze_job_description(job_description):

    prompt = f"""
You are a Job Description Analysis Agent.

Analyze the following job description.

Job Description:

{job_description}

Provide:

1. Job Summary

2. Required Technical Skills

3. Required Soft Skills

4. Responsibilities

5. Experience Requirements

6. Preferred Qualifications

7. Important Keywords

8. Candidate Profile

Be detailed and professional.
"""

    return generate_response(prompt)