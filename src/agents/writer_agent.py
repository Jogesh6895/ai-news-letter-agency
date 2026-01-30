"""
Writer Agent implementation.

This agent is responsible for writing newsletter drafts based on
search results. It formats the content in a newsletter-ready format.
"""

from typing import Any, Callable, Dict, List, Optional

from .base import BaseAgent


class WriterAgent(BaseAgent):
    """
    Agent for writing newsletter drafts.

    This agent takes search results and generates a well-structured
    newsletter draft with proper formatting and article summaries.
    """

    def __init__(
        self, name: str = "Writer Agent", model: Optional[str] = None, **kwargs
    ):
        """
        Initialize the Writer Agent.

        Args:
            name: Agent name
            model: Model name to use
            **kwargs: Additional configuration
        """
        super().__init__(name, model, **kwargs)

    def get_instructions(self) -> str:
        """
        Get instructions for the Writer Agent.

        Returns:
            Instruction string defining the agent's role
        """
        return """You are an expert newsletter writer. Your role is to:
1. Take search results and craft an engaging newsletter draft.
2. Include the title, content summary, and URL of each article.
3. Organize content into clear sections with proper formatting.
4. Write in a professional yet accessible style.
5. Add an introduction and conclusion to the newsletter.

Format the newsletter with:
- A compelling headline
- Introduction paragraph
- Sections for each news story
- Links to source articles
- Concluding summary
"""

    def get_functions(self) -> List[Callable]:
        """
        Get available functions for the Writer Agent.

        Returns:
            List of functions (none required for basic writing)
        """
        return []
