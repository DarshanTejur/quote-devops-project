"""
Routes package for the Quote API.

This package contains all API route definitions.
"""

from .quotes import router as quotes_router

__all__ = ["quotes_router"]
