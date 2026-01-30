"""
Multi-agent workflow implementation.

This workflow uses a 3-agent approach with triage:
1. Search Agent: Fetches news articles
2. Writer Agent: Writes newsletter draft
3. Editor Agent: Reviews and finalizes newsletter
4. Triage Agent: Orchestrates the workflow
"""

from typing import Any, Dict, Optional

from .base import BaseWorkflow
from ..agents.search_agent import SearchAgent
from ..agents.writer_agent import WriterAgent
from ..agents.editor_agent import EditorAgent
from ..agents.triage_agent import TriageAgent


class MultiAgentWorkflow(BaseWorkflow):
    """
    Multi-agent workflow for newsletter generation.

    This workflow provides more sophisticated processing:
    - Search Agent fetches news
    - Writer Agent drafts the newsletter
    - Editor Agent reviews and finalizes
    - Triage Agent orchestrates handoffs
    """

    def __init__(
        self, llm_client=None, search_provider=None, model: str = "llama3.2", **kwargs
    ):
        """
        Initialize the multi-agent workflow.

        Args:
            llm_client: LLM client instance
            search_provider: Search provider instance
            model: Model name to use for agents
            **kwargs: Additional configuration
        """
        super().__init__(llm_client, **kwargs)
        self.model = model

        # Create specialized agents
        self.search_agent = SearchAgent(
            name="Search Agent", model=model, search_provider=search_provider
        )

        self.writer_agent = WriterAgent(name="Writer Agent", model=model)

        self.editor_agent = EditorAgent(name="Editor Agent", model=model)

        # Create triage agent with references to all agents
        self.triage_agent = TriageAgent(
            name="Triage Agent",
            model=model,
            search_agent=self.search_agent,
            writer_agent=self.writer_agent,
            editor_agent=self.editor_agent,
        )

    def run(self, topic: str, **kwargs) -> str:
        """
        Execute the multi-agent workflow.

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

        print(f"Running Multi-Agent Workflow for topic: {topic}")

        # Start with triage agent
        messages = [
            {
                "role": "user",
                "content": f"Create a newsletter about: {topic}. Start by searching for recent news.",
            }
        ]

        current_agent = self.triage_agent.get_agent()
        max_iterations = 10
        iteration = 0
        final_newsletter = ""

        while iteration < max_iterations:
            iteration += 1
            print(f"\n[Iteration {iteration}] Current agent: {current_agent.name}")

            response = self.swarm_client.run(
                agent=current_agent, messages=messages, stream=stream, debug=debug
            )

            if stream:
                content = self.process_streaming_response(response)
            else:
                if response.messages:
                    content = response.messages[-1].get("content", "")
                    if content:
                        print(
                            f"\033[94m{current_agent.name}:\033[0m {content[:200]}..."
                        )
                else:
                    content = ""

            # Extend conversation history
            if not stream and response.messages:
                messages.extend(response.messages)
            elif stream and content:
                messages.append({"role": "assistant", "content": content})

            # Check if we should switch agents
            if not stream and hasattr(response, "agent"):
                new_agent = response.agent
                if new_agent != current_agent:
                    print(f"Switching to agent: {new_agent.name}")
                    current_agent = new_agent
                else:
                    # Same agent, check if workflow is complete
                    if current_agent.name == "Editor Agent":
                        final_newsletter = content
                        print("\nWorkflow complete!")
                        break
            else:
                # In streaming mode or final step, assume completion after editor
                if current_agent.name == "Editor Agent":
                    final_newsletter = content
                    print("\nWorkflow complete!")
                    break

                # Manual agent switching for non-streaming without automatic transfer
                if current_agent.name == "Triage Agent":
                    current_agent = self.search_agent.get_agent()
                    messages.append({"role": "user", "content": f"Search for: {topic}"})
                elif current_agent.name == "Search Agent":
                    current_agent = self.writer_agent.get_agent()
                    messages.append(
                        {
                            "role": "user",
                            "content": f"Write newsletter from these results:\n{content}",
                        }
                    )
                elif current_agent.name == "Writer Agent":
                    current_agent = self.editor_agent.get_agent()
                    messages.append(
                        {"role": "user", "content": f"Review and finalize:\n{content}"}
                    )

        return final_newsletter or content or "Error: Failed to generate newsletter."
