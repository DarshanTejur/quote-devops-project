"""
Pytest configuration and fixtures for the Quote API tests.

This module contains shared fixtures and configuration for all test modules.
"""

import pytest
import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


@pytest.fixture
def sample_quote_data():
    """Fixture providing sample quote data for testing."""
    return {
        "id": 1,
        "text": "The only way to do great work is to love what you do.",
        "author": "Steve Jobs"
    }


@pytest.fixture
def sample_quotes_list():
    """Fixture providing a list of sample quotes for testing."""
    return [
        {
            "id": 1,
            "text": "The only way to do great work is to love what you do.",
            "author": "Steve Jobs"
        },
        {
            "id": 2,
            "text": "Innovation distinguishes between a leader and a follower.",
            "author": "Steve Jobs"
        },
        {
            "id": 3,
            "text": "Life is what happens when you're busy making other plans.",
            "author": "John Lennon"
        }
    ]
