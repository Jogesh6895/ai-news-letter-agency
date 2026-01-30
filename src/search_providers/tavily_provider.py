"""
Tavily search provider implementation.

This module provides a search provider using Tavily API,
which offers advanced search capabilities and AI-optimized results.
"""

from typing import Any, Dict, List

try:
    from tavily import TavilyClient
except ImportError:
    TavilyClient = None

from .base import BaseSearchProvider


class TavilySearchProvider(BaseSearchProvider):
    """
    Search provider using Tavily API.

    This provider uses the Tavily API to perform advanced web searches.
    Requires a Tavily API key.
    """

    def __init__(self, api_key: str, **kwargs):
        """
        Initialize Tavily search provider.

        Args:
            api_key: Tavily API key
            **kwargs: Additional configuration options
        """
        super().__init__(**kwargs)
        if TavilyClient is None:
            raise ImportError(
                "tavily-python is required. Install it with: pip install tavily-python"
            )

        if not api_key:
            raise ValueError("Tavily API key is required")

        self.api_key = api_key
        self.client = TavilyClient(api_key=api_key)

    def search(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Search using Tavily API.

        Args:
            query: Search query string
            max_results: Maximum number of results to return (default: 5)

        Returns:
            List of search results with title, url, and content
        """
        try:
            print(f"Searching Tavily for: {query}")

            # Perform search
            response = self.client.search(query)
            results = response.get("results", [])

            # Limit results
            results = results[:max_results]

            # Format results
            formatted_results = []
            for result in results:
                formatted_results.append(
                    {
                        "title": result.get("title", "No title"),
                        "url": result.get("url", "No URL"),
                        "content": result.get("content", "No content"),
                        "source": "Tavily",
                    }
                )

            return formatted_results

        except Exception as e:
            print(f"Error searching Tavily: {e}")
            return []
