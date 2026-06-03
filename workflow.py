from resume_parser import extract_resume_text

from resume_analyzer import analyze_resume

from jd_analyzer import analyze_job_description

from gap_analyzer import analyze_gap

from resume_tailor import tailor_resume

from cover_letter import generate_cover_letter

from interview_agent import generate_interview_questions

from job_fit_agent import evaluate_job_fit

import time


def run_job_application_workflow(
    resume_path,
    job_description
):

    start_time = time.time()

    print("\n===== STEP 1: READING RESUME =====\n")

    resume_text = extract_resume_text(
        resume_path
    )

    print("\n===== STEP 2: ANALYZING RESUME =====\n")

    resume_analysis = analyze_resume(
        resume_text[:4000]
    )

    print("\n===== STEP 3: ANALYZING JOB DESCRIPTION =====\n")

    jd_analysis = analyze_job_description(
        job_description
    )

    print("\n===== STEP 4: GAP ANALYSIS =====\n")

    gap_report = analyze_gap(
        resume_analysis,
        jd_analysis
    )

    print("\n===== STEP 5: TAILORING RESUME =====\n")

    tailored_resume = tailor_resume(
        resume_analysis,
        jd_analysis,
        gap_report
    )

    print("\n===== STEP 6: GENERATING COVER LETTER =====\n")

    cover_letter = generate_cover_letter(
        resume_analysis,
        jd_analysis,
        gap_report
    )

    print("\n===== STEP 7: GENERATING INTERVIEW QUESTIONS =====\n")

    interview_questions = generate_interview_questions(
        resume_analysis,
        jd_analysis,
        gap_report
    )

    print("\n===== STEP 8: EVALUATING JOB FIT =====\n")

    job_fit = evaluate_job_fit(
        resume_analysis,
        jd_analysis,
        gap_report
    )

    total_time = round(
        time.time() - start_time,
        2
    )

    print(
        f"\nWorkflow Completed in {total_time} seconds\n"
    )

    return {

        "resume_analysis": resume_analysis,

        "jd_analysis": jd_analysis,

        "gap_report": gap_report,

        "tailored_resume": tailored_resume,

        "cover_letter": cover_letter,

        "interview_questions": interview_questions,

        "job_fit": job_fit,

        "processing_time": total_time

    }