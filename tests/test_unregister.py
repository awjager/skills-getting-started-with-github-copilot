def test_unregister_student_success(client):
    email = "michael@mergington.edu"
    response = client.delete(f"/activities/Chess%20Club/signup?email={email}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Removed {email} from Chess Club"

    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]
    assert email not in participants


def test_unregister_not_signed_up_returns_404(client):
    email = "nobody@mergington.edu"
    response = client.delete(f"/activities/Chess%20Club/signup?email={email}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"


def test_unregister_unknown_activity_returns_404(client):
    email = "new.student@mergington.edu"
    response = client.delete(f"/activities/Unknown%20Activity/signup?email={email}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
