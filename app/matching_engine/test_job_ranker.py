
from app.matching_engine.job_ranker import rank_jobs


# Sample job evaluation reports
job_reports = [
    {
        "company": "ABC Technologies",
        "job_title": "MERN Developer",
        "compatibility": {"overall_compatibility": 93.33},
        "location_evaluation": {"status": "Eligible"},
        "experience_evaluation": {
            "eligibility": {"status": "Eligible"}
        },
        "education_evaluation": {"status": "Eligible"}
    },
    {
        "company": "XYZ Solutions",
        "job_title": "React Developer",
        "compatibility": {"overall_compatibility": 98.0},
        "location_evaluation": {"status": "Eligible"},
        "experience_evaluation": {
            "eligibility": {"status": "Experience gap"}
        },
        "education_evaluation": {"status": "Eligible"}
    },
    {
        "company": "Tech India",
        "job_title": "Node.js Developer",
        "compatibility": {"overall_compatibility": 85.0},
        "location_evaluation": {"status": "Eligible"},
        "experience_evaluation": {
            "eligibility": {"status": "Eligible"}
        },
        "education_evaluation": {"status": "Eligible"}
    },
    {
    "company": "Python Technologies",
    "job_title": "Python Developer",
    "compatibility": {"overall_compatibility": 90.0},
    "location_evaluation": {"status": "Eligible"},
    "experience_evaluation": {
        "eligibility": {"status": "Unknown"}
    },
    "education_evaluation": {"status": "Eligible"}
},
{
    "company": "Backend Solutions",
    "job_title": "Backend Developer",
    "compatibility": {"overall_compatibility": 95.0},
    "location_evaluation": {
        "status": "Outside preferred locations"
    },
    "experience_evaluation": {
        "eligibility": {"status": "Eligible"}
    },
    "education_evaluation": {"status": "Eligible"}
}
]


# Rank jobs
ranked_jobs = rank_jobs(job_reports)


# Display results
print("\n========== JOB RANKING RESULTS ==========\n")

for job in ranked_jobs:
    print(f"Rank: {job['rank']}")
    print(f"Company: {job['company']}")
    print(f"Job Title: {job['job_title']}")
    print(
        f"Compatibility: "
        f"{job['compatibility']['overall_compatibility']}%"
    )
    print(f"Eligibility Category: {job['eligibility_category']}")
    print("-" * 40)
