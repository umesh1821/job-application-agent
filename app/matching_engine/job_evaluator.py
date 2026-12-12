
from app.matching_engine.skill_matcher import match_skills
from app.matching_engine.compatibility import calculate_compatibility

from app.matching_engine.eligibility import (
    evaluate_location,
    evaluate_experience,
    evaluate_education,
    extract_years
)


def evaluate_job(resume_data, job_data):

    # 1. Extract resume skills
    resume_skills = resume_data.skills

    # 2. Extract job skills
    required_skills = job_data.requirements.required_skills
    preferred_skills = job_data.requirements.preferred_skills

    # 3. Match skills
    skill_result = match_skills(
        resume_skills=resume_skills,
        required_skills=required_skills,
        preferred_skills=preferred_skills
    )

    # 4. Calculate compatibility
    compatibility = calculate_compatibility(skill_result)

    # 5. Evaluate professional experience
    resume_experience = resume_data.experience
    required_experience = job_data.experience_required

    experience_years = [
        extract_years(exp.duration)
        for exp in resume_experience
        if extract_years(exp.duration) is not None
    ]

    candidate_years = max(experience_years) if experience_years else None

    if candidate_years is not None:
        experience_evaluation = evaluate_experience(
            candidate_experience=candidate_years,
            required_experience=required_experience
        )
    else:
        experience_evaluation = {
            "status": "Unknown",
            "candidate_years": None,
            "required_years": None
        }

    # 6. Evaluate job location
    location_evaluation = evaluate_location(job_data.location)

    # 7. Evaluate education
    candidate_degree = (
        resume_data.education[0].degree
        if resume_data.education
        else ""
    )

    required_qualification = " ".join(job_data.qualifications)

    education_evaluation = evaluate_education(
        candidate_degree=candidate_degree,
        required_qualification=required_qualification
    )

    # 8. Build evaluation report
    report = {
        "company": job_data.company,
        "job_title": job_data.job_title,
        "location": job_data.location,

        "skill_matching": skill_result,

        "compatibility": compatibility,

        "experience_evaluation": {
            "candidate_experience": [
                {
                    "company": exp.company,
                    "role": exp.role,
                    "duration": exp.duration
                }
                for exp in resume_experience
            ],
            "required_experience": required_experience,
            "eligibility": experience_evaluation
        },

        "location_evaluation": location_evaluation,

        "education_evaluation": education_evaluation,

        "application_recommendation": (
            "Consider applying based on the available evaluation. "
            "Review any missing skills and eligibility requirements."
        )
    }

    return report
