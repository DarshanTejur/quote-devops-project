"""
Quote service for handling quote-related business logic.

This module contains the QuoteService class which manages quote data
and provides methods for retrieving quotes.
"""

import random
import logging
from typing import List, Optional

from app.models.quote import Quote


class QuoteService:
    """
    Service class for managing quote operations.
    
    This class handles all business logic related to quotes including
    storage, retrieval, and random selection.
    """
    
    def __init__(self):
        """Initialize the QuoteService with default quotes."""
        self.logger = logging.getLogger(__name__)
        self._quotes = [
            Quote(
                id=1,
                text="The only way to do great work is to love what you do.",
                author="Steve Jobs"
            ),
            Quote(
                id=2,
                text="Innovation distinguishes between a leader and a follower.",
                author="Steve Jobs"
            ),
            Quote(
                id=3,
                text="Life is what happens when you're busy making other plans.",
                author="John Lennon"
            ),
            Quote(
                id=4,
                text="The future belongs to those who believe in the beauty of their dreams.",
                author="Eleanor Roosevelt"
            ),
            Quote(
                id=5,
                text="It is during our darkest moments that we must focus to see the light.",
                author="Aristotle"
            ),
            Quote(
                id=6,
                text="The best time to plant a tree was 20 years ago. The second best time is now.",
                author="Chinese Proverb"
            ),
            Quote(
                id=7,
                text="Your time is limited, don't waste it living someone else's life.",
                author="Steve Jobs"
            ),
            Quote(
                id=8,
                text="The only impossible journey is the one you never begin.",
                author="Tony Robbins"
            ),
            Quote(
                id=9,
                text="Success is not final, failure is not fatal: it is the courage to continue that counts.",
                author="Winston Churchill"
            ),
            Quote(
                id=10,
                text="Believe you can and you're halfway there.",
                author="Theodore Roosevelt"
            )
        ]
        self.logger.info(f"QuoteService initialized with {len(self._quotes)} quotes")

    def get_all_quotes(self) -> List[Quote]:
        """
        Retrieve all quotes from the service.
        
        Returns:
            List[Quote]: A list containing all available quotes
        """
        self.logger.debug("Retrieving all quotes")
        return self._quotes.copy()

    def get_random_quote(self) -> Quote:
        """
        Retrieve a random quote from the service.
        
        Returns:
            Quote: A randomly selected quote
            
        Raises:
            ValueError: If no quotes are available
        """
        if not self._quotes:
            error_msg = "No quotes available"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
        
        random_quote = random.choice(self._quotes)
        self.logger.debug(f"Retrieved random quote: {random_quote.id} by {random_quote.author}")
        return random_quote

    def get_quote_by_id(self, quote_id: int) -> Optional[Quote]:
        """
        Retrieve a specific quote by its ID.
        
        Args:
            quote_id: The unique identifier of the quote
            
        Returns:
            Optional[Quote]: The quote if found, None otherwise
        """
        self.logger.debug(f"Searching for quote with ID: {quote_id}")
        for quote in self._quotes:
            if quote.id == quote_id:
                self.logger.debug(f"Found quote: {quote_id} by {quote.author}")
                return quote
        
        self.logger.debug(f"Quote with ID {quote_id} not found")
        return None

    def get_quotes_count(self) -> int:
        """
        Get the total number of quotes available.
        
        Returns:
            int: The total count of quotes
        """
        count = len(self._quotes)
        self.logger.debug(f"Total quotes count: {count}")
        return count


# Global instance of the quote service
quote_service = QuoteService()
