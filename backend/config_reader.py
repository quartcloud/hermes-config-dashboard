"""Configuration reader module for safely reading Hermes config.yaml."""
import yaml
from pathlib import Path


class ConfigReader:
    """Reads and parses Hermes configuration files safely."""

    def __init__(self, config_path: str):
        """Initialize with path to config file.

        Args:
            config_path: Absolute or relative path to config.yaml
        """
        self.config_path = Path(config_path)

    def read(self) -> dict:
        """Read and parse the configuration file.

        Returns:
            Dictionary containing parsed configuration data.
            Returns empty dicts for missing sections instead of raising errors.

        Raises:
            FileNotFoundError: If config file doesn't exist
            yaml.YAMLError: If config file contains invalid YAML
        """
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, 'r') as f:
            try:
                config = yaml.safe_load(f)
            except yaml.YAMLError as e:
                raise yaml.YAMLError(f"Invalid YAML in config file: {e}")

        # Ensure model and gateway sections exist (even if empty)
        if not isinstance(config, dict):
            return {"model": {}, "gateway": {}}

        return {
            "model": config.get("model", {}),
            "gateway": config.get("gateway", {})
        }


if __name__ == "__main__":
    # Example usage
    reader = ConfigReader("~/.hermes/config.yaml")
    try:
        config = reader.read()
        print("Model settings:", config["model"])
        print("Gateway settings:", config["gateway"])
    except FileNotFoundError as e:
        print(f"Config not found (expected if Hermes not installed): {e}")
