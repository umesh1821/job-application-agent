
def rank_jobs(job_reports: list) -> list:

    ranked_jobs = []

    for report in job_reports:

        # Extract eligibility statuses
        location_status = report["location_evaluation"]["status"]

        experience_status = report["experience_evaluation"]["eligibility"]["status"]

        education_status = report["education_evaluation"]["status"]

        statuses = [
            location_status,
            experience_status,
            education_status
        ]

        # Classify each job
        if all(status == "Eligible" for status in statuses):
            eligibility_category = "Eligible"

        elif any(
            status in ["Experience gap", "Outside preferred locations",
                       "Needs manual review"]
            for status in statuses
        ):
            eligibility_category = "Not eligible"

        else:
            eligibility_category = "Needs review"

        # Add category to report
        report["eligibility_category"] = eligibility_category

        ranked_jobs.append(report)

    # Ranking priority:
    # 1. Eligible
    # 2. Needs review
    # 3. Not eligible
    # Higher compatibility score comes first within each category

    category_priority = {
        "Eligible": 3,
        "Needs review": 2,
        "Not eligible": 1
    }

    ranked_jobs.sort(
        key=lambda job: (
            category_priority[job["eligibility_category"]],
            job["compatibility"]["overall_compatibility"]
        ),
        reverse=True
    )

    # Assign ranks
    for index, job in enumerate(ranked_jobs, start=1):
        job["rank"] = index

    return ranked_jobs
