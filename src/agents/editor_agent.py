"""
Editor Agent implementation.

This agent is responsible for reviewing and editing newsletter drafts.
It ensures quality, accuracy, and proper formatting before final output.
"""

from typing import Any, Callable, Dict, List, Optional

from .base import BaseAgent


class EditorAgent(BaseAgent):
    """
    Agent for reviewing and editing newsletters.

    This agent takes a newsletter draft, reviews it for quality and
    accuracy, and provides the final edited version ready for publishing.
    """

    def __init__(
        self, name: str = "Editor Agent", model: Optional[str] = None, **kwargs
    ):
        """
        Initialize the Editor Agent.

        Args:
            name: Agent name
            model: Model name to use
            **kwargs: Additional configuration
        """
        super().__init__(name, model, **kwargs)

    def get_instructions(self) -> str:
        """
        Get instructions for the Editor Agent.

        Returns:
            Instruction string defining the agent's role
        """
        return """You are a professional newsletter editor. Your role is to:
1. Review the newsletter draft for quality and accuracy.
2. Check for clarity, grammar, and style consistency.
3. Ensure all source links are included and working.
4. Verify that the content is well-organized and engaging.
5. Rewrite and format the newsletter to be publication-ready.
6. Provide the final polished version.

If the newsletter needs significant revision, note what needs improvement.
Otherwise, provide the final edited version ready to publish.

Format each news story in a separate, clearly marked section.
"""

    def get_functions(self) -> List[Callable]:
        """
        Get available functions for the Editor Agent.

        Returns:
            List of functions (none required for basic editing)
        """
        return []
