"""Configuration writer module for safely writing Hermes config.yaml."""
import yaml
from pathlib import Path
from datetime import datetime


class ConfigWriter:
    """Writes and saves Hermes configuration files safely with backup creation."""

    def __init__(self, config_path: str):
        """Initialize with path to config file.

        Args:
            config_path: Absolute or relative path to config.yaml
        """
        self.config_path = Path(config_path)

    def write(self, config: dict) -> bool:
        """Write configuration to file after validation and backup creation.

        This method:
        1. Validates the configuration data structure
        2. Creates a timestamped backup of existing config
        3. Writes new config to file
        4. Returns True on success, raises ValueError on failure

        Args:
            config: Dictionary containing model and/or gateway settings

        Returns:
            bool: True if write was successful

        Raises:
            ValueError: If configuration data is invalid or validation fails
            FileNotFoundError: If parent directory doesn't exist
        """
        # Validate configuration structure
        self._validate_config(config)

        # Create backup of existing config if file exists
        if self.config_path.exists():
            self._create_backup()

        # Ensure parent directory exists
        self.config_path.parent.mkdir(parents=True, exist_ok=True)

        # Write new configuration to file
        with open(self.config_path, 'w') as f:
            yaml.dump(config, f, default_flow_style=False, sort_keys=True)

        return True

    def _validate_config(self, config: dict):
        """Validate configuration data structure and types.

        Args:
            config: Configuration dictionary to validate

        Raises:
            ValueError: If validation fails with descriptive message
        """
        if not isinstance(config, dict):
            raise ValueError("Configuration must be a dictionary")

        # Validate model section if present
        if "model" in config and not isinstance(config["model"], dict):
            raise ValueError("'model' section must be a dictionary")

        # Validate gateway section if present
        if "gateway" in config and not isinstance(config["gateway"], dict):
            raise ValueError("'gateway' section must be a dictionary")

        # Validate model fields if model section exists
        if "model" in config:
            model = config["model"]
            if "provider" in model and not isinstance(model["provider"], str):
                raise ValueError("'model.provider' must be a string")

    def _create_backup(self):
        """Create timestamped backup of existing configuration.

        Backup filename format: config.yaml.backup.<timestamp>
        Example: config.yaml.backup.20260522_153045
        """
        if not self.config_path.exists():
            return

        # Generate unique timestamp for backup
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"config.yaml.backup.{timestamp}"
        backup_path = self.config_path.parent / backup_filename

        # Copy existing config to backup
        import shutil
        shutil.copy2(self.config_path, backup_path)


if __name__ == "__main__":
    # Example usage
    writer = ConfigWriter("~/.hermes/config.yaml")
    
    new_config = {
        "model": {
            "provider": "lmstudio",
            "model": "qwen3.5-9b"
        },
        "gateway": {
            "host": "localhost",
            "port": 8000
        }
    }
    
    try:
        result = writer.write(new_config)
        print(f"Configuration saved successfully: {result}")
    except ValueError as e:
        print(f"Validation error: {e}")
