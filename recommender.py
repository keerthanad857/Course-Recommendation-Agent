import os
from groq import Groq
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def recommend_courses(student):
    prompt = f"""
Student Background: {student['background']}
Current Skills: {', '.join(student['skills'])}
Career Goal: {student['goal']}

Recommend the best learning path with reasons.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content