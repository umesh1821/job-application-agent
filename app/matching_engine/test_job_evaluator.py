
from app.resume_parser.parser import extract_resume_text
from app.resume_parser.resume_extractor import extract_resume_details

from app.job_analyzer.job_parser import analyze_job_description

from app.matching_engine.job_evaluator import evaluate_job


# Extract resume
pdf_path = r"E:\Github repo\job-application-agent\app\data\resumes\resume.pdf"

resume_text = extract_resume_text(pdf_path)
resume_data = extract_resume_details(resume_text)


# Sample job description
job_description = """
Company: ABC Technologies

Position: MERN Stack Developer

Location: Mumbai

Experience: 1-2 years

Employment Type: Full-time

Required Skills:
- JavaScript
- React.js
- Node.js
- Express.js
- MongoDB
- REST APIs

Preferred Skills:
- AWS
- Docker
- Git

Qualifications:
- Bachelor's degree in Computer Science.

Salary: 4-6 LPA
"""


# Analyze job
job_data = analyze_job_description(job_description)


# Evaluate job
report = evaluate_job(resume_data, job_data)


# Display report
import json

print("\n========== JOB EVALUATION REPORT ==========")
print(json.dumps(report, indent=4))
