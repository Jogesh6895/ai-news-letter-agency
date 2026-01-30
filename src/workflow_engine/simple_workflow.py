"""
Simple workflow implementation.

This workflow uses a 2-agent approach:
1. Search Agent: Fetches news articles
2. Editor Agent: Edits and formats articles for publishing
"""

from typing import Any, Dict, Optional

from .base import BaseWorkflow
from ..agents.search_agent import SearchAgent
from ..agents.editor_agent import EditorAgent


class SimpleWorkflow(BaseWorkflow):
    """
    Simple 2-agent workflow for newsletter generation.

    This workflow is straightforward and efficient:
    - Search Agent fetches news
    - Editor Agent formats it for publication
    """

    def __init__(
        self, llm_client=None, search_provider=None, model: str = "llama3.2", **kwargs
    ):
        """
        Initialize the simple workflow.

        Args:
            llm_client: LLM client instance
            search_provider: Search provider instance
            model: Model name to use for agents
            **kwargs: Additional configuration
        """
        super().__init__(llm_client, **kwargs)
        self.model = model

        # Create agents
        self.search_agent = SearchAgent(
            name="News Assistant", model=model, search_provider=search_provider
        )

        self.editor_agent = EditorAgent(name="Editor Assistant", model=model)

    def run(self, topic: str, **kwargs) -> str:
        """
        Execute the simple workflow.

        Args:
            topic: The topic to search for
            **kwargs: Additional parameters (stream, debug)

        Returns:
            Final edited newsletter
        """
        if not self.swarm_client:
            raise RuntimeError("Swarm client not initialized. LLM client required.")

        stream = kwargs.get("stream", False)
        debug = kwargs.get("debug", False)

        print(f"Running Simple Workflow for topic: {topic}")

        # Step 1: Fetch news using Search Agent
        print("\n[Step 1] Searching for news...")
        search_response = self.swarm_client.run(
            agent=self.search_agent.get_agent(),
            messages=[
                {"role": "user", "content": f"Find recent news articles about: {topic}"}
            ],
            stream=stream,
            debug=debug,
        )

        if stream:
            raw_news = self.process_streaming_response(search_response)
        else:
            raw_news = (
                search_response.messages[-1]["content"]
                if search_response.messages
                else ""
            )
            if raw_news:
                print(f"\033[94m{self.search_agent.name}:\033[0m {raw_news[:200]}...")

        if not raw_news:
            return "Error: No news found for the given topic."

        # Step 2: Edit news using Editor Agent
        print("\n[Step 2] Editing newsletter...")
        edit_response = self.swarm_client.run(
            agent=self.editor_agent.get_agent(),
            messages=[
                {
                    "role": "user",
                    "content": f"Format these news articles into a publication-ready newsletter:\n\n{raw_news}",
                }
            ],
            stream=stream,
            debug=debug,
        )

        if stream:
            final_newsletter = self.process_streaming_response(edit_response)
        else:
            final_newsletter = (
                edit_response.messages[-1]["content"] if edit_response.messages else ""
            )
            if final_newsletter:
                print(f"\033[94m{self.editor_agent.name}:\033[0m Newsletter ready!")

        return final_newsletter or "Error: Failed to generate newsletter."
