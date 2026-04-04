def test_get_activities_returns_full_activity_list_and_cache_header(client):
    # Arrange
    expected_activity_names = {
        "Chess Club",
        "Programming Class",
        "Gym Class",
        "Soccer Team",
        "Basketball Club",
        "Art Club",
        "Drama Club",
        "Debate Team",
        "Science Club",
    }

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.headers.get("cache-control") == "no-store"

    activities = response.json()
    assert set(activities.keys()) == expected_activity_names
    assert activities["Chess Club"]["schedule"] == "Fridays, 3:30 PM - 5:00 PM"
    assert activities["Chess Club"]["participants"] == [
        "michael@mergington.edu",
        "daniel@mergington.edu",
    ]
