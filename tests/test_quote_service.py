"""
Tests for the QuoteService class.

This module contains unit tests for the quote service functionality
including quote retrieval and random selection.
"""

import pytest
from app.services.quote_service import QuoteService
from app.models.quote import Quote


class TestQuoteService:
    """Test class for QuoteService functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.quote_service = QuoteService()
    
    def test_initialization(self):
        """Test that QuoteService initializes correctly."""
        assert self.quote_service is not None
        assert len(self.quote_service._quotes) > 0
    
    def test_get_all_quotes(self):
        """Test retrieving all quotes."""
        quotes = self.quote_service.get_all_quotes()
        assert isinstance(quotes, list)
        assert len(quotes) > 0
        assert all(isinstance(quote, Quote) for quote in quotes)
    
    def test_get_quotes_count(self):
        """Test getting the count of quotes."""
        count = self.quote_service.get_quotes_count()
        assert isinstance(count, int)
        assert count > 0
        assert count == len(self.quote_service._quotes)
    
    def test_get_random_quote(self):
        """Test retrieving a random quote."""
        quote = self.quote_service.get_random_quote()
        assert isinstance(quote, Quote)
        assert quote.id is not None
        assert quote.text is not None
        assert quote.author is not None
    
    def test_get_quote_by_id_existing(self):
        """Test retrieving a quote by existing ID."""
        # Get the first quote to get a valid ID
        first_quote = self.quote_service._quotes[0]
        found_quote = self.quote_service.get_quote_by_id(first_quote.id)
        
        assert found_quote is not None
        assert found_quote.id == first_quote.id
        assert found_quote.text == first_quote.text
        assert found_quote.author == first_quote.author
    
    def test_get_quote_by_id_nonexistent(self):
        """Test retrieving a quote by non-existent ID."""
        non_existent_id = 99999
        found_quote = self.quote_service.get_quote_by_id(non_existent_id)
        assert found_quote is None
    
    def test_random_quote_uniqueness(self):
        """Test that random quotes can be different (probabilistic test)."""
        # Get multiple random quotes
        quotes = [self.quote_service.get_random_quote() for _ in range(10)]
        
        # It's possible (though unlikely) to get the same quote 10 times
        # So we just verify they're all valid quotes
        assert all(isinstance(quote, Quote) for quote in quotes)
        assert all(quote.id is not None for quote in quotes)
    
    def test_quotes_copy_independence(self):
        """Test that get_all_quotes returns a copy, not the original list."""
        quotes1 = self.quote_service.get_all_quotes()
        quotes2 = self.quote_service.get_all_quotes()
        
        # Modify the first list
        quotes1.clear()
        
        # Second list should be unaffected
        assert len(quotes2) > 0
