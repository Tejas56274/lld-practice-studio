from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_problems():
    response = client.get("/api/problems")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2
    assert data[0]["title"] == "Design a Parking Lot"


def test_submit_solution_and_history():
    # Submit a solution for problem 1
    payload = {
        "problem_id": 1,
        "code": "class ParkingLot:\n    def __init__(self, levels):\n        pass"
    }
    submit_resp = client.post("/api/submit", json=payload)
    assert submit_resp.status_code == 200
    submit_data = submit_resp.json()
    assert submit_data["status"] == "COMPLETED"
    assert "solid_score" in submit_data
    assert "feedback_notes" in submit_data

    # Verify that the attempt is recorded in the history endpoint
    history_resp = client.get("/api/attempts")
    assert history_resp.status_code == 200
    attempts = history_resp.json()
    # There should be at least one attempt and it should match the submitted one
    assert any(att["attempt_id"] == submit_data["attempt_id"] and att["problem_id"] == 1 for att in attempts)
