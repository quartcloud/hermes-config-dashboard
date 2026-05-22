# Security Policy

## Overview

This dashboard is designed with security as a primary concern. It provides a user-friendly interface to manage Hermes configuration while ensuring no sensitive data is exposed or transmitted insecurely.

## What This Dashboard Does NOT Do

- ❌ **Never uploads** your configuration to any external server
- ❌ **Never stores** API tokens, keys, or credentials
- ❌ **Never transmits** sensitive data over unencrypted connections
- ❌ **Never logs** authentication tokens or private settings

## Security Architecture

### Local-First Design
All operations occur locally on your machine:
- Configuration files are read/written directly from your system path
- No external API calls for configuration management
- All validation happens client-side before any write operation

### Data Protection
- **No Token Exposure**: The dashboard only reads `config.yaml` structure, never token values
- **Input Validation**: All user inputs are validated against safe patterns before processing
- **Backup Safety**: Automatic backup creation prevents accidental data loss
- **CORS Protection**: Backend enforces strict CORS policies to prevent unauthorized access

## Configuration Access

The dashboard accesses your Hermes configuration file:
```
~/.hermes/config.yaml  (Linux/Mac)
%APPDATA%\hermes\config.yaml  (Windows)
```

**What it reads:**
- Model provider and name
- Gateway host/port settings
- Toolset configurations
- Skill enablement flags

**What it NEVER exposes:**
- API tokens or keys
- Authentication credentials
- Private deployment information
- Network secrets

## Deployment Security

### Local Network Only
The dashboard is designed to run on your local network:
- Default binding: `127.0.0.1` (localhost only)
- Optional LAN access via explicit IP configuration
- No public internet exposure by default
- VPN required for remote access (as per your requirements)

### Recommended Deployment Practices

1. **Use HTTPS** in production (self-signed cert acceptable for local use)
2. **Bind to localhost** unless explicitly configured otherwise
3. **Firewall rules**: Only allow connections from trusted networks
4. **Regular updates**: Keep dependencies current to patch vulnerabilities

## Vulnerability Reporting

If you discover a security vulnerability, please report it responsibly:
1. Create an issue in this repository
2. Describe the vulnerability and potential impact
3. Provide reproduction steps if applicable
4. We will respond within 7 days with a fix timeline

**DO NOT** create public issues for security vulnerabilities.

## Security Checklist Before Deployment

- [ ] Verify you're running on trusted network only
- [ ] Check that CORS is configured correctly
- [ ] Ensure no sensitive data appears in logs
- [ ] Test backup creation functionality
- [ ] Validate input sanitization works as expected
- [ ] Review firewall rules for the service port

## Incident Response

If a security issue is discovered:
1. Immediately stop the service if credentials might be exposed
2. Rotate any affected tokens/keys
3. Update the dashboard to patch the vulnerability
4. Notify users via GitHub release notes

---

**Last Updated**: May 2026  
**Maintained by**: QuartCloud team
