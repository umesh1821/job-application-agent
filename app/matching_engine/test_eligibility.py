
from app.matching_engine.eligibility import (
    evaluate_location,
    evaluate_experience,
    evaluate_education
)


print("LOCATION TESTS")

print(evaluate_location("Mumbai"))
print(evaluate_location("Thane"))
print(evaluate_location("Pune"))
print(evaluate_location("Navi Mumbai"))
print(evaluate_location("Remote - India"))


print("\nEXPERIENCE TEST")

print(
    evaluate_experience(
        candidate_experience=1,
        required_experience="1-2 years"
    )
)


print("\nEDUCATION TEST")

print(
    evaluate_education(
        candidate_degree="B.Tech",
        required_qualification="Bachelor's degree in Computer Science"
    )
)
