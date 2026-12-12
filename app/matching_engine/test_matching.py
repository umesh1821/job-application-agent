
from app.resume_parser.parser import extract_resume_text
from app.resume_parser.resume_extractor import extract_resume_details

from app.job_analyzer.job_parser import analyze_job_description

from app.matching_engine.skill_matcher import match_skills
from app.matching_engine.compatibility import calculate_compatibility


# 1. Extract resume
pdf_path = r"E:\Github repo\job-application-agent\app\data\resumes\resume.pdf"

resume_text = extract_resume_text(pdf_path)
resume_data = extract_resume_details(resume_text)


# 2. Analyze job description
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
"""

job_data = analyze_job_description(job_description)


# 3. Match skills
match_result = match_skills(
    resume_skills=resume_data.skills,
    required_skills=job_data.requirements.required_skills,
    preferred_skills=job_data.requirements.preferred_skills
)


# 4. Calculate compatibility
score = calculate_compatibility(match_result)


# 5. Display results
print("\n========== SKILL MATCHING ==========")
print(match_result)

print("\n========== COMPATIBILITY SCORE ==========")
print(score)
