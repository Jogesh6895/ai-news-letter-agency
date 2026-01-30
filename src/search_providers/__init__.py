"""
Search providers package.

This package contains implementations of various search providers
for fetching news articles and web content.
"""

from .base import BaseSearchProvider
from .duckduckgo_provider import DuckDuckGoSearchProvider
from .tavily_provider import TavilySearchProvider

__all__ = [
    "BaseSearchProvider",
    "DuckDuckGoSearchProvider",
    "TavilySearchProvider",
]
