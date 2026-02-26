"""
Quote API routes for the Quote API application.

This module contains all the API endpoints for quote-related operations
including health checks, random quotes, and quote listings.
"""

import logging
from typing import List

from fastapi import APIRouter, HTTPException, status

from app.models.quote import Quote, QuoteList, HealthResponse
from app.services.quote_service import quote_service


# Create a router for quote endpoints
router = APIRouter(prefix="/api", tags=["quotes"])
logger = logging.getLogger(__name__)


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Health Check Endpoint",
    description="Returns the health status of the Quote API service",
    responses={
        200: {
            "description": "Successful health check",
            "content": {
                "application/json": {
                    "example": {
                        "status": "healthy",
                        "message": "Quote API is running smoothly"
                    }
                }
            }
        }
    }
)
async def health_check() -> HealthResponse:
    """
    Perform a health check on the Quote API service.
    
    Returns:
        HealthResponse: The health status and message of the service
    """
    logger.info("Health check endpoint accessed")
    try:
        # Check if quote service is responsive
        quotes_count = quote_service.get_quotes_count()
        if quotes_count > 0:
            health_status = "healthy"
            message = f"Quote API is running smoothly with {quotes_count} quotes available"
        else:
            health_status = "degraded"
            message = "Quote API is running but no quotes are available"
        
        logger.info(f"Health check completed: {health_status}")
        return HealthResponse(status=health_status, message=message)
    
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service is currently unavailable"
        )


@router.get(
    "/quote",
    response_model=Quote,
    summary="Get Random Quote",
    description="Returns a random quote from the collection",
    responses={
        200: {
            "description": "Successfully retrieved a random quote",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "text": "The only way to do great work is to love what you do.",
                        "author": "Steve Jobs"
                    }
                }
            }
        },
        404: {
            "description": "No quotes available",
            "content": {
                "application/json": {
                    "example": {"detail": "No quotes available"}
                }
            }
        }
    }
)
async def get_random_quote() -> Quote:
    """
    Retrieve a random quote from the quote service.
    
    Returns:
        Quote: A randomly selected quote
        
    Raises:
        HTTPException: If no quotes are available
    """
    logger.info("Random quote endpoint accessed")
    try:
        quote = quote_service.get_random_quote()
        logger.info(f"Random quote retrieved: ID {quote.id} by {quote.author}")
        return quote
    
    except ValueError as e:
        logger.error(f"No quotes available: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No quotes available"
        )
    except Exception as e:
        logger.error(f"Error retrieving random quote: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error while retrieving quote"
        )


@router.get(
    "/quotes",
    response_model=QuoteList,
    summary="Get All Quotes",
    description="Returns a list of all available quotes",
    responses={
        200: {
            "description": "Successfully retrieved all quotes",
            "content": {
                "application/json": {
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
            }
        }
    }
)
async def get_all_quotes() -> QuoteList:
    """
    Retrieve all quotes from the quote service.
    
    Returns:
        QuoteList: A list containing all available quotes and their count
    """
    logger.info("All quotes endpoint accessed")
    try:
        quotes = quote_service.get_all_quotes()
        quotes_count = len(quotes)
        logger.info(f"Retrieved {quotes_count} quotes")
        return QuoteList(quotes=quotes, count=quotes_count)
    
    except Exception as e:
        logger.error(f"Error retrieving all quotes: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error while retrieving quotes"
        )


@router.get(
    "/quotes/{quote_id}",
    response_model=Quote,
    summary="Get Quote by ID",
    description="Returns a specific quote by its unique identifier",
    responses={
        200: {
            "description": "Successfully retrieved the quote",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "text": "The only way to do great work is to love what you do.",
                        "author": "Steve Jobs"
                    }
                }
            }
        },
        404: {
            "description": "Quote not found",
            "content": {
                "application/json": {
                    "example": {"detail": "Quote with ID 999 not found"}
                }
            }
        }
    }
)
async def get_quote_by_id(quote_id: int) -> Quote:
    """
    Retrieve a specific quote by its ID.
    
    Args:
        quote_id: The unique identifier of the quote
        
    Returns:
        Quote: The requested quote
        
    Raises:
        HTTPException: If the quote is not found
    """
    logger.info(f"Quote by ID endpoint accessed: ID {quote_id}")
    try:
        quote = quote_service.get_quote_by_id(quote_id)
        if quote is None:
            logger.warning(f"Quote not found: ID {quote_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Quote with ID {quote_id} not found"
            )
        
        logger.info(f"Quote retrieved: ID {quote_id} by {quote.author}")
        return quote
    
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error retrieving quote by ID {quote_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error while retrieving quote"
        )
