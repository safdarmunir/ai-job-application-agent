from llm import generate_response


def analyze_resume(resume_text):

    prompt = f"""
You are a professional Resume Analysis Agent.

Analyze the following resume.

Resume:

{resume_text}

Provide:

1. Professional Summary

2. Technical Skills

3. Soft Skills

4. Work Experience Summary

5. Strengths

6. Weaknesses

7. Recommended Job Roles

Be detailed and professional.
"""

    return generate_response(prompt)