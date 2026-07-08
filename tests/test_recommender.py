from unittest.mock import patch, MagicMock
from recommender import recommend_courses


@patch("recommender.client.chat.completions.create")
def test_recommend_courses(mock_create):
    mock_response = MagicMock()
    mock_response.choices = [
        MagicMock(
            message=MagicMock(
                content="Recommended Course"
            )
        )
    ]

    mock_create.return_value = mock_response

    student = {
        "background": "Computer Science Student",
        "skills": ["Python", "SQL"],
        "goal": "AI Engineer"
    }

    result = recommend_courses(student)

    assert result == "Recommended Course"