"""
Base interface for AI agents.

This module defines the abstract base class that all agents
must implement. It provides a consistent interface for agent
initialization and execution within the Swarm framework.
"""

from abc import ABC, abstractmethod
from typing import Any, Callable, Dict, List, Optional

try:
    from swarm import Agent
except ImportError:
    Agent = None


class BaseAgent(ABC):
    """
    Abstract base class for AI agents.

    All agents must inherit from this class and implement
    the required methods. This ensures consistent agent behavior
    across the application.
    """

    def __init__(self, name: str, model: Optional[str] = None, **kwargs):
        """
        Initialize the agent.

        Args:
            name: Agent name/identifier
            model: Model name to use (optional)
            **kwargs: Additional configuration options
        """
        self.name = name
        self.model = model
        self.config = kwargs
        self._agent = None

    @abstractmethod
    def get_instructions(self) -> str:
        """
        Get the agent's instructions/prompt.

        Returns:
            Instruction string defining the agent's role and behavior
        """
        pass

    @abstractmethod
    def get_functions(self) -> List[Callable]:
        """
        Get the agent's available functions.

        Returns:
            List of callable functions the agent can use
        """
        pass

    def get_agent(self) -> Any:
        """
        Get or create the Swarm Agent instance.

        Returns:
            Swarm Agent instance
        """
        if Agent is None:
            raise ImportError("swarm is required. Install it with: pip install swarm")

        if self._agent is None:
            self._agent = Agent(
                name=self.name,
                instructions=self.get_instructions(),
                functions=self.get_functions(),
                model=self.model,
            )
        return self._agent
