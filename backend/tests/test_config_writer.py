"""Tests for config_writer module - TDD approach."""
import pytest
from pathlib import Path
import yaml


# Mock config data for testing
SAMPLE_CONFIG = {
    "model": {
        "provider": "lmstudio",
        "model": "qwen3.5-9b",
        "temperature": 0.7,
        "max_tokens": 4096
    },
    "gateway": {
        "host": "localhost",
        "port": 8000,
        "timeout": 30,
        "retry_attempts": 3
    }
}


class TestConfigWriter:
    """Test suite for config_writer module."""

    def test_write_config_creates_file(self, tmp_path):
        """Test that write_config creates the file if it doesn't exist."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        
        from backend.config_writer import ConfigWriter
        
        writer = ConfigWriter(str(config_file))
        
        # Act
        result = writer.write(SAMPLE_CONFIG)
        
        # Assert
        assert result is True
        assert config_file.exists()

    def test_write_config_overwrites_existing(self, tmp_path):
        """Test that write_config overwrites existing file content."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        old_content = {"model": {"provider": "old_provider"}}
        
        with open(config_file, 'w') as f:
            yaml.dump(old_content, f)
        
        new_config = {"model": {"provider": "new_provider"}}
        
        from backend.config_writer import ConfigWriter
        
        writer = ConfigWriter(str(config_file))
        
        # Act
        result = writer.write(new_config)
        
        # Assert
        assert result is True
        with open(config_file, 'r') as f:
            new_content = yaml.safe_load(f)
        assert new_content["model"]["provider"] == "new_provider"

    def test_write_config_creates_backup(self, tmp_path):
        """Test that write_config creates a backup file before writing."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        
        with open(config_file, 'w') as f:
            yaml.dump(SAMPLE_CONFIG, f)
        
        from backend.config_writer import ConfigWriter
        
        writer = ConfigWriter(str(config_file))
        
        # Act
        result = writer.write({"model": {"provider": "new_provider"}})
        
        # Assert - backup should exist with timestamp in filename
        assert config_file.exists()
        backups = list(tmp_path.glob("config.yaml.backup.*"))
        assert len(backups) == 1

    def test_write_config_backup_contains_old_data(self, tmp_path):
        """Test that backup file contains the original configuration."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        
        old_config = {"model": {"provider": "old_provider"}, "gateway": {"host": "localhost"}}
        
        with open(config_file, 'w') as f:
            yaml.dump(old_config, f)
        
        from backend.config_writer import ConfigWriter
        
        writer = ConfigWriter(str(config_file))
        
        # Act
        result = writer.write({"model": {"provider": "new_provider"}})
        
        # Assert - backup should contain old data
        backups = list(tmp_path.glob("config.yaml.backup.*"))
        assert len(backups) == 1
        
        with open(backups[0], 'r') as f:
            backup_content = yaml.safe_load(f)
        
        assert backup_content["model"]["provider"] == "old_provider"

    def test_write_config_returns_true_on_success(self, tmp_path):
        """Test that write_config returns True on successful write."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        
        from backend.config_writer import ConfigWriter
        
        writer = ConfigWriter(str(config_file))
        
        # Act & Assert
        assert writer.write(SAMPLE_CONFIG) is True

    def test_write_config_handles_invalid_yaml(self, tmp_path):
        """Test that write_config raises error for invalid YAML."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        
        from backend.config_writer import ConfigWriter
        
        writer = ConfigWriter(str(config_file))
        
        # Act & Assert - should raise ValueError for invalid data
        with pytest.raises(ValueError):
            writer.write({"model": {"provider": 123}})  # provider should be string


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
