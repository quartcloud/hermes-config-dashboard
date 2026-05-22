"""Tests for Flask API endpoints - TDD approach."""
import pytest


class TestFlaskAPI:
    """Test suite for Flask application endpoints."""

    def test_api_returns_model_settings(self, app):
        """Test that GET /api/model returns model configuration."""
        # Act & Assert
        response = app.get("/api/model")
        assert response.status_code == 200
        data = response.get_json()
        assert "provider" in data
        assert "model" in data

    def test_api_returns_gateway_settings(self, app):
        """Test that GET /api/gateway returns gateway configuration."""
        # Act & Assert
        response = app.get("/api/gateway")
        assert response.status_code == 200
        data = response.get_json()
        assert "host" in data
        assert "port" in data

    def test_api_returns_404_for_unknown_endpoint(self, app):
        """Test that unknown endpoints return 404."""
        # Act & Assert
        response = app.get("/api/unknown")
        assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
