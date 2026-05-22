# Hermes Configuration Dashboard

An interactive web dashboard for viewing and editing [Hermes Agent](https://hermes-agent.nousresearch.com/) configuration settings.

## 🎯 Purpose

This project provides a user-friendly interface to manage your Hermes settings without directly editing YAML files. It's designed to be:

- **Safe**: Validates changes before applying
- **Accessible**: Works from any device via web browser
- **Secure**: No sensitive data exposed in the UI
- **Local-first**: Runs entirely on your machine/network

## 🚀 Features (Planned)

### Phase 1 - MVP
- [ ] View current model settings (provider, model name, temperature, etc.)
- [ ] View current gateway settings (host, port, timeout, retry attempts)
- [ ] Edit settings with live preview
- [ ] Backup creation before saving changes
- [ ] Validation to catch invalid configurations

### Phase 2 - Enhanced
- [ ] Interactive category-based navigation
- [ ] Import/export configuration as JSON backup
- [ ] Change history (undo/redo functionality)
- [ ] Preset configurations for different use cases

## 🛠️ Tech Stack (Proposed)

- **Frontend**: React or vanilla HTML/CSS/JS (depending on complexity)
- **Backend**: Python Flask/FastAPI or Node.js Express
- **Security**: CORS protection, input validation, no token exposure
- **Deployment**: Docker container for easy local network hosting

## 📋 Security Considerations

This dashboard will:
- ✅ Read configuration files locally (no cloud upload)
- ✅ Never expose API tokens or keys in the UI
- ✅ Validate all inputs before writing to config
- ✅ Create backups before any modifications
- ❌ NOT store any sensitive data on servers

## 📁 Project Structure

```
hermes-config-dashboard/
├── README.md
├── docs/
│   ├── SECURITY.md
│   └── CONFIGURATION.md
├── frontend/
│   └── (web interface)
├── backend/
│   └── (API server)
└── docker/
    └── (deployment files)
```

## 🚦 Getting Started

See [docs/CONFIGURATION.md](./docs/CONFIGURATION.md) for setup instructions.

## 🔗 Resources

- [Hermes Agent Documentation](https://hermes-agent.nousresearch.com/)
- [GitHub Repository](https://github.com/quartcloud/hermes-config-dashboard)

---

**License**: MIT (or as specified by QuartCloud)  
**Maintained by**: QuartCloud team
