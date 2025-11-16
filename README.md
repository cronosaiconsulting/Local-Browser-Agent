# Local Browser Agent

A self-hosted, open-source browser automation service built with Playwright and FastAPI. Deploy on your own Ubuntu server for complete control over browser automation tasks.

## Features

- **Multi-Browser Support**: Chromium, Firefox, and WebKit
- **RESTful API**: Easy-to-use REST endpoints for all automation tasks
- **Screenshot Capture**: Full page or viewport screenshots
- **Data Extraction**: Extract data using CSS selectors
- **Form Automation**: Fill and submit forms programmatically
- **JavaScript Execution**: Run custom JavaScript on pages
- **Self-Hosted**: Complete control over your infrastructure
- **Docker Support**: Easy deployment with Docker and docker-compose
- **Headless Mode**: Run browsers in headless or headed mode
- **Async Architecture**: Fast, concurrent request handling

## Architecture

```
┌─────────────────┐
│   Client App    │
└────────┬────────┘
         │ HTTP/REST
         ▼
┌─────────────────┐
│   FastAPI       │
│   REST API      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Browser Agent   │
│  (Playwright)   │
└────────┬────────┘
         │
    ┌────┴────┬──────────┐
    ▼         ▼          ▼
┌────────┐ ┌────────┐ ┌────────┐
│Chromium│ │Firefox │ │WebKit  │
└────────┘ └────────┘ └────────┘
```

## Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/Local-Browser-Agent.git
cd Local-Browser-Agent

# Create environment file
cp .env.example .env

# Start the service
docker-compose up -d

# Check logs
docker-compose logs -f

# Stop the service
docker-compose down
```

The API will be available at `http://localhost:8000`

### Option 2: Local Installation

#### Prerequisites

- Ubuntu 20.04+ (or compatible Linux distribution)
- Python 3.8 or higher
- pip and venv

#### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/Local-Browser-Agent.git
cd Local-Browser-Agent

# Run the setup script
chmod +x setup.sh
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Start the server
python -m app.main
```

#### Manual Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium firefox webkit
playwright install-deps

# Copy environment file
cp .env.example .env

# Run the server
python -m app.main
```

## Configuration

Edit the `.env` file to customize settings:

```bash
# Server Configuration
HOST=0.0.0.0
PORT=8000

# Browser Settings
DEFAULT_BROWSER=chromium  # Options: chromium, firefox, webkit
HEADLESS=true

# Timeout Settings (milliseconds)
DEFAULT_TIMEOUT=30000
NAVIGATION_TIMEOUT=30000

# Security Settings
ALLOW_DOWNLOADS=false
JAVASCRIPT_ENABLED=true

# Performance Settings
MAX_CONCURRENT_SESSIONS=5
```

## API Endpoints

### Health Check

```bash
GET /health
```

Returns the service health status and version.

### Navigate to URL

```bash
POST /navigate
```

**Request Body:**
```json
{
  "url": "https://example.com",
  "wait_until": "load",
  "timeout": 30000
}
```

**Response:**
```json
{
  "success": true,
  "url": "https://example.com",
  "title": "Example Domain",
  "status_code": 200
}
```

### Take Screenshot

```bash
POST /screenshot
```

**Request Body:**
```json
{
  "url": "https://example.com",
  "full_page": false,
  "wait_until": "load",
  "viewport_width": 1920,
  "viewport_height": 1080
}
```

**Response:**
```json
{
  "success": true,
  "screenshot": "base64_encoded_image_data"
}
```

### Extract Data

```bash
POST /extract
```

**Request Body:**
```json
{
  "url": "https://example.com",
  "selectors": {
    "title": "h1",
    "description": "p"
  },
  "wait_until": "load"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "title": "Example Domain",
    "description": "This domain is for use in illustrative examples..."
  }
}
```

### Click Element

```bash
POST /click
```

**Request Body:**
```json
{
  "url": "https://example.com",
  "selector": "a.button",
  "wait_for_selector": true,
  "timeout": 30000
}
```

### Fill Form

```bash
POST /fill-form
```

**Request Body:**
```json
{
  "url": "https://example.com/form",
  "fields": {
    "#username": "user@example.com",
    "#password": "securepassword"
  },
  "submit_selector": "#submit-btn"
}
```

### Execute JavaScript

```bash
POST /execute
```

**Request Body:**
```json
{
  "url": "https://example.com",
  "script": "return document.title;",
  "timeout": 30000
}
```

**Response:**
```json
{
  "success": true,
  "result": "Example Domain"
}
```

## Usage Examples

### Python Example

```python
import requests

# Navigate to a URL
response = requests.post('http://localhost:8000/navigate', json={
    'url': 'https://example.com',
    'wait_until': 'load'
})

print(response.json())
# Output: {'success': True, 'url': 'https://example.com', 'title': 'Example Domain', ...}
```

