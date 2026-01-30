"""
Base interface for workflows.

This module defines the abstract base class that all workflow
implementations must follow. It provides a consistent interface
for executing different agent workflows.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class BaseWorkflow(ABC):
    """
    Abstract base class for agent workflows.

    All workflows must inherit from this class and implement
    the run() method. This ensures consistent execution patterns
    across different workflow types.
    """

    def __init__(self, llm_client=None, **kwargs):
        """
        Initialize the workflow.

        Args:
            llm_client: LLM client instance for agent communication
            **kwargs: Additional configuration options
        """
        self.llm_client = llm_client
        self.config = kwargs
        self.swarm_client = None

        if llm_client:
            try:
                from swarm import Swarm

                self.swarm_client = Swarm(client=llm_client.get_client())
            except ImportError:
                pass

    @abstractmethod
    def run(self, topic: str, **kwargs) -> str:
        """
        Execute the workflow for the given topic.

        Args:
            topic: The topic to search and create newsletter about
            **kwargs: Additional runtime parameters

        Returns:
            Final newsletter content as string
        """
        pass

    def process_streaming_response(self, response: Any) -> str:
        """
        Process a streaming response from the swarm.

        Args:
            response: Streaming response object

        Returns:
            Accumulated content from the stream
        """
        content = ""
        last_sender = ""

        for chunk in response:
            if "sender" in chunk:
                last_sender = chunk["sender"]

            if "content" in chunk and chunk["content"] is not None:
                if not content and last_sender:
                    print(f"\033[94m{last_sender}:\033[0m", end=" ", flush=True)
                    last_sender = ""
                print(chunk["content"], end="", flush=True)
                content += chunk["content"]

            if "delim" in chunk and chunk["delim"] == "end" and content:
                print()
                content = ""

            if "response" in chunk:
                return chunk["response"]

        return content
