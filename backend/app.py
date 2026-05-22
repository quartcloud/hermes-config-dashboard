"""Flask application for Hermes Configuration Dashboard API."""
from flask import Flask, jsonify, request


def create_app(testing=False):
    """Create and configure Flask application.

    Args:
        testing: If True, enable test mode with debug settings disabled

    Returns:
        Configured Flask application instance
    """
    app = Flask(__name__, template_folder="../frontend/templates")
    
    # Configure for testing if enabled
    if testing:
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
    
    # Register blueprints/routes
    from routes import api_bp
    
    app.register_blueprint(api_bp, url_prefix="/api")
    
    # Register dashboard blueprint (HTMX frontend)
    from routes_dashboard import dashboard_bp
    
    app.register_blueprint(dashboard_bp, url_prefix="/dashboard")

    return app


def register_routes(app):
    """Register all API routes with the Flask application.

    Args:
        app: Flask application instance
    """
    from routes import api_bp
    
    app.register_blueprint(api_bp, url_prefix="/api")


if __name__ == "__main__":
    # Run development server
    app = create_app()
    
    print("Starting Hermes Configuration Dashboard API...")
    print("Available endpoints:")
    print("  GET  /api/model     - Get model settings")
    print("  GET  /api/gateway   - Get gateway settings")
    print("  PUT  /api/model     - Update model settings")
    print("  PUT  /api/gateway   - Update gateway settings")
    print()
    
    app.run(host="0.0.0.0", port=5000, debug=True)
