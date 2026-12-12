
from app.job_search.job_sources import search_jobs


if __name__ == "__main__":

    print("Searching for MERN Stack Developer jobs...")

    jobs = search_jobs(
        job_title="MERN Stack Developer",
        location="Remote India"
    )

    print(f"\nTotal jobs found: {len(jobs)}")

    for job in jobs[:5]:

        print("\n----------------------------")
        print("Company:", job["company"])
        print("Title:", job["job_title"])
        print("Location:", job["location"])
        print("Salary:", job["salary"])
        print("Source:", job["source"])
        print("Apply URL:", job["url"])
