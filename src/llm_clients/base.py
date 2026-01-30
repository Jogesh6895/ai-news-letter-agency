"""
Base interface for LLM clients.

This module defines the abstract base class that all LLM clients
must implement. It ensures consistent interface across different
LLM backends like Ollama and OpenAI.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Generator


class BaseLLMClient(ABC):
    """
    Abstract base class for LLM clients.

    All LLM clients must inherit from this class and implement
    the required methods. This ensures a consistent interface across
    different LLM backends.
    """

    def __init__(self, **kwargs):
        """
        Initialize the LLM client.

        Args:
            **kwargs: Provider-specific configuration options
        """
        self.config = kwargs

    @abstractmethod
    def get_client(self) -> Any:
        """
        Get the underlying client instance.

        Returns:
            Client instance compatible with Swarm framework
        """
        pass

    @abstractmethod
    def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        stream: bool = False,
    ) -> Any:
        """
        Send a chat completion request.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            model: Model name to use (optional)
            stream: Whether to stream the response

        Returns:
            Response from the LLM
        """
        pass
