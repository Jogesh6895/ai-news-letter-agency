"""
Configuration management for the AI Newsletter Generator.

This module handles all configuration settings, environment variables,
and provider registrations. All sensitive data is loaded from environment
variables to ensure no credentials are exposed in the codebase.
"""

import os
from typing import Any, Dict, Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for managing all settings and providers."""

    def __init__(self):
        """Initialize configuration from environment variables."""
        # Tavily Configuration
        self.tavily_api_key: str = os.getenv("TVLY_API_KEY", "")

        # Ollama Configuration
        self.ollama_base_url: str = os.getenv(
            "OLLAMA_BASE_URL", "http://localhost:11434/v1"
        )
        self.ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2")

        # Default Settings
        self.default_search_provider: str = os.getenv(
            "DEFAULT_SEARCH_PROVIDER", "duckduckgo"
        )
        self.default_llm_provider: str = os.getenv("DEFAULT_LLM_PROVIDER", "ollama")
        self.default_workflow: str = os.getenv("DEFAULT_WORKFLOW", "simple")
        self.default_model: str = os.getenv("DEFAULT_MODEL", "llama3.2")

        # I/O Settings
        self.output_dir: str = os.getenv("OUTPUT_DIR", "output_data")
        self.input_dir: str = os.getenv("INPUT_DIR", "input_data")
        self.output_format: str = os.getenv("OUTPUT_FORMAT", "markdown")

        # Debug Settings
        self.debug: bool = os.getenv("DEBUG", "false").lower() == "true"
        self.verbose: bool = os.getenv("VERBOSE", "false").lower() == "true"

        # Provider registries
        self._search_providers: Dict[str, Any] = {}
        self._llm_clients: Dict[str, Any] = {}
        self._workflows: Dict[str, Any] = {}

    def register_search_provider(self, name: str, provider_class: Any) -> None:
        """
        Register a search provider.

        Args:
            name: Provider identifier (e.g., 'duckduckgo', 'tavily')
            provider_class: Class implementing the search provider interface
        """
        self._search_providers[name] = provider_class

    def register_llm_client(self, name: str, client_class: Any) -> None:
        """
        Register an LLM client.

        Args:
            name: Client identifier (e.g., 'ollama', 'openai')
            client_class: Class implementing the LLM client interface
        """
        self._llm_clients[name] = client_class

    def register_workflow(self, name: str, workflow_class: Any) -> None:
        """
        Register a workflow.

        Args:
            name: Workflow identifier (e.g., 'simple', 'multi-agent')
            workflow_class: Class implementing the workflow interface
        """
        self._workflows[name] = workflow_class

    def get_search_provider(self, name: Optional[str] = None) -> Any:
        """
        Get a search provider by name.

        Args:
            name: Provider name, uses default if not specified

        Returns:
            Search provider class

        Raises:
            ValueError: If provider is not found
        """
        provider_name = name or self.default_search_provider
        if provider_name not in self._search_providers:
            raise ValueError(f"Unknown search provider: {provider_name}")
        return self._search_providers[provider_name]

    def get_llm_client(self, name: Optional[str] = None) -> Any:
        """
        Get an LLM client by name.

        Args:
            name: Client name, uses default if not specified

        Returns:
            LLM client class

        Raises:
            ValueError: If client is not found
        """
        client_name = name or self.default_llm_provider
        if client_name not in self._llm_clients:
            raise ValueError(f"Unknown LLM client: {client_name}")
        return self._llm_clients[client_name]

    def get_workflow(self, name: Optional[str] = None) -> Any:
        """
        Get a workflow by name.

        Args:
            name: Workflow name, uses default if not specified

        Returns:
            Workflow class

        Raises:
            ValueError: If workflow is not found
        """
        workflow_name = name or self.default_workflow
        if workflow_name not in self._workflows:
            raise ValueError(f"Unknown workflow: {workflow_name}")
        return self._workflows[workflow_name]

    def list_search_providers(self) -> list:
        """Return list of available search providers."""
        return list(self._search_providers.keys())

    def list_llm_clients(self) -> list:
        """Return list of available LLM clients."""
        return list(self._llm_clients.keys())

    def list_workflows(self) -> list:
        """Return list of available workflows."""
        return list(self._workflows.keys())

    def validate(self) -> list:
        """
        Validate configuration and return list of issues.

        Returns:
            List of validation error messages
        """
        issues = []

        # Validate Tavily API key if using Tavily
        if self.default_search_provider == "tavily" and not self.tavily_api_key:
            issues.append("Tavily API key is required but not set (TVLY_API_KEY)")

        # Validate directories exist
        if not os.path.exists(self.input_dir):
            issues.append(f"Input directory does not exist: {self.input_dir}")
        if not os.path.exists(self.output_dir):
            issues.append(f"Output directory does not exist: {self.output_dir}")

        return issues


# Global configuration instance
config = Config()
