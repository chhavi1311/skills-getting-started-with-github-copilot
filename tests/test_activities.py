"""Tests for activities API endpoints using AAA pattern"""

import pytest


# GET /activities endpoint tests
class TestGetActivities:
    def test_get_activities_returns_all_activities(self, client, reset_activities):
        """Test that GET /activities returns all available activities"""
        # Arrange
        expected_activities = ["Basketball Club", "Tennis Team", "Debate Club", "Chess Club"]
        
        # Act
        response = client.get("/activities")
        data = response.json()
        
        # Assert
        assert response.status_code == 200
        assert len(data) == 4
        for activity_name in expected_activities:
            assert activity_name in data


# POST /activities/{activity_name}/signup endpoint tests
class TestSignupForActivity:
    def test_signup_for_activity_success(self, client, reset_activities):
        """Test successful signup for an activity"""
        # Arrange
        activity_name = "Basketball Club"
        email = "newstudent@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup?email={email}"
        )
        data = response.json()
        
        # Assert
        assert response.status_code == 200
        assert "Signed up" in data["message"]
        assert email in data["message"]
        assert activity_name in data["message"]
    
    def test_signup_adds_participant_to_activity(self, client, reset_activities):
        """Test that signup adds participant to participants list"""
        # Arrange
        activity_name = "Basketball Club"
        email = "newstudent@mergington.edu"
        
        # Act
        client.post(f"/activities/{activity_name}/signup?email={email}")
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert email in activities[activity_name]["participants"]
    
    def test_signup_duplicate_registration_fails(self, client, reset_activities):
        """Test that signing up twice for same activity fails"""
        # Arrange
        activity_name = "Basketball Club"
        email = "alex@mergington.edu"  # Already signed up
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup?email={email}"
        )
        data = response.json()
        
        # Assert
        assert response.status_code == 400
        assert "already signed up" in data["detail"]
    
    def test_signup_invalid_activity_returns_404(self, client, reset_activities):
        """Test that signup for non-existent activity returns 404"""
        # Arrange
        activity_name = "Nonexistent Club"
        email = "student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup?email={email}"
        )
        data = response.json()
        
        # Assert
        assert response.status_code == 404
        assert "Activity not found" in data["detail"]


# DELETE /activities/{activity_name}/unregister endpoint tests
class TestUnregisterFromActivity:
    def test_unregister_from_activity_success(self, client, reset_activities):
        """Test successful unregistration from an activity"""
        # Arrange
        activity_name = "Basketball Club"
        email = "alex@mergington.edu"  # Already signed up
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/unregister?email={email}"
        )
        data = response.json()
        
        # Assert
        assert response.status_code == 200
        assert "Unregistered" in data["message"]
        assert email in data["message"]
    
    def test_unregister_removes_participant_from_activity(self, client, reset_activities):
        """Test that unregister removes participant from participants list"""
        # Arrange
        activity_name = "Basketball Club"
        email = "alex@mergington.edu"
        
        # Act
        client.delete(f"/activities/{activity_name}/unregister?email={email}")
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert email not in activities[activity_name]["participants"]
    
    def test_unregister_not_registered_fails(self, client, reset_activities):
        """Test that unregistering a non-registered student fails"""
        # Arrange
        activity_name = "Basketball Club"
        email = "notregistered@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/unregister?email={email}"
        )
        data = response.json()
        
        # Assert
        assert response.status_code == 400
        assert "not signed up" in data["detail"]
    
    def test_unregister_invalid_activity_returns_404(self, client, reset_activities):
        """Test that unregister for non-existent activity returns 404"""
        # Arrange
        activity_name = "Nonexistent Club"
        email = "student@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/unregister?email={email}"
        )
        data = response.json()
        
        # Assert
        assert response.status_code == 404
        assert "Activity not found" in data["detail"]
