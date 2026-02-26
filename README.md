# Quote API

A production-ready FastAPI application for managing and serving inspirational quotes.

## Features

- **FastAPI Framework**: Modern, fast web framework for building APIs
- **Pydantic Models**: Data validation and serialization
- **Comprehensive Logging**: Structured logging for production monitoring
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation
- **CORS Support**: Cross-origin resource sharing enabled
- **Error Handling**: Global exception handling with standardized responses
- **Unit Tests**: Comprehensive test coverage
- **Production Ready**: Configured for production deployment

## Project Structure

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── quote.py         # Pydantic data models
│   ├── routes/
│   │   ├── __init__.py
│   │   └── quotes.py        # API route definitions
│   └── services/
│       ├── __init__.py
│       └── quote_service.py # Business logic layer
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Pytest configuration
│   ├── test_api.py          # API endpoint tests
│   ├── test_models.py       # Model validation tests
│   └── test_quote_service.py # Service layer tests
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd quote-api
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Development Mode

Run the application with auto-reload:

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Or run directly:

```bash
python app/main.py
```

### Production Mode

For production deployment:

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Endpoints

### Base URL: `http://localhost:8000`

### Health Check

- **GET** `/` - Root endpoint with API information
- **GET** `/health` - Simple health check
- **GET** `/api/health` - Detailed health check with quote count

### Quote Endpoints

- **GET** `/api/quote` - Get a random quote
- **GET** `/api/quotes` - Get all quotes
- **GET** `/api/quotes/{id}` - Get a specific quote by ID

### Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

## API Examples

### Get a Random Quote

```bash
curl http://localhost:8000/api/quote
```

Response:
```json
{
  "id": 1,
  "text": "The only way to do great work is to love what you do.",
  "author": "Steve Jobs"
}
```

### Get All Quotes

```bash
curl http://localhost:8000/api/quotes
```

Response:
```json
{
  "quotes": [
    {
      "id": 1,
      "text": "The only way to do great work is to love what you do.",
      "author": "Steve Jobs"
    },
    {
      "id": 2,
      "text": "Innovation distinguishes between a leader and a follower.",
      "author": "Steve Jobs"
    }
  ],
  "count": 2
}
```

### Get Quote by ID

```bash
curl http://localhost:8000/api/quotes/1
```

Response:
```json
{
  "id": 1,
  "text": "The only way to do great work is to love what you do.",
  "author": "Steve Jobs"
}
```

## Testing

Run all tests:

```bash
pytest
```

Run tests with coverage:

```bash
pytest --cov=app --cov-report=html
```

Run specific test files:

```bash
pytest tests/test_api.py
pytest tests/test_quote_service.py
pytest tests/test_models.py
```

Run tests with verbose output:

```bash
pytest -v
```

## Logging

The application logs to both console and a file named `quote_api.log`. Log levels:

- **INFO**: General application information
- **DEBUG**: Detailed debugging information
- **ERROR**: Error conditions
- **WARNING**: Warning conditions

## Configuration

### Environment Variables

- `LOG_LEVEL`: Set the logging level (default: INFO)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)

### CORS Configuration

CORS is configured to allow all origins in development. For production, update the CORS middleware configuration in `app/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Restrict to your domain
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)
```

## Deployment

### Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:

```bash
docker build -t quote-api .
docker run -p 8000:8000 quote-api
```

### Using Gunicorn

For production, use Gunicorn with Uvicorn workers:

```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## Development

### Adding New Quotes

To add new quotes, modify the `_quotes` list in `app/services/quote_service.py`:

```python
self._quotes = [
    Quote(
        id=11,
        text="Your new quote here",
        author="Author Name"
    ),
    # ... existing quotes
]
```

### Adding New Endpoints

1. Create new route functions in `app/routes/quotes.py` or create a new route file
2. Add business logic in `app/services/` if needed
3. Define Pydantic models in `app/models/` if needed
4. Include the new router in `app/main.py`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on the GitHub repository.
