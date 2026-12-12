
from pydantic import BaseModel, Field
from typing import List


class JobRequirements(BaseModel):
    required_skills: List[str] = Field(default_factory=list)
    preferred_skills: List[str] = Field(default_factory=list)


class JobData(BaseModel):
    company: str = ""
    job_title: str = ""
    experience_required: str = ""
    location: str = ""
    employment_type: str = ""
    salary: str = ""

    requirements: JobRequirements = Field(
        default_factory=JobRequirements
    )

    responsibilities: List[str] = Field(default_factory=list)
    qualifications: List[str] = Field(default_factory=list)
    application_method: str = ""
