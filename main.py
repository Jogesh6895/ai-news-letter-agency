"""
AI Newsletter Generator - CLI Entry Point

This is the main entry point for the AI Newsletter Generator application.
It provides a command-line interface with runtime mode switching capabilities,
allowing users to choose search providers, LLM providers, and workflow modes.

Usage:
    python main.py [options]

Examples:
    # Run with defaults (DuckDuckGo + Ollama, simple workflow)
    python main.py

    # Use Tavily search with multi-agent workflow
    python main.py --search-provider tavily --workflow multi-agent

    # Read topics from file and save output
    python main.py --input-file topics.json --output-file newsletter.md
"""

import argparse
import sys
from typing import Optional

# Import configuration
from config import config

# Import search providers
from src.search_providers.duckduckgo_provider import DuckDuckGoSearchProvider
from src.search_providers.tavily_provider import TavilySearchProvider

# Import LLM clients
from src.llm_clients.ollama_client import OllamaClient

# Import workflows
from src.workflow_engine.simple_workflow import SimpleWorkflow
from src.workflow_engine.multi_agent_workflow import MultiAgentWorkflow

# Import output manager
from src.output_manager.manager import OutputManager


def parse_arguments():
    """
    Parse command-line arguments.

    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description="AI Newsletter Generator - Generate newsletters from news articles",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                                    # Run with defaults
  %(prog)s --search-provider tavily          # Use Tavily search
  %(prog)s --workflow multi-agent            # Use multi-agent workflow
  %(prog)s --topic "Artificial Intelligence" # Specify topic directly
  %(prog)s --input-file topics.json          # Read topics from file
  %(prog)s --output-file output.md           # Save to file
        """,
    )

    # Search provider options
    parser.add_argument(
        "--search-provider",
        type=str,
        choices=["duckduckgo", "tavily"],
        default=None,
        help="Search provider to use (default: from env or duckduckgo)",
    )

    # LLM provider options
    parser.add_argument(
        "--llm-provider",
        type=str,
        choices=["ollama"],
        default=None,
        help="LLM provider to use (default: from env or ollama)",
    )

    # Workflow options
    parser.add_argument(
        "--workflow",
        type=str,
        choices=["simple", "multi-agent"],
        default=None,
        help="Workflow mode to use (default: from env or simple)",
    )

    # Model options
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Model name to use (default: from env or llama3.2)",
    )

    # Input/Output options
    parser.add_argument(
        "--input-file", type=str, help="Input file with topics (JSON or TXT format)"
    )

    parser.add_argument(
        "--output-file", type=str, help="Output file to save newsletter"
    )

    parser.add_argument(
        "--topic", type=str, help="Topic to search for (if not using input file)"
    )

    # Runtime options
    parser.add_argument(
        "--interactive", action="store_true", help="Run in interactive mode"
    )

    parser.add_argument("--stream", action="store_true", help="Enable streaming output")

    parser.add_argument("--debug", action="store_true", help="Enable debug mode")

    parser.add_argument(
        "--list-providers",
        action="store_true",
        help="List available providers and exit",
    )

    return parser.parse_args()


def setup_providers(args) -> tuple:
    """
    Setup and initialize providers based on arguments.

    Args:
        args: Parsed command-line arguments

    Returns:
        Tuple of (search_provider, llm_client)
    """
    # Determine which providers to use
    search_provider_name = args.search_provider or config.default_search_provider
    llm_provider_name = args.llm_provider or config.default_llm_provider
    model = args.model or config.default_model

    print(f"Using search provider: {search_provider_name}")
    print(f"Using LLM provider: {llm_provider_name}")
    print(f"Using model: {model}")

    # Initialize search provider
    if search_provider_name == "duckduckgo":
        search_provider = DuckDuckGoSearchProvider()
    elif search_provider_name == "tavily":
        if not config.tavily_api_key:
            print(
                "Error: Tavily API key not configured. Set TVLY_API_KEY in .env file."
            )
            sys.exit(1)
        search_provider = TavilySearchProvider(api_key=config.tavily_api_key)
    else:
        print(f"Error: Unknown search provider: {search_provider_name}")
        sys.exit(1)

    # Initialize LLM client
    if llm_provider_name == "ollama":
        llm_client = OllamaClient(
            base_url=config.ollama_base_url, api_key="ollama", model=model
        )
    else:
        print(f"Error: Unknown LLM provider: {llm_provider_name}")
        sys.exit(1)

    return search_provider, llm_client


