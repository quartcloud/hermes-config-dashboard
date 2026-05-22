"""Tests for config_reader module - TDD approach."""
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


class TestConfigReader:
    """Test suite for config_reader module."""
    
    def test_read_config_returns_dict(self, tmp_path):
        """Test that read_config returns a dictionary."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        with open(config_file, 'w') as f:
            yaml.dump(SAMPLE_CONFIG, f)
        
        from backend.config_reader import ConfigReader
        
        reader = ConfigReader(str(config_file))
        
        # Act
        result = reader.read()
        
        # Assert
        assert isinstance(result, dict)
    
    def test_read_config_returns_correct_data(self, tmp_path):
        """Test that read_config returns the correct configuration data."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        with open(config_file, 'w') as f:
            yaml.dump(SAMPLE_CONFIG, f)
        
        from backend.config_reader import ConfigReader
        
        reader = ConfigReader(str(config_file))
        
        # Act
        result = reader.read()
        
        # Assert
        assert result["model"]["provider"] == "lmstudio"
        assert result["model"]["model"] == "qwen3.5-9b"
        assert result["gateway"]["host"] == "localhost"
        assert result["gateway"]["port"] == 8000
    
    def test_read_config_handles_missing_model_section(self, tmp_path):
        """Test that read_config handles missing model section gracefully."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        with open(config_file, 'w') as f:
            yaml.dump({"gateway": {"host": "localhost"}}, f)
        
        from backend.config_reader import ConfigReader
        
        reader = ConfigReader(str(config_file))
        
        # Act & Assert - should return empty model dict instead of error
        result = reader.read()
        assert isinstance(result.get("model"), dict)
    
    def test_read_config_handles_missing_gateway_section(self, tmp_path):
        """Test that read_config handles missing gateway section gracefully."""
        # Arrange
        config_file = tmp_path / "config.yaml"
        with open(config_file, 'w') as f:
            yaml.dump({"model": {"provider": "lmstudio"}}, f)
        
        from backend.config_reader import ConfigReader
        
        reader = ConfigReader(str(config_file))
        
        # Act & Assert - should return empty gateway dict instead of error
        result = reader.read()
        assert isinstance(result.get("gateway"), dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
