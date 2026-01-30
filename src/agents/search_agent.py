"""
Search Agent implementation.

This agent is responsible for searching and retrieving news articles
based on user queries. It uses search providers to fetch relevant content.
"""

from typing import Any, Callable, Dict, List, Optional

from .base import BaseAgent


class SearchAgent(BaseAgent):
    """
    Agent for searching news articles.

    This agent takes a search query, uses a search provider to find
    relevant news articles, and returns structured results for further
    processing by other agents.
    """

    def __init__(
        self,
        name: str = "Search Agent",
        model: Optional[str] = None,
        search_provider=None,
        **kwargs,
    ):
        """
        Initialize the Search Agent.

        Args:
            name: Agent name
            model: Model name to use
            search_provider: Search provider instance for fetching news
            **kwargs: Additional configuration
        """
        super().__init__(name, model, **kwargs)
        self.search_provider = search_provider

    def get_instructions(self) -> str:
        """
        Get instructions for the Search Agent.

        Returns:
            Instruction string defining the agent's role
        """
        return """You are a world-class search agent. Your role is to:
1. Search for the most recent news articles based on the user's query.
2. Retrieve the article title, content, and URL.
3. Provide a summary of the search results.

Always search for current and relevant information.
After finding articles, provide a comprehensive summary of what you found.
"""

    def get_functions(self) -> List[Callable]:
        """
        Get available functions for the Search Agent.

        Returns:
            List of functions including search capability
        """
        functions = []

        if self.search_provider:

            def search_news(query: str) -> List[Dict[str, Any]]:
                """Search for news articles on the given query."""
                try:
                    results = self.search_provider.search(query)
                    return results
                except Exception as e:
                    print(f"Error searching news: {e}")
                    return []

            functions.append(search_news)

        return functions
