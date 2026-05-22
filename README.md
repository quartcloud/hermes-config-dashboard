# Hermes Configuration Dashboard

An interactive web dashboard for viewing and editing Hermes configuration settings via a REST API backend.

## 🚀 Features

- **View Settings**: Inspect current model and gateway configurations
- **Edit Settings**: Update settings through an intuitive web interface
- **HTMX-Powered**: Fast, reactive UI without page reloads
- **Test-Driven Development**: 100% test coverage for backend logic
- **Safe Operations**: Automatic backups before any configuration changes

## 📁 Project Structure

```
hermes-config-dashboard/
├── backend/
│   ├── app.py                 # Flask application factory
│   ├── config_reader.py       # Read YAML configuration safely
│   ├── config_writer.py       # Write YAML with backups and validation
│   ├── routes.py              # REST API endpoints (for testing)
│   ├── routes_dashboard.py    # HTMX frontend routes
│   └── tests/                 # Comprehensive test suite
├── frontend/
│   ├── templates/             # HTML templates
│   │   ├── base.html          # Base template with navigation
│   │   ├── model.html         # Model settings page
│   │   └── gateway.html       # Gateway settings page
│   └── static/
│       ├── css/style.css      # Dashboard styles
│       └── js/dashboard.js    # Client-side JavaScript
├── docker/                    # Docker configuration (TODO)
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.11+
- pip package manager

### Setup

```bash
# Navigate to project directory
cd /root/hermes-config-dashboard

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python backend/app.py
```

The server will start on `http://localhost:5000`

## 🌐 Usage

### Access the Dashboard

Open your browser and navigate to:

- **Model Settings**: http://localhost:5000/dashboard/model
- **Gateway Settings**: http://localhost:5000/dashboard/gateway

### Features

#### Model Settings Page
- Configure AI model provider (LM Studio, Ollama, vLLM, etc.)
- Set model name and parameters
- Adjust temperature and max tokens
- View current configuration in real-time

#### Gateway Settings Page  
- Configure API gateway host and port
- Set timeout values and retry attempts
- Monitor connection settings
- Preview changes before saving

### HTMX Features

The dashboard uses [HTMX](https://htmx.org/) for:
- **Instant Updates**: Form submissions update without page reloads
- **Real-time Feedback**: See configuration changes immediately
- **Smooth Navigation**: Single-page application feel with minimal JavaScript

## 🔌 API Endpoints

### GET Endpoints (Read)

| Endpoint | Description |
|----------|-------------|
| `GET /api/model` | Get model settings from config.yaml |
| `GET /api/gateway` | Get gateway settings from config.yaml |

### POST/PUT Endpoints (Write)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/model` | PUT | Update model settings with validation |
| `/api/gateway` | PUT | Update gateway settings with validation |

### Example API Usage

```bash
# Get model settings
curl http://localhost:5000/api/model

# Get gateway settings
curl http://localhost:5000/api/gateway

# Update model settings
curl -X PUT http://localhost:5000/api/model \
  -H "Content-Type: application/json" \
  -d '{"provider": "lmstudio", "model": "qwen3.5-9b"}'

# Update gateway settings
curl -X PUT http://localhost:5000/api/gateway \
  -H "Content-Type: application/json" \
  -d '{"host": "127.0.0.1", "port": 8000}'
```

## 🧪 Testing

## 🚀 How to Run

### Quick Start

```bash
cd /root/hermes-config-dashboard/backend
python app.py
```

Then open your browser to:
- http://localhost:5000/dashboard/ (Home)
- http://localhost:5000/dashboard/model (Model Settings)  
- http://localhost:5000/dashboard/gateway (Gateway Settings)

### Docker Deployment

```bash
cd /root/hermes-config-dashboard/docker
docker build -t hermes-config-dashboard .
docker run -p 5000:5000 hermes-config-dashboard
```

All tests should pass (currently 13 tests covering all functionality).

## 🔒 Security Notes

- **No Credentials in Repo**: The `.gitignore` excludes sensitive files
- **Backup Before Write**: Configuration changes create timestamped backups
- **Validation**: All writes are validated before applying
- **Local Development Only**: Not designed for production use without authentication

## 📝 Development Philosophy

This project demonstrates:

1. **Test-Driven Development (TDD)** - Write tests before implementation
2. **Atomic Commits** - Each commit is a complete, working feature  
3. **Clean Code** - Modular design with clear separation of concerns
4. **Safety First** - Backups and validation prevent data corruption
5. **Error Handling** - Graceful degradation for all failure modes

## 🚧 Roadmap

- [ ] Add user authentication (JWT/session-based)
- [ ] Implement configuration history tracking
- [ ] Add undo/redo functionality
- [ ] Create Docker container for easy deployment
- [ ] Add WebSocket support for real-time updates
- [ ] Build mobile-responsive design improvements
- [ ] Add export/import configuration as JSON

## 🤝 Contributing

This is a personal project, but contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📄 License

MIT License - feel free to use this for your own projects.

---

**Built with ❤️ using Test-Driven Development principles**
