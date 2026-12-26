import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
import main

client = TestClient(main.app)


def test_plan_endpoint_success(monkeypatch):
    # Fake Gemini's response so the test doesn't call the real API.
    def mock_generate_ui_specification(
        user_description,
        er_model,
        previous_specification=None,
    ):
        return {
            "name": "Student Management",
            "layout": "sidebar",
            "pages": [
                {
                    "name": "Students",
                    "entity": "Student",
                    "route": "/students",
                    "view": "crud",
                    "components": [
                        {
                            "type": "table",
                            "entity": "Student",
                            "features": ["search", "edit", "delete"],
                        }
                    ],
                }
            ],
        }

    monkeypatch.setattr(
        main,
        "generate_ui_specification",
        mock_generate_ui_specification,
    )

    response = client.post(
        "/plan",
        json={
            "user_description": "Create a student management system",
            "er_model": {
                "entities": ["Student"]
            },
        },
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Student Management"
    assert response.json()["layout"] == "sidebar"
    assert response.json()["pages"][0]["entity"] == "Student"


def test_plan_endpoint_missing_description():
    response = client.post(
        "/plan",
        json={
            "er_model": {
                "entities": ["Student"]
            }
        },
    )

    assert response.status_code == 422