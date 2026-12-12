
import re


PREFERRED_LOCATIONS = [
    "mumbai",
    "thane",
    "navi mumbai",
    "pune"
]


def evaluate_location(job_location: str) -> dict:
    location = job_location.lower().strip()

    if not location:
        return {
            "status": "Unknown",
            "matched_location": None
        }

    if "remote" in location or "work from home" in location:
        return {
            "status": "Eligible",
            "matched_location": "Remote"
        }

    if "navi mumbai" in location:
        return {
            "status": "Eligible",
            "matched_location": "Navi Mumbai"
        }

    if "mumbai" in location:
        return {
            "status": "Eligible",
            "matched_location": "Mumbai"
        }

    if "thane" in location:
        return {
            "status": "Eligible",
            "matched_location": "Thane"
        }

    if "pune" in location:
        return {
            "status": "Eligible",
            "matched_location": "Pune"
        }

    return {
        "status": "Outside preferred locations",
        "matched_location": None
    }


def extract_years(text: str):
    if not text:
        return None

    text = text.lower()

    # Handle ranges such as 1-2 years
    range_match = re.search(
        r"(\d+(?:\.\d+)?)\s*[-–to]+\s*(\d+(?:\.\d+)?)\s*(?:years?|yrs?)",
        text
    )

    if range_match:
        return float(range_match.group(1))

    # Handle requirements such as 2+ years
    match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:\+|plus)?\s*(?:years?|yrs?)",
        text
    )

    if match:
        return float(match.group(1))

    if "fresher" in text or "entry level" in text:
        return 0.0

    return None


def evaluate_experience(
    candidate_experience: float,
    required_experience: str
) -> dict:

    required_years = extract_years(required_experience)

    if required_years is None:
        return {
            "status": "Unknown",
            "candidate_years": candidate_experience,
            "required_years": None
        }

    return {
        "status": (
            "Eligible"
            if candidate_experience >= required_years
            else "Experience gap"
        ),
        "candidate_years": candidate_experience,
        "required_years": required_years
    }


def evaluate_education(
    candidate_degree: str,
    required_qualification: str
) -> dict:

    if not required_qualification:
        return {"status": "Unknown"}

    if not candidate_degree:
        return {"status": "Unknown"}

    required = required_qualification.lower()
    candidate = candidate_degree.lower()

    if "bachelor" in required and "b.tech" in candidate:
        return {"status": "Eligible"}

    if "b.tech" in required and "b.tech" in candidate:
        return {"status": "Eligible"}

    if candidate in required or required in candidate:
        return {"status": "Potential match"}

    return {"status": "Needs manual review"}
