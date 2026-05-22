# Configuration Guide

This document explains how the Hermes Configuration Dashboard interacts with your existing Hermes setup.

## Integration Points

The dashboard integrates with your current Hermes configuration without requiring any changes to your existing setup. It reads and writes to the same `config.yaml` file that Hermes uses internally.

### Default Configuration Location

| OS | Path |
|----|------|
| Linux/Mac | `~/.hermes/config.yaml` |
| Windows | `%APPDATA%\hermes\config.yaml` |

## What Can Be Edited

### ✅ Safe to Edit (Dashboard Supported)

#### Model Settings
```yaml
model:
  provider: lmstudio          # or openrouter, anthropic, etc.
  model: qwen3.5-9b           # specific model name
  temperature: 0.7            # creativity vs precision (0.0 - 2.0)
  max_tokens: 4096            # response length limit
```

#### Gateway Settings
```yaml
gateway:
  host: localhost             # or your gateway URL
  port: 8000                 # API port number
  timeout: 30                # request timeout in seconds
  retry_attempts: 3          # how many times to retry on failure
```

#### Toolsets (Future)
```yaml
enabled_toolsets:
  - web
  - terminal
  - file
  - browser
```

### ⚠️ Not Yet Supported

The following settings are **NOT** editable through the dashboard yet and should be managed directly in `config.yaml`:

- API tokens and authentication keys
- Custom skill configurations
- Advanced logging settings
- Experimental features flags
- Database connections

## Backup Strategy

Before making any changes, the dashboard automatically:

1. Creates a timestamped backup: `.hermes/config.yaml.backup.<timestamp>`
2. Validates the new configuration syntax
3. Shows you a preview of all changes
4. Asks for confirmation before writing

**Manual Backup Command:**
```bash
cp ~/.hermes/config.yaml ~/.hermes/config.yaml.backup.manual
```

## Validation Rules

The dashboard validates inputs against these rules:

### Model Settings
- `provider`: Must be one of known providers (lmstudio, openrouter, anthropic)
- `model`: Non-empty string
- `temperature`: Float between 0.0 and 2.0
- `max_tokens`: Integer between 100 and 32768

### Gateway Settings
- `host`: Valid hostname or IP address (localhost, 127.0.0.1, etc.)
- `port`: Integer between 1 and 65535
- `timeout`: Positive integer (seconds)
- `retry_attempts`: Non-negative integer

## Dry-Run Mode

Test changes without applying them:
```bash
hermes config edit --dry-run
```

This shows you exactly what would change without modifying any files.

## Rollback Procedure

If something goes wrong, restore from backup:

1. Find the latest backup: `ls ~/.hermes/config.yaml.backup.*`
2. Restore manually or use dashboard:
   ```bash
   cp ~/.hermes/config.yaml.backup.<timestamp> ~/.hermes/config.yaml
   ```
3. Restart Hermes to apply changes

## Testing Your Changes

After editing via the dashboard, verify your setup works:

```bash
# Check config is valid YAML
python -c "import yaml; yaml.safe_load(open('~/.hermes/config.yaml'))"

# Test Hermes connection
hermes --version

# Run a simple test prompt
echo "test" | hermes chat
```

## Troubleshooting

### Config Not Saving
- Check file permissions on `~/.hermes/` directory
- Ensure no other process has the config file locked
- Verify backup creation is working

### Changes Not Taking Effect
- Restart Hermes after saving changes
- Clear any cached configuration if applicable
- Check that you're editing the correct config file path

### Validation Errors
- Review the error message in the dashboard UI
- Compare your input against the validation rules above
- Use dry-run mode to preview errors before applying

## Advanced: Custom Configuration Paths

If you've moved your Hermes config to a custom location, update the environment variable:

```bash
export HERMES_CONFIG_PATH=/custom/path/to/config.yaml
```

The dashboard will respect this environment variable when reading/writing configuration.

---

**Last Updated**: May 2026  
**Maintained by**: QuartCloud team
