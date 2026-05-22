"""Tests for Flask API endpoints - TDD approach."""
import pytest


class TestFlaskAPI:
    """Test suite for Flask application endpoints."""

    def test_api_returns_model_settings(self, app):
        """Test that GET /api/model returns model configuration."""
        # Act & Assert
        with app.test_client() as client:
            response = client.get("/api/model")
            assert response.status_code == 200
            data = response.get_json()
            assert "success" in data
            assert "data" in data

    def test_api_returns_gateway_settings(self, app):
        """Test that GET /api/gateway returns gateway configuration."""
        # Act & Assert
        with app.test_client() as client:
            response = client.get("/api/gateway")
            assert response.status_code == 200
            data = response.get_json()
            assert "success" in data
            assert "data" in data

    def test_api_returns_404_for_unknown_endpoint(self, app):
        """Test that unknown endpoints return 404."""
        # Act & Assert
        with app.test_client() as client:
            response = client.get("/api/unknown")
            assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
