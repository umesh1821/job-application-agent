
from app.job_search.job_collector import collect_jobs


if __name__ == "__main__":
    print("Collecting jobs...\n")

    jobs = collect_jobs(location="Remote India")

    print(f"\nTotal relevant jobs found: {len(jobs)}")

    for job in jobs:
        print("\n----------------------------")
        print("Company:", job["company"])
        print("Title:", job["job_title"])
        print("Location:", job["location"])
        print("Salary:", job["salary"])
        print("Source:", job["source"])
        print("Apply URL:", job["url"])
