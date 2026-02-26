"""
Quote data models for the Quote API.

This module contains Pydantic models for quote data structures.
"""

from typing import List
from pydantic import BaseModel, Field


class Quote(BaseModel):
    """
    Represents a single quote with text and author.
    
    Attributes:
        text: The quote text content
        author: The name of the quote author
        id: Unique identifier for the quote
    """
    id: int = Field(..., description="Unique identifier for the quote")
    text: str = Field(..., description="The quote text content")
    author: str = Field(..., description="The name of the quote author")

    class Config:
        """Pydantic configuration for Quote model."""
        json_schema_extra = {
            "example": {
                "id": 1,
                "text": "The only way to do great work is to love what you do.",
                "author": "Steve Jobs"
            }
        }


class QuoteList(BaseModel):
    """
    Represents a list of quotes response.
    
    Attributes:
        quotes: List of quote objects
        count: Total number of quotes in the list
    """
    quotes: List[Quote] = Field(..., description="List of quote objects")
    count: int = Field(..., description="Total number of quotes in the list")

    class Config:
        """Pydantic configuration for QuoteList model."""
        json_schema_extra = {
            "example": {
                "quotes": [
                    {
                        "id": 1,
                        "text": "The only way to do great work is to love what you do.",
                        "author": "Steve Jobs"
                    }
                ],
                "count": 1
            }
        }


class HealthResponse(BaseModel):
    """
    Represents a health check response.
    
    Attributes:
        status: Health status of the API
        message: Health check message
    """
    status: str = Field(..., description="Health status of the API")
    message: str = Field(..., description="Health check message")

    class Config:
        """Pydantic configuration for HealthResponse model."""
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "message": "Quote API is running smoothly"
            }
        }
