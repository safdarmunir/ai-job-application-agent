# 💼 AI Job Application Agent

An AI-powered job application assistant that analyzes resumes, evaluates job descriptions, identifies skill gaps, generates tailored resumes, creates cover letters, and prepares interview questions using Large Language Models (LLMs).

---

## 🚀 Features

### 📄 Resume Analysis

* Extracts and analyzes resume content from PDF files.
* Identifies technical skills, experience, strengths, and qualifications.

### 📋 Job Description Analysis

* Analyzes job requirements and key qualifications.
* Extracts required skills and competencies.

### 🎯 ATS Match Score

* Calculates a resume-job match score.
* Provides hiring-fit assessment.

### 🔍 Gap Analysis

* Identifies missing skills and qualifications.
* Highlights strengths and weaknesses relative to the job.

### 🚀 Job Fit Recommendation

* Recommends:

  * Apply
  * Maybe Apply
  * Not Recommended
* Estimates interview chances.

### ✍️ Resume Tailoring

* Generates a customized resume aligned with the target role.

### 📨 Cover Letter Generation

* Creates personalized cover letters based on the resume and job description.

### 🎤 Interview Preparation

* Generates likely interview questions.
* Helps candidates prepare for technical and behavioral interviews.

### 📂 Export Options

* TXT Export
* DOCX Export

---

## 🏗️ Project Architecture

```text
Resume PDF
      ↓
Resume Parser
      ↓
Resume Analyzer
      ↓
Job Description Analyzer
      ↓
Gap Analysis Agent
      ↓
Job Fit Agent
      ↓
Resume Tailor Agent
      ↓
Cover Letter Agent
      ↓
Interview Question Agent
```

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Ollama
* Qwen
* PyPDF
* python-docx
* Regular Expressions
* Local LLM Inference

---

## 📁 Project Structure

```text
ai-job-application-agent/
│
├── app.py
├── workflow.py
├── llm.py
│
├── resume_parser.py
├── resume_analyzer.py
├── jd_analyzer.py
├── gap_analyzer.py
├── resume_tailor.py
├── cover_letter.py
├── interview_agent.py
├── job_fit_agent.py
├── docx_exporter.py
│
├── resumes/
├── outputs/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-job-application-agent.git

cd ai-job-application-agent
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Install Ollama

Download and install Ollama:

https://ollama.com

Pull the Qwen model:

```bash
ollama pull qwen3:4b
```

Start Ollama:

```bash
ollama serve
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

Add screenshots here:

### Home Page

![Home](screenshots/home.png)

### Resume Upload

![Upload](screenshots/upload.png)

### Match Score

![Match Score](screenshots/match_score.png)

### Job Fit Recommendation

![Job Fit](screenshots/job_fit.png)

---

## 🎯 Example Output

* ATS Match Score
* Skill Gap Analysis
* Job Fit Recommendation
* Tailored Resume
* Cover Letter
* Interview Questions

---

## 🔮 Future Improvements

* LinkedIn Job URL Analysis
* Resume Screening System
* Cloud Deployment
* Multi-Model Support
* RAG-based Resume Knowledge Base
* Candidate Ranking System

---

## 👨‍💻 Author

Safdar Munir

AI Engineer | Python Developer | Generative AI Enthusiast

GitHub: https://github.com/safdarmunir
