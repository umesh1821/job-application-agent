
from app.job_analyzer.job_parser import analyze_job_description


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

Responsibilities:
- Develop responsive web applications.
- Build REST APIs.
- Work with MongoDB databases.
- Collaborate with frontend and backend teams.

Qualifications:
- Bachelor's degree in Computer Science or related field.

Salary: 4-6 LPA

Apply through the company careers website.
"""


if __name__ == "__main__":

    job_data = analyze_job_description(job_description)

    print(job_data.model_dump_json(indent=4))
