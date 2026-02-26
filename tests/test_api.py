"""
Tests for the Quote API endpoints.

This module contains integration tests for all API endpoints
including health checks, quote retrieval, and error handling.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


# Create test client
client = TestClient(app)


class TestQuoteAPI:
    """Test class for Quote API endpoints."""
    
    def test_root_endpoint(self):
        """Test the root endpoint returns welcome message."""
        response = client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "Quote API" in data["message"]
        assert "version" in data
        assert data["version"] == "1.0.0"
    
    def test_simple_health_endpoint(self):
        """Test the simple health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "Quote API"
    
    def test_api_health_endpoint(self):
        """Test the detailed health check endpoint."""
        response = client.get("/api/health")
        assert response.status_code == 200
        
        data = response.json()
        assert "status" in data
        assert "message" in data
        assert data["status"] in ["healthy", "degraded"]
    
    def test_get_random_quote(self):
        """Test getting a random quote."""
        response = client.get("/api/quote")
        assert response.status_code == 200
        
        data = response.json()
        assert "id" in data
        assert "text" in data
        assert "author" in data
        assert isinstance(data["id"], int)
        assert isinstance(data["text"], str)
        assert isinstance(data["author"], str)
        assert len(data["text"]) > 0
        assert len(data["author"]) > 0
    
    def test_get_all_quotes(self):
        """Test getting all quotes."""
        response = client.get("/api/quotes")
        assert response.status_code == 200
        
        data = response.json()
        assert "quotes" in data
        assert "count" in data
        assert isinstance(data["quotes"], list)
        assert isinstance(data["count"], int)
        assert len(data["quotes"]) == data["count"]
        assert data["count"] > 0
        
        # Verify quote structure
        if data["quotes"]:
            quote = data["quotes"][0]
            assert "id" in quote
            assert "text" in quote
            assert "author" in quote
    
    def test_get_quote_by_id_existing(self):
        """Test getting a quote by existing ID."""
        # First get all quotes to find a valid ID
        response = client.get("/api/quotes")
        quotes = response.json()["quotes"]
        
        if quotes:
            quote_id = quotes[0]["id"]
            response = client.get(f"/api/quotes/{quote_id}")
            assert response.status_code == 200
            
            data = response.json()
            assert data["id"] == quote_id
            assert "text" in data
            assert "author" in data
    
    def test_get_quote_by_id_nonexistent(self):
        """Test getting a quote by non-existent ID."""
        non_existent_id = 99999
        response = client.get(f"/api/quotes/{non_existent_id}")
        assert response.status_code == 404
        
        data = response.json()
        assert "detail" in data
        assert f"Quote with ID {non_existent_id} not found" in data["detail"]
    
    def test_openapi_docs_available(self):
        """Test that OpenAPI documentation is available."""
        response = client.get("/openapi.json")
        assert response.status_code == 200
        
        data = response.json()
        assert "openapi" in data
        assert "info" in data
        assert "paths" in data
    
    def test_swagger_docs_available(self):
        """Test that Swagger UI is available."""
        response = client.get("/docs")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
    
    def test_redoc_docs_available(self):
        """Test that ReDoc documentation is available."""
        response = client.get("/redoc")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
    
    def test_cors_headers(self):
        """Test that CORS headers are present."""
        response = client.options("/api/quote")
        # Check for CORS headers
        assert "access-control-allow-origin" in response.headers
        assert "access-control-allow-methods" in response.headers
        assert "access-control-allow-headers" in response.headers
    
    def test_invalid_endpoint(self):
        """Test accessing an invalid endpoint."""
        response = client.get("/invalid/endpoint")
        assert response.status_code == 404
    
    def test_random_quote_consistency(self):
        """Test that multiple random quote requests return valid responses."""
        for _ in range(5):
            response = client.get("/api/quote")
            assert response.status_code == 200
            
            data = response.json()
            assert "id" in data
            assert "text" in data
            assert "author" in data
            assert isinstance(data["id"], int)
            assert len(data["text"]) > 0
            assert len(data["author"]) > 0
