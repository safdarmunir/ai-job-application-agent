from llm import generate_response


def tailor_resume(
    resume_analysis,
    jd_analysis,
    gap_analysis
):

    prompt = f"""
You are a Resume Tailoring Agent.

Candidate Analysis:

{resume_analysis}

Job Description Analysis:

{jd_analysis}

Gap Analysis:

{gap_analysis}

Create a tailored resume version.

Include:

1. Professional Summary

2. Key Skills

3. Experience Highlights

4. Projects To Emphasize

5. Keywords To Include

6. ATS Optimization Suggestions

Make it suitable for the target role.
"""

    return generate_response(
        prompt
    )