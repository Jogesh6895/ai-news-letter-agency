"""
Ollama LLM client implementation.

This module provides an LLM client for Ollama, which runs models locally
and provides an OpenAI-compatible API endpoint.
"""

from typing import Any, Dict, List, Optional

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from .base import BaseLLMClient


class OllamaClient(BaseLLMClient):
    """
    LLM client for Ollama.

    This client connects to a locally running Ollama instance
    using the OpenAI-compatible API endpoint.
    """

    def __init__(
        self,
        base_url: str = "http://localhost:11434/v1",
        api_key: str = "ollama",
        **kwargs,
    ):
        """
        Initialize Ollama client.

        Args:
            base_url: Ollama API base URL (default: http://localhost:11434/v1)
            api_key: API key (required but unused by Ollama)
            **kwargs: Additional configuration options
        """
        super().__init__(**kwargs)
        if OpenAI is None:
            raise ImportError("openai is required. Install it with: pip install openai")

        self.base_url = base_url
        self.api_key = api_key
        self._client = None

    def get_client(self) -> OpenAI:
        """
        Get or create the OpenAI client for Ollama.

        Returns:
            OpenAI client instance configured for Ollama
        """
        if self._client is None:
            self._client = OpenAI(base_url=self.base_url, api_key=self.api_key)
        return self._client

    def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        stream: bool = False,
    ) -> Any:
        """
        Send a chat completion request to Ollama.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            model: Model name to use (default from config)
            stream: Whether to stream the response

        Returns:
            Response from Ollama
        """
        client = self.get_client()
        model_name = model or self.config.get("model", "llama3.2")

        try:
            response = client.chat.completions.create(
                model=model_name, messages=messages, stream=stream
            )
            return response
        except Exception as e:
            print(f"Error communicating with Ollama: {e}")
            raise
