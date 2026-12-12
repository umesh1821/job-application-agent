
from app.job_search.job_sources import search_jobs


JOB_KEYWORDS = [
    "mern",
    "full stack",
    "full-stack",
    "react",
    "frontend",
    "front-end",
    "backend",
    "back-end",
    "node",
    "software engineer",
    "software developer",
    "python developer",
    "ai engineer",
    "machine learning"
]


def collect_jobs(location: str = "Remote India") -> list:
    print("Searching for software development jobs...")

    jobs = search_jobs(
        job_title="Software",
        location=location
    )

    filtered_jobs = []
    seen_job_ids = set()

    for job in jobs:
        job_title = job.get("job_title", "").lower()

        if any(keyword in job_title for keyword in JOB_KEYWORDS):
            job_id = job.get("job_id")

            if job_id not in seen_job_ids:
                seen_job_ids.add(job_id)
                filtered_jobs.append(job)

    return filtered_jobs
