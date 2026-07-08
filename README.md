
# AI Course Recommendation Agent

## Project Overview

This project is an AI-powered Course Recommendation Agent built using Python and the Groq LLM API. It recommends personalized learning paths based on a student's background, current skills, and career goals.

## Features

- Reads student profiles from JSON
- Reads a course catalogue from JSON
- Uses Groq LLM for intelligent recommendations
- Explains why each course is recommended
- Generates an estimated learning path
- Saves recommendations to `output/recommendations.json`

## Technologies Used

- Python 3.11
- Groq API
- python-dotenv
- JSON

## Project Structure

```
Course-Recommendation-Agent/
│
├── main.py
├── recommender.py
├── prompts.py
├── courses.json
├── student_profiles.json
├── output/
│   └── recommendations.json
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

## Sample Input

Student profile with:
- Background
- Current skills
- Career goal

## Output

- Personalized course recommendations
- Reasons for each recommendation
- Estimated learning path
- Results saved in `output/recommendations.json`

## Tradeoffs

- Uses a predefined course catalogue.
- Recommendations depend on the quality of the course data.
- Internet access is required to use the Groq API.

## Future Improvements

- Web interface
- PDF report generation
- Larger course catalogue
- Skill matching with embeddings