"""Pytest fixtures for testing."""
import pytest


@pytest.fixture
def app():
    """Create Flask test application instance."""
    from app import create_app
    
    # Create app with TESTING mode enabled
    app = create_app(testing=True)
    
    # Configure test client
    app.config["TESTING"] = True
    
    return app
