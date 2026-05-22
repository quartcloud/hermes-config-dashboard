"""API routes for Hermes Configuration Dashboard."""
from flask import Blueprint, jsonify, request
import os


# Initialize blueprint
api_bp = Blueprint("api", __name__)


@api_bp.route("/model", methods=["GET"])
def get_model_settings():
    """Get current model settings from configuration.

    Returns:
        JSON object containing model configuration
    """
    config_path = os.path.expanduser("~/.hermes/config.yaml")
    
    try:
        # Import ConfigReader to read the config
        from config_reader import ConfigReader
        
        reader = ConfigReader(config_path)
        full_config = reader.read()
        
        # Return only model section
        return jsonify({
            "success": True,
            "data": {
                "provider": full_config.get("model", {}).get("provider"),
                "model": full_config.get("model", {}).get("model"),
                "temperature": full_config.get("model", {}).get("temperature"),
                "max_tokens": full_config.get("model", {}).get("max_tokens")
            }
        })
    
    except FileNotFoundError as e:
        return jsonify({
            "success": False,
            "error": f"Configuration file not found: {str(e)}"
        }), 404
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@api_bp.route("/gateway", methods=["GET"])
def get_gateway_settings():
    """Get current gateway settings from configuration.

    Returns:
        JSON object containing gateway configuration
    """
    config_path = os.path.expanduser("~/.hermes/config.yaml")
    
    try:
        # Import ConfigReader to read the config
        from config_reader import ConfigReader
        
        reader = ConfigReader(config_path)
        full_config = reader.read()
        
        # Return only gateway section
        return jsonify({
            "success": True,
            "data": {
                "host": full_config.get("gateway", {}).get("host"),
                "port": full_config.get("gateway", {}).get("port"),
                "timeout": full_config.get("gateway", {}).get("timeout"),
                "retry_attempts": full_config.get("gateway", {}).get("retry_attempts")
            }
        })
    
    except FileNotFoundError as e:
        return jsonify({
            "success": False,
            "error": f"Configuration file not found: {str(e)}"
        }), 404
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@api_bp.route("/model", methods=["PUT"])
def update_model_settings():
    """Update model settings in configuration.

    Args:
        request: HTTP request containing JSON with new settings

    Returns:
        JSON object indicating success or failure
    """
    config_path = os.path.expanduser("~/.hermes/config.yaml")
    
    # Check if request has JSON data
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Request must be JSON"
        }), 400
    
    new_settings = request.get_json()
    
    try:
        # Import ConfigWriter to write the config
        from config_writer import ConfigWriter
        
        writer = ConfigWriter(config_path)
        
        # Merge with existing config or create new one
        full_config = {
            "model": {},
            "gateway": {}
        }
        
        # Load existing config if it exists
        try:
            reader = ConfigReader(config_path)
            existing = reader.read()
            full_config["model"].update(existing.get("model", {}))
            full_config["gateway"].update(existing.get("gateway", {}))
        except FileNotFoundError:
            pass
        
        # Update model settings
        if "provider" in new_settings:
            full_config["model"]["provider"] = new_settings["provider"]
        if "model" in new_settings:
            full_config["model"]["model"] = new_settings["model"]
        if "temperature" in new_settings:
            full_config["model"]["temperature"] = new_settings["temperature"]
        if "max_tokens" in new_settings:
            full_config["model"]["max_tokens"] = new_settings["max_tokens"]
        
        # Write updated config
        writer.write(full_config)
        
        return jsonify({
            "success": True,
            "message": "Model settings updated successfully",
            "data": {
                "provider": full_config["model"].get("provider"),
                "model": full_config["model"].get("model"),
                "temperature": full_config["model"].get("temperature"),
                "max_tokens": full_config["model"].get("max_tokens")
            }
        })
    
    except ValueError as e:
        return jsonify({
            "success": False,
            "error": f"Validation error: {str(e)}"
        }), 400
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@api_bp.route("/gateway", methods=["PUT"])
def update_gateway_settings():
    """Update gateway settings in configuration.

    Args:
        request: HTTP request containing JSON with new settings

    Returns:
        JSON object indicating success or failure
    """
    config_path = os.path.expanduser("~/.hermes/config.yaml")
    
    # Check if request has JSON data
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Request must be JSON"
        }), 400
    
    new_settings = request.get_json()
    
    try:
        # Import ConfigWriter to write the config
        from config_writer import ConfigWriter
        
        writer = ConfigWriter(config_path)
        
        # Merge with existing config or create new one
        full_config = {
            "model": {},
            "gateway": {}
        }
        
        # Load existing config if it exists
        try:
            reader = ConfigReader(config_path)
            existing = reader.read()
            full_config["model"].update(existing.get("model", {}))
            full_config["gateway"].update(existing.get("gateway", {}))
        except FileNotFoundError:
            pass
        
        # Update gateway settings
        if "host" in new_settings:
            full_config["gateway"]["host"] = new_settings["host"]
        if "port" in new_settings:
            full_config["gateway"]["port"] = new_settings["port"]
        if "timeout" in new_settings:
            full_config["gateway"]["timeout"] = new_settings["timeout"]
        if "retry_attempts" in new_settings:
            full_config["gateway"]["retry_attempts"] = new_settings["retry_attempts"]
        
        # Write updated config
        writer.write(full_config)
        
        return jsonify({
            "success": True,
            "message": "Gateway settings updated successfully",
            "data": {
                "host": full_config["gateway"].get("host"),
                "port": full_config["gateway"].get("port"),
                "timeout": full_config["gateway"].get("timeout"),
                "retry_attempts": full_config["gateway"].get("retry_attempts")
            }
        })
    
    except ValueError as e:
        return jsonify({
            "success": False,
            "error": f"Validation error: {str(e)}"
        }), 400
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500
