"""
Tests for the Pydantic models.

This module contains unit tests for all Pydantic models
to ensure proper validation and serialization.
"""

import pytest
from pydantic import ValidationError

from app.models.quote import Quote, QuoteList, HealthResponse


class TestQuoteModel:
    """Test class for Quote model."""
    
    def test_valid_quote_creation(self):
        """Test creating a valid Quote instance."""
        quote = Quote(id=1, text="Test quote", author="Test Author")
        
        assert quote.id == 1
        assert quote.text == "Test quote"
        assert quote.author == "Test Author"
    
    def test_quote_missing_required_fields(self):
        """Test that missing required fields raise ValidationError."""
        with pytest.raises(ValidationError):
            Quote(id=1, text="Test quote")  # Missing author
        
        with pytest.raises(ValidationError):
            Quote(text="Test quote", author="Test Author")  # Missing id
        
        with pytest.raises(ValidationError):
            Quote(id=1, author="Test Author")  # Missing text
    
    def test_quote_invalid_types(self):
        """Test that invalid field types raise ValidationError."""
        with pytest.raises(ValidationError):
            Quote(id="invalid", text="Test quote", author="Test Author")  # id should be int
        
        with pytest.raises(ValidationError):
            Quote(id=1, text=123, author="Test Author")  # text should be str
        
        with pytest.raises(ValidationError):
            Quote(id=1, text="Test quote", author=123)  # author should be str
    
    def test_quote_serialization(self):
        """Test that Quote serializes to JSON correctly."""
        quote = Quote(id=1, text="Test quote", author="Test Author")
        json_data = quote.model_dump()
        
        assert json_data["id"] == 1
        assert json_data["text"] == "Test quote"
        assert json_data["author"] == "Test Author"
    
    def test_quote_deserialization(self):
        """Test that Quote can be created from JSON data."""
        json_data = {"id": 1, "text": "Test quote", "author": "Test Author"}
        quote = Quote(**json_data)
        
        assert quote.id == 1
        assert quote.text == "Test quote"
        assert quote.author == "Test Author"


class TestQuoteListModel:
    """Test class for QuoteList model."""
    
    def test_valid_quote_list_creation(self):
        """Test creating a valid QuoteList instance."""
        quotes = [
            Quote(id=1, text="Quote 1", author="Author 1"),
            Quote(id=2, text="Quote 2", author="Author 2")
        ]
        quote_list = QuoteList(quotes=quotes, count=2)
        
        assert len(quote_list.quotes) == 2
        assert quote_list.count == 2
        assert quote_list.quotes[0].text == "Quote 1"
        assert quote_list.quotes[1].text == "Quote 2"
    
    def test_quote_list_missing_required_fields(self):
        """Test that missing required fields raise ValidationError."""
        quotes = [Quote(id=1, text="Quote 1", author="Author 1")]
        
        with pytest.raises(ValidationError):
            QuoteList(quotes=quotes)  # Missing count
        
        with pytest.raises(ValidationError):
            QuoteList(count=1)  # Missing quotes
    
    def test_quote_list_count_mismatch(self):
        """Test QuoteList with count that doesn't match actual quotes length."""
        quotes = [Quote(id=1, text="Quote 1", author="Author 1")]
        
        # This should not raise an error since count is independent
        quote_list = QuoteList(quotes=quotes, count=5)
        assert quote_list.count == 5
        assert len(quote_list.quotes) == 1
    
    def test_quote_list_serialization(self):
        """Test that QuoteList serializes to JSON correctly."""
        quotes = [Quote(id=1, text="Quote 1", author="Author 1")]
        quote_list = QuoteList(quotes=quotes, count=1)
        json_data = quote_list.model_dump()
        
        assert json_data["count"] == 1
        assert len(json_data["quotes"]) == 1
        assert json_data["quotes"][0]["id"] == 1
        assert json_data["quotes"][0]["text"] == "Quote 1"


class TestHealthResponseModel:
    """Test class for HealthResponse model."""
    
    def test_valid_health_response_creation(self):
        """Test creating a valid HealthResponse instance."""
        health = HealthResponse(status="healthy", message="All systems operational")
        
        assert health.status == "healthy"
        assert health.message == "All systems operational"
    
    def test_health_response_missing_required_fields(self):
        """Test that missing required fields raise ValidationError."""
        with pytest.raises(ValidationError):
            HealthResponse(status="healthy")  # Missing message
        
        with pytest.raises(ValidationError):
            HealthResponse(message="All systems operational")  # Missing status
    
    def test_health_response_serialization(self):
        """Test that HealthResponse serializes to JSON correctly."""
        health = HealthResponse(status="healthy", message="All systems operational")
        json_data = health.model_dump()
        
        assert json_data["status"] == "healthy"
        assert json_data["message"] == "All systems operational"
    
    def test_health_response_deserialization(self):
        """Test that HealthResponse can be created from JSON data."""
        json_data = {"status": "degraded", "message": "Some issues detected"}
        health = HealthResponse(**json_data)
        
        assert health.status == "degraded"
        assert health.message == "Some issues detected"
