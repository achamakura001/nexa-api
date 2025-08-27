# Nexa API Microservice

A Python microservice built with FastAPI, Pydantic, SQLAlchemy, and MySQL.

## Features

- FastAPI framework for high-performance API development
- Pydantic for data validation and serialization
- SQLAlchemy for database ORM
- MySQL for data storage
- Structured logging
- Exception handling middleware
- Docker setup for easy deployment
- Testing with pytest

## Project Structure

```
nexa-api/
├── app/                   # Application package
│   ├── core/              # Core modules
│   │   ├── config.py      # Configuration settings
│   │   ├── database.py    # Database connection
│   │   ├── exceptions.py  # Exception handlers
│   │   └── logging_config.py # Logging setup
│   ├── models/            # SQLAlchemy models
│   ├── routers/           # API routes
│   │   └── health.py      # Health check endpoint
│   ├── schemas/           # Pydantic models
│   └── tests/             # Test modules
├── logs/                  # Log files
├── .env.example           # Example environment variables
├── .env.production        # Production environment variables
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## Development Setup

### Prerequisites

- Python 3.10+
- MySQL 8+
- Docker and Docker Compose (for containerized development)

### Local Development

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/nexa-api.git
   cd nexa-api
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a local MySQL database:
   ```bash
   mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS nexa_api;"
   ```

5. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env to match your local setup
   ```

6. Start the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

7. Access the API at http://localhost:8000 and the OpenAPI documentation at http://localhost:8000/docs

### Running Tests

```bash
pytest
```

## Production Deployment

### Using Docker Compose

1. Ensure you have Docker and Docker Compose installed

2. Build and run the containers:
   ```bash
   docker-compose up -d
   ```

3. The API will be available at http://localhost:8000

### Environment Configuration

For production deployments, you'll need to configure the following environment variables:

- `DATABASE_URL`: Connection string for the MySQL database
- `LOG_LEVEL`: Logging level (INFO, WARNING, ERROR, etc.)
- `ENVIRONMENT`: Set to "production" for production deployments

## API Documentation

- **GET /health**: Health check endpoint to verify service status

## License

[MIT License](LICENSE)
