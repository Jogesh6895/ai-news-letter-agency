"""
DuckDuckGo search provider implementation.

This module provides a search provider using DuckDuckGo search,
which is free and doesn't require an API key.
"""

from datetime import datetime
from typing import Any, Dict, List

try:
    from duckduckgo_search import DDGS
except ImportError:
    DDGS = None

from .base import BaseSearchProvider


class DuckDuckGoSearchProvider(BaseSearchProvider):
    """
    Search provider using DuckDuckGo.

    This provider uses the duckduckgo-search library to perform
    web searches without requiring an API key.
    """

    def __init__(self, **kwargs):
        """
        Initialize DuckDuckGo search provider.

        Args:
            **kwargs: Configuration options (none required for DuckDuckGo)
        """
        super().__init__(**kwargs)
        if DDGS is None:
            raise ImportError(
                "duckduckgo-search is required. "
                "Install it with: pip install duckduckgo-search"
            )
        self.ddg = DDGS()

    def search(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Search using DuckDuckGo.

        Args:
            query: Search query string
            max_results: Maximum number of results to return (default: 5)

        Returns:
            List of search results with title, url, and content
        """
        try:
            # Add current date to query for recent results
            current_date = datetime.now().strftime("%Y-%m")
            enhanced_query = f"{query} {current_date}"

            print(f"Searching DuckDuckGo for: {enhanced_query}")

            # Perform search
            results = self.ddg.text(enhanced_query, max_results=max_results)

            # Format results
            formatted_results = []
            for result in results:
                formatted_results.append(
                    {
                        "title": result.get("title", "No title"),
                        "url": result.get("href", "No URL"),
                        "content": result.get("body", "No content"),
                        "source": "DuckDuckGo",
                    }
                )

            return formatted_results

        except Exception as e:
            print(f"Error searching DuckDuckGo: {e}")
            return []
