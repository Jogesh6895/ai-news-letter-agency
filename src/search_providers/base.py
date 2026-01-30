"""
Base interface for search providers.

This module defines the abstract base class that all search providers
must implement. It ensures consistent interface across different
search backends like DuckDuckGo and Tavily.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class BaseSearchProvider(ABC):
    """
    Abstract base class for search providers.

    All search providers must inherit from this class and implement
    the search() method. This ensures a consistent interface across
    different search backends.
    """

    def __init__(self, **kwargs):
        """
        Initialize the search provider.

        Args:
            **kwargs: Provider-specific configuration options
        """
        self.config = kwargs

    @abstractmethod
    def search(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Search for content based on the query.

        Args:
            query: Search query string
            max_results: Maximum number of results to return

        Returns:
            List of search results, each containing:
                - title: Article title
                - url: Article URL
                - content: Article content/description
                - source: Source of the result
        """
        pass

    def format_results(self, results: List[Dict[str, Any]]) -> str:
        """
        Format search results into a string for LLM consumption.

        Args:
            results: List of search result dictionaries

        Returns:
            Formatted string with all results
        """
        if not results:
            return "No results found."

        formatted = []
        for i, result in enumerate(results, 1):
            formatted.append(f"\n{'=' * 60}")
            formatted.append(f"Result {i}:")
            formatted.append(f"Title: {result.get('title', 'N/A')}")
            formatted.append(f"URL: {result.get('url', 'N/A')}")
            formatted.append(f"Source: {result.get('source', 'N/A')}")
            formatted.append(f"\nContent:\n{result.get('content', 'N/A')}")

        return "\n".join(formatted)
