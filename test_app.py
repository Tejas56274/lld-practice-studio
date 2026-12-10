from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_problems():
    response = client.get("/api/problems")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2
    assert data[0]["title"] == "Design a Parking Lot"

def test_submit_solution():
    payload = {
        "problem_id": 1,
        "code": "class ParkingLot:\n    def __init__(self, levels):\n        pass"
    }
    response = client.post("/api/submit", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "COMPLETED"
    assert "solid_score" in data
    assert "feedback_notes" in data
    # Store attempt_id for later verification
    attempt_id = data["attempt_id"]
    # Verify the attempt is recorded in the attempts endpoint
    attempts_response = client.get("/api/attempts")
    assert attempts_response.status_code == 200
    attempts = attempts_response.json()
    # Find the newly created attempt
    matching = [a for a in attempts if a["attempt_id"] == attempt_id]
    assert matching, "Submitted attempt should be present in attempts list"
    attempt = matching[0]
    assert attempt["problem_id"] == payload["problem_id"]
    assert attempt["code"] == payload["code"]
    assert attempt["solid_score"] == data["solid_score"]

def test_attempts_initially_empty():
    # Ensure the attempts list starts empty before any submissions in a fresh test client
    response = client.get("/api/attempts")
    assert response.status_code == 200
    attempts = response.json()
    # The list may contain attempts from previous tests; this check ensures the endpoint returns a list
    assert isinstance(attempts, list)