### cURL Example

```bash
# Take a screenshot
curl -X POST http://localhost:8000/screenshot \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "full_page": true
  }'
```

### JavaScript Example

```javascript
// Extract data from a webpage
fetch('http://localhost:8000/extract', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    url: 'https://example.com',
    selectors: {
      title: 'h1',
      paragraph: 'p'
    }
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

### Run Example Scripts

The `examples/` directory contains ready-to-use Python scripts:

```bash
# Make sure the server is running first
# Then run examples:

# Simple navigation and data extraction
python examples/simple_navigation.py

# Screenshot capture
python examples/screenshot_example.py

# Form filling and clicking
python examples/form_filling_example.py
```

## API Documentation

Once the server is running, visit:

- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## System Requirements

### For Docker Deployment

- Docker 20.10+
- Docker Compose 1.29+
- 2 GB RAM minimum (4 GB recommended)
- 2 CPU cores minimum

### For Local Deployment

- Ubuntu 20.04+ or compatible Linux distribution
- Python 3.8+
- 2 GB RAM minimum (4 GB recommended)
- 2 CPU cores minimum
- Required system packages (automatically installed by Playwright):
  - libnss3
  - libatk-bridge2.0-0
  - libdrm2
  - libxkbcommon0
  - libgbm1
  - libasound2

## Security Considerations

1. **Network Security**: Run behind a reverse proxy (nginx/Apache) in production
2. **Authentication**: Add API authentication for production use
3. **Rate Limiting**: Implement rate limiting to prevent abuse
4. **Input Validation**: All inputs are validated, but review for your use case
5. **Resource Limits**: Configure appropriate memory and CPU limits
6. **HTTPS**: Use HTTPS in production environments

## Production Deployment

### Using Docker with Nginx

1. **Set up nginx as reverse proxy**:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

2. **Add authentication** (recommended):

Consider adding API key authentication or OAuth2.

3. **Configure resource limits**:

Edit `docker-compose.yml` to adjust CPU and memory limits based on your needs.

4. **Set up monitoring**:

Monitor the `/health` endpoint for service availability.

## Troubleshooting

### Browser Won't Start

If browsers fail to start in Docker:

```bash
# Ensure shared memory size is adequate
docker-compose down
# Edit docker-compose.yml and set shm_size: '2gb'
docker-compose up -d
```

### Permission Errors

```bash
# Ensure proper permissions
sudo chown -R $USER:$USER .
```

### Connection Refused

```bash
# Check if the service is running
docker-compose ps

# Check logs
docker-compose logs -f
```

### High Memory Usage

- Reduce `MAX_CONCURRENT_SESSIONS` in `.env`
- Use headless mode (`HEADLESS=true`)
- Adjust Docker memory limits in `docker-compose.yml`

## Development

### Project Structure

```
Local-Browser-Agent/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── browser_agent.py     # Playwright automation logic
│   ├── models.py            # Pydantic models
│   └── config.py            # Configuration management
├── examples/
│   ├── simple_navigation.py
│   ├── screenshot_example.py
│   └── form_filling_example.py
├── docker/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── setup.sh
├── .env.example
├── .gitignore
└── README.md
```

### Running Tests

```bash
# Install dev dependencies
pip install pytest pytest-asyncio httpx

# Run tests (when implemented)
pytest tests/
```

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Built with [Playwright](https://playwright.dev/)
- API framework: [FastAPI](https://fastapi.tiangolo.com/)
- Server: [Uvicorn](https://www.uvicorn.org/)

## Support

- **Issues**: https://github.com/yourusername/Local-Browser-Agent/issues
- **Documentation**: http://localhost:8000/docs (when running)

## Roadmap

- [ ] Session management for persistent browser contexts
- [ ] Webhook support for async operations
- [ ] Screenshot comparison tools
- [ ] PDF generation
- [ ] Network request interception
- [ ] Cookie management API
- [ ] Proxy support
- [ ] Browser extension loading
- [ ] Metrics and monitoring dashboard
- [ ] Horizontal scaling support

## Alternative Tools

This project is inspired by and can be compared to:

- **Browserless**: Commercial browser automation service
- **Selenium Grid**: Traditional browser automation grid
- **Puppeteer**: Node.js browser automation (Chrome only)
- **Playwright Server**: Official Playwright remote server

**Why Local Browser Agent?**

- ✓ Fully open-source and free
- ✓ Easy REST API (no WebSocket complexity)
- ✓ Multi-browser support (Chromium, Firefox, WebKit)
- ✓ Simple Docker deployment
- ✓ Python-based (easy to extend)
- ✓ No vendor lock-in

---

**Made with ❤️ for the open-source community**
