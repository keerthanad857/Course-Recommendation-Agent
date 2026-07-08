
import json
import os
from recommender import recommend_courses

with open("student_profiles.json", "r") as file:
    students = json.load(file)

os.makedirs("output", exist_ok=True)

results = []

for student in students:

    recommendation = recommend_courses(student)

    print("=" * 60)
    print(student["name"])
    print("=" * 60)
    print(recommendation)

    results.append({
        "Student": student["name"],
        "Goal": student["goal"],
        "Recommendation": recommendation
    })

with open("output/recommendations.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\nRecommendations saved successfully!")