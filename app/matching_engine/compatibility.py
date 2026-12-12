
def calculate_compatibility(match_result: dict) -> dict:

    matched_required = match_result["matched_required_skills"]
    missing_required = match_result["missing_required_skills"]

    matched_preferred = match_result["matched_preferred_skills"]
    missing_preferred = match_result["missing_preferred_skills"]

    total_required = len(matched_required) + len(missing_required)
    total_preferred = len(matched_preferred) + len(missing_preferred)

    # Required skills score
    required_score = (
        len(matched_required) / total_required * 100
        if total_required > 0 else 0
    )

    # Preferred skills score
    preferred_score = (
        len(matched_preferred) / total_preferred * 100
        if total_preferred > 0 else 0
    )

    # Weighted compatibility score
    final_score = (
        required_score * 0.8 +
        preferred_score * 0.2
    )

    return {
        "required_skills_score": round(required_score, 2),
        "preferred_skills_score": round(preferred_score, 2),
        "overall_compatibility": round(final_score, 2)
    }
