
from pydantic import BaseModel, Field
from typing import List


class Education(BaseModel):
    degree: str = ""
    university: str = ""
    graduation_year: str = ""


class Experience(BaseModel):
    company: str = ""
    role: str = ""
    duration: str = ""
    description: List[str] = Field(default_factory=list)


class ResumeData(BaseModel):
    name: str = ""

    skills: List[str] = Field(default_factory=list)

    education: List[Education] = Field(default_factory=list)

    experience: List[Experience] = Field(default_factory=list)

    internships: List[Experience] = Field(default_factory=list)

    projects: List[str] = Field(default_factory=list)
