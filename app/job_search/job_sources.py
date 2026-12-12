
import json
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import URLError, HTTPError


API_URL = "https://remotive.com/api/remote-jobs"


def search_jobs(job_title: str, location: str) -> list:

    params = {
        "search": job_title,
        "category": "software-dev",
        "limit": 50
    }

    url = f"{API_URL}?{urlencode(params)}"

    request = Request(
        url,
        headers={"User-Agent": "JobApplicationAgent/1.0"}
    )

    try:
        with urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

    except (HTTPError, URLError, TimeoutError) as error:
        print(f"Job search API error: {error}")
        return []

    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        print(f"Invalid API response: {error}")
        return []

    jobs = []

    for job in data.get("jobs", []):

        # Verify software development category
        category = (job.get("category") or "").lower()

        if "software" not in category:
            continue

        candidate_location = (
            job.get("candidate_required_location") or ""
        ).lower()

        # Accept India or worldwide remote opportunities
        if not any(
            allowed in candidate_location
            for allowed in ["india", "worldwide", "anywhere", "global"]
        ):
            continue

        jobs.append({
            "job_id": job.get("id"),
            "company": job.get("company_name", ""),
            "job_title": job.get("title", ""),
            "location": job.get("candidate_required_location", ""),
            "description": job.get("description", ""),
            "employment_type": job.get("job_type", ""),
            "salary": job.get("salary", ""),
            "posted_date": job.get("publication_date", ""),
            "url": job.get("url", ""),
            "source": "Remotive",
            "is_remote": True
        })

    return jobs
