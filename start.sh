#!/usr/bin/env python3
"""Start the Hermes Configuration Dashboard server."""
import os
from backend.app import create_app

if __name__ == "__main__":
    app = create_app(testing=False)
    
    # Determine host and port from environment or use defaults
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    
    print(f"🚀 Starting Hermes Configuration Dashboard...")
    print(f"   📍 Server running at http://{host}:{port}")
    print(f"   🌐 Model Settings: http://{host}:{port}/dashboard/model")
    print(f"   🌐 Gateway Settings: http://{host}:{port}/dashboard/gateway")
    print(f"   🧪 API Docs: http://{host}:{port}/api/model, /api/gateway")
    print()
    
    app.run(host=host, port=port, debug=False)
