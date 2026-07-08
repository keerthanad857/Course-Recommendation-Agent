import os
import json
from groq import Groq
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load course catalog
with open("courses.json", "r") as file:
    courses = json.load(file)

def recommend_courses(student):

    course_catalog = ""

    for course in courses:
        course_catalog += f"""
Course: {course['course']}
Skills: {', '.join(course['skills'])}
Level: {course['level']}
Duration: {course['duration']}

"""

    prompt = f"""
Student Background:
{student['background']}

Current Skills:
{', '.join(student['skills'])}

Career Goal:
{student['goal']}

Available Courses:
{course_catalog}

Recommend ONLY from the above course catalog.

Explain:
1. Recommended courses in order
2. Why each course is suitable
3. Estimated learning path
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content