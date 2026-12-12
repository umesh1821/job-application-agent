
from typing import List
import re


# Common skill aliases
SKILL_ALIASES = {
    "react": "react.js",
    "reactjs": "react.js",
    "node": "node.js",
    "nodejs": "node.js",
    "express": "express.js",
    "expressjs": "express.js",
    "mongo": "mongodb",
    "mongo db": "mongodb",
    "postgres": "postgresql",
    "js": "javascript",
    "ts": "typescript",
    "aws cloud": "aws"
}


def normalize_skill(skill: str) -> str:

    # Convert to lowercase and remove extra spaces
    skill = skill.lower().strip()
    skill = re.sub(r"\s+", " ", skill)

    # Resolve aliases
    return SKILL_ALIASES.get(skill, skill)


def match_skills(
    resume_skills: List[str],
    required_skills: List[str],
    preferred_skills: List[str]
) -> dict:

    resume_set = {
        normalize_skill(skill)
        for skill in resume_skills
    }

    required_set = {
        normalize_skill(skill)
        for skill in required_skills
    }

    preferred_set = {
        normalize_skill(skill)
        for skill in preferred_skills
    }

    matched_required = resume_set.intersection(required_set)
    missing_required = required_set.difference(resume_set)

    matched_preferred = resume_set.intersection(preferred_set)
    missing_preferred = preferred_set.difference(resume_set)

    return {
        "matched_required_skills": sorted(matched_required),
        "missing_required_skills": sorted(missing_required),
        "matched_preferred_skills": sorted(matched_preferred),
        "missing_preferred_skills": sorted(missing_preferred)
    }
