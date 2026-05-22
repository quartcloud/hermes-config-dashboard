# Project Roadmap: Hermes Configuration Dashboard

## Current Status: Planning Phase ✅

**Created**: May 22, 2026  
**Repository**: https://github.com/quartcloud/hermes-config-dashboard

---

## 🎯 Vision

Build an interactive web dashboard that allows users to safely view and edit their Hermes Agent configuration settings without directly manipulating YAML files. The dashboard will be accessible via local network and VPN for remote access from mobile devices or laptops.

---

## 📋 Milestones

### Phase 1: MVP (Week 1-2)
**Goal**: Basic functionality to view and edit core settings

#### Model Settings Editor
- [ ] Display current model provider, name, temperature, max_tokens
- [ ] Form-based input for editing each field
- [ ] Real-time validation of inputs
- [ ] Save changes with automatic backup creation
- [ ] Dry-run preview before applying changes

#### Gateway Settings Editor  
- [ ] Display current gateway host, port, timeout, retry_attempts
- [ ] Form-based input for editing each field
- [ ] Input validation (port range, valid hostname/IP)
- [ ] Save changes with automatic backup creation
- [ ] Dry-run preview before applying changes

#### Core Features
- [ ] Configuration file reading/writing
- [ ] Backup management (.backup.<timestamp> files)
- [ ] Error handling and user-friendly error messages
- [ ] Basic responsive web UI (mobile-friendly)

**Deliverable**: Working MVP that can view/edit model & gateway settings with validation and backups.

---

### Phase 2: Enhanced UX (Week 3-4)
**Goal**: Better organization and additional features

#### Navigation & Organization
- [ ] Category-based navigation (Models, Gateway, Tools, Skills)
- [ ] Tabbed interface for different configuration sections
- [ ] Quick access to most-used settings
- [ ] Search/filter functionality

#### Additional Features
- [ ] Import/Export configuration as JSON backup
- [ ] Change history with undo/redo capability
- [ ] Preset configurations (Developer, Casual, Minimal)
- [ ] Side-by-side comparison (current vs proposed changes)

**Deliverable**: Polished user experience with organization and convenience features.

---

### Phase 3: Advanced Features (Month 2+)
**Goal**: Power user features and integrations

#### Toolsets & Skills Management
- [ ] Enable/disable toolsets via UI
- [ ] View available tools and their descriptions
- [ ] Skill management interface
- [ ] Batch enable/disable operations

#### Monitoring & Diagnostics
- [ ] Configuration health check
- [ ] Warning indicators for deprecated settings
- [ ] Connection status to gateway
- [ ] Model availability checker

#### Collaboration Features
- [ ] Share configuration presets (encrypted)
- [ ] Team configuration templates
- [ ] Audit log of configuration changes

**Deliverable**: Full-featured dashboard suitable for power users and teams.

---

## 🛠️ Technical Decisions Made

### Architecture
- **Web Application**: Chosen over CLI for accessibility and remote access
- **Local Network Deployment**: Primary use case, VPN for remote access
- **Python Backend**: Leverages existing Hermes ecosystem
- **React/Vanilla JS Frontend**: Decision pending based on complexity needs

### Security Approach
- ✅ Local-first design (no cloud uploads)
- ✅ No token/key exposure in UI
- ✅ Input validation before writes
- ✅ Automatic backup creation
- ❌ Never stores sensitive data on servers

### Integration Strategy
- Integrates with existing `~/.hermes/config.yaml`
- No changes required to current Hermes setup
- Respects environment variables for custom paths
- Backup-first approach prevents accidental breaks

---

## 📊 Progress Tracking

| Phase | Status | Target Completion | Notes |
|-------|--------|------------------|-------|
| Planning | ✅ Complete | May 22, 2026 | Repo created, docs written |
| MVP - Model Settings | ⏳ Not Started | Week 1-2 | Priority #1 |
| MVP - Gateway Settings | ⏳ Not Started | Week 1-2 | Priority #1 |
| MVP - Core Features | ⏳ Not Started | Week 1-2 | Backups, validation |
| Enhanced UX | ⏳ Not Started | Week 3-4 | Navigation, presets |
| Advanced Features | ⏳ Not Started | Month 2+ | Toolsets, monitoring |

---

## 🚀 Next Steps

### Immediate (This Week)
1. ✅ Repository created on GitHub
2. ✅ Documentation written (README, SECURITY, CONFIGURATION)
3. ⏳ Choose tech stack for frontend/backend
4. ⏳ Set up development environment
5. ⏳ Create basic project structure

### Short Term (Next 2 Weeks)
1. Implement model settings viewer/editor
2. Implement gateway settings viewer/editor  
3. Add backup creation functionality
4. Test with real Hermes configuration
5. Deploy to local network for testing

---

## 📝 Notes & Decisions

### Decision: Web App over CLI
**Rationale**: User wants easy access from phone/laptop via VPN. Web app is more accessible and flexible than CLI menus.

### Decision: Integrate with Existing Config
**Rationale**: Don't risk breaking Hermes connections by reorganizing configs. Read/write to existing `config.yaml` safely.

### Decision: Focus on Model & Gateway First
**Rationale**: These are the most critical settings for users. Build confidence with core features before expanding scope.

---

## 🔗 Related Resources

- [Hermes Agent Documentation](https://hermes-agent.nousresearch.com/)
- [Project Repository](https://github.com/quartcloud/hermes-config-dashboard)
- [Security Policy](./docs/SECURITY.md)
- [Configuration Guide](./docs/CONFIGURATION.md)

---

**Last Updated**: May 22, 2026  
**Maintained by**: QuartCloud team