def setup_workflow(args, search_provider, llm_client) -> object:
    """
    Setup workflow based on arguments.

    Args:
        args: Parsed command-line arguments
        search_provider: Initialized search provider
        llm_client: Initialized LLM client

    Returns:
        Workflow instance
    """
    workflow_name = args.workflow or config.default_workflow
    model = args.model or config.default_model

    print(f"Using workflow: {workflow_name}")

    if workflow_name == "simple":
        return SimpleWorkflow(
            llm_client=llm_client, search_provider=search_provider, model=model
        )
    elif workflow_name == "multi-agent":
        return MultiAgentWorkflow(
            llm_client=llm_client, search_provider=search_provider, model=model
        )
    else:
        print(f"Error: Unknown workflow: {workflow_name}")
        sys.exit(1)


def get_topics(args) -> list:
    """
    Get topics from input file or command line argument.

    Args:
        args: Parsed command-line arguments

    Returns:
        List of topic strings
    """
    output_manager = OutputManager(config.input_dir, config.output_dir)

    if args.input_file:
        try:
            topics = output_manager.read_topics_from_file(args.input_file)
            print(f"Loaded {len(topics)} topics from {args.input_file}")
            return topics
        except Exception as e:
            print(f"Error reading input file: {e}")
            sys.exit(1)
    elif args.topic:
        return [args.topic]
    else:
        # Interactive mode - ask user for topic
        print("\nNo topic specified. Enter a topic to search for:")
        topic = input("> ").strip()
        if not topic:
            print("No topic provided. Exiting.")
            sys.exit(0)
        return [topic]


def run_newsletter_generation(args, workflow, topics: list) -> str:
    """
    Run newsletter generation for the given topics.

    Args:
        args: Parsed command-line arguments
        workflow: Initialized workflow
        topics: List of topics to generate newsletters for

    Returns:
        Generated newsletter content
    """
    newsletters = []

    for i, topic in enumerate(topics, 1):
        print(f"\n{'=' * 60}")
        print(f"Processing topic {i}/{len(topics)}: {topic}")
        print(f"{'=' * 60}")

        try:
            newsletter = workflow.run(topic=topic, stream=args.stream, debug=args.debug)
            newsletters.append(f"\n\n## Newsletter: {topic}\n\n{newsletter}")
        except Exception as e:
            print(f"Error generating newsletter for '{topic}': {e}")
            if args.debug:
                import traceback

                traceback.print_exc()
            continue

    return "\n".join(newsletters)


def main():
    """Main entry point for the CLI."""
    print("AI Newsletter Generator")
    print("=" * 60)

    # Parse arguments
    args = parse_arguments()

    # List providers if requested
    if args.list_providers:
        print("\nAvailable Search Providers:")
        print("  - duckduckgo: Free web search using DuckDuckGo")
        print("  - tavily: Advanced search using Tavily API (requires API key)")
        print("\nAvailable LLM Providers:")
        print("  - ollama: Local LLM using Ollama")
        print("\nAvailable Workflows:")
        print("  - simple: 2-agent workflow (Search -> Editor)")
        print("  - multi-agent: 3-agent workflow (Search -> Writer -> Editor)")
        return

    # Validate configuration
    issues = config.validate()
    if issues:
        print("\nConfiguration Issues:")
        for issue in issues:
            print(f"  - {issue}")
        print("\nPlease fix these issues and try again.")
        sys.exit(1)

    # Setup providers
    search_provider, llm_client = setup_providers(args)

    # Setup workflow
    workflow = setup_workflow(args, search_provider, llm_client)

    # Get topics
    topics = get_topics(args)

    # Generate newsletters
    combined_newsletter = run_newsletter_generation(args, workflow, topics)

    # Output results
    if args.output_file:
        output_manager = OutputManager(config.input_dir, config.output_dir)
        output_path = output_manager.write_newsletter(
            combined_newsletter, filename=args.output_file
        )
        print(f"\n{'=' * 60}")
        print(f"Newsletter saved to: {output_path}")
    else:
        print("\n" + "=" * 60)
        print("Generated Newsletter:")
        print("=" * 60)
        print(combined_newsletter)

    print("\nDone!")


if __name__ == "__main__":
    main()
