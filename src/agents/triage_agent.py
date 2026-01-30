"""
Triage Agent implementation.

This agent acts as an orchestrator in multi-agent workflows,
determining which agent should handle the current task.
"""

from typing import Any, Callable, Dict, List, Optional

from .base import BaseAgent


class TriageAgent(BaseAgent):
    """
    Agent for orchestrating multi-agent workflows.

    This agent determines which specialized agent should handle
    the current task and manages handoffs between agents.
    """

    def __init__(
        self,
        name: str = "Triage Agent",
        model: Optional[str] = None,
        search_agent=None,
        writer_agent=None,
        editor_agent=None,
        **kwargs,
    ):
        """
        Initialize the Triage Agent.

        Args:
            name: Agent name
            model: Model name to use
            search_agent: Search agent instance
            writer_agent: Writer agent instance
            editor_agent: Editor agent instance
            **kwargs: Additional configuration
        """
        super().__init__(name, model, **kwargs)
        self.search_agent = search_agent
        self.writer_agent = writer_agent
        self.editor_agent = editor_agent

    def get_instructions(self) -> str:
        """
        Get instructions for the Triage Agent.

        Returns:
            Instruction string defining the agent's role
        """
        return """You are a workflow orchestrator. Your role is to:
1. Determine the appropriate agent based on the task at hand.
2. Transfer control to the correct agent for each phase of the workflow.
3. If the task is to search for news, transfer to the Search Agent.
4. If the task is to write a newsletter, transfer to the Writer Agent.
5. If the task is to review the newsletter, transfer to the Editor Agent.

Always ensure the workflow progresses logically from search → write → edit.
"""

    def get_functions(self) -> List[Callable]:
        """
        Get available functions for the Triage Agent.

        Returns:
            List of transfer functions to other agents
        """
        functions = []

        if self.search_agent:

            def transfer_to_search():
                """Transfer control to the Search Agent."""
                return self.search_agent.get_agent()

            functions.append(transfer_to_search)

        if self.writer_agent:

            def transfer_to_writer():
                """Transfer control to the Writer Agent."""
                return self.writer_agent.get_agent()

            functions.append(transfer_to_writer)

        if self.editor_agent:

            def transfer_to_editor():
                """Transfer control to the Editor Agent."""
                return self.editor_agent.get_agent()

            functions.append(transfer_to_editor)

        return functions
