"""
Main FastAPI application for the Quote API.

This module contains the main FastAPI app instance, middleware configuration,
and application startup/shutdown handlers.
"""

import logging
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.routes.quotes import router as quotes_router


# Configure logging
def setup_logging():
    """
    Set up logging configuration for the application.
    
    Configures both console and file logging with appropriate formats
    and log levels for production use.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("quote_api.log", mode="a")
        ]
    )
    
    # Set specific logger levels
    logging.getLogger("uvicorn.access").setLevel(logging.INFO)
    logging.getLogger("uvicorn.error").setLevel(logging.ERROR)
    logging.getLogger("fastapi").setLevel(logging.INFO)


# Application lifespan manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application lifespan events.
    
    Handles startup and shutdown events for the FastAPI application.
    """
    logger = logging.getLogger(__name__)
    
    # Startup
    logger.info("Quote API application starting up...")
    # Initialize any resources here if needed
    
    yield
    
    # Shutdown
    logger.info("Quote API application shutting down...")
    # Clean up any resources here if needed


# Create FastAPI application instance
app = FastAPI(
    title="Quote API",
    description="A production-ready FastAPI application for managing and serving inspirational quotes",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# Set up logging
setup_logging()
logger = logging.getLogger(__name__)


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Global exception handler for unhandled exceptions.
    
    Args:
        request: The incoming request
        exc: The exception that was raised
        
    Returns:
        JSONResponse: A standardized error response
    """
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": "An unexpected error occurred. Please try again later.",
            "type": type(exc).__name__
        }
    )


# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """
    Middleware to log incoming requests and responses.
    
    Args:
        request: The incoming request
        call_next: The next middleware in the chain
        
    Returns:
        Response: The response from the next middleware
    """
    logger.info(f"Request: {request.method} {request.url}")
    
    try:
        response = await call_next(request)
        logger.info(f"Response: {response.status_code} for {request.method} {request.url}")
        return response
    except Exception as e:
        logger.error(f"Request failed: {request.method} {request.url} - {str(e)}")
        raise


# Include routers
app.include_router(quotes_router)


# Root endpoint
@app.get(
    "/",
    summary="Root Endpoint",
    description="Welcome message for the Quote API",
    tags=["root"]
)
async def root():
    """
    Root endpoint providing welcome message and API information.
    
    Returns:
        dict: Welcome message with API information
    """
    logger.info("Root endpoint accessed")
    return {
        "message": "Welcome to the Quote API!",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health",
        "endpoints": {
            "random_quote": "/api/quote",
            "all_quotes": "/api/quotes",
            "quote_by_id": "/api/quotes/{id}"
        }
    }


# Health check endpoint (alternative to the one in quotes router)
@app.get(
    "/health",
    summary="Simple Health Check",
    description="Simple health check endpoint",
    tags=["health"]
)
async def simple_health():
    """
    Simple health check endpoint.
    
    Returns:
        dict: Health status
    """
    logger.info("Simple health check accessed")
    return {"status": "healthy", "service": "Quote API"}


if __name__ == "__main__":
    import uvicorn
    
    logger.info("Starting Quote API server directly...")
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
