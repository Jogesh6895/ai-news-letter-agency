# AI Newsletter Generator

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Swarm](https://img.shields.io/badge/Swarm-Multi--Agent%20Framework-412991?logo=openai&logoColor=white)](https://github.com/openai/swarm)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000?logo=ollama&logoColor=white)](https://ollama.com/)
[![OpenAI Compatible](https://img.shields.io/badge/OpenAI-Compatible-412991?logo=openai&logoColor=white)](https://platform.openai.com/)
[![DuckDuckGo](https://img.shields.io/badge/DuckDuckGo-Search-DE5833?logo=duckduckgo&logoColor=white)](https://duckduckgo.com/)
[![Tavily](https://img.shields.io/badge/Tavily-Search%20API-FF6B6B)](https://tavily.com/)
[![Multi-Agent](https://img.shields.io/badge/AI-Multi--Agent%20System-success)](https://github.com/openai/swarm)
[![CLI](https://img.shields.io/badge/Interface-CLI-4ECDC4?logo=windowsterminal&logoColor=white)]()
[![Newsletter](https://img.shields.io/badge/Type-AI%20Newsletter-orange)]()
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-blueviolet)](AGENTS.md)

A modular, extensible AI-powered newsletter generation system with support for multiple search providers and LLM backends.

## Features

- **Multiple Search Providers**: DuckDuckGo (free) and Tavily (API-based)
- **Multiple LLM Providers**: Ollama (local) with extensibility for OpenAI
- **Flexible Workflows**: 2-agent (News → Editor) or 3-agent (Search → Writer → Editor) workflows
- **CLI Interface**: Command-line interface with runtime mode switching
- **File I/O Support**: Read topics from files, write newsletters to output
- **Environment-based Configuration**: No hardcoded secrets or credentials

## Project Structure

```
ai_news_letter_agency/
├── src/
│   ├── search_providers/     # Search provider implementations
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── duckduckgo_provider.py
│   │   └── tavily_provider.py
│   ├── llm_clients/          # LLM client implementations
│   │   ├── __init__.py
│   │   ├── base.py
│   │   └── ollama_client.py
│   ├── agents/               # AI agent definitions
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── search_agent.py
│   │   ├── writer_agent.py
│   │   ├── editor_agent.py
│   │   └── triage_agent.py
│   ├── workflow_engine/      # Workflow orchestration
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── simple_workflow.py
│   │   └── multi_agent_workflow.py
│   └── output_manager/       # File I/O management
│       ├── __init__.py
│       └── manager.py
├── input_data/               # Input directory for topics
│   └── example_topics.json
├── main.py                   # CLI entry point
├── config.py                 # Configuration management
├── .env.example              # Example environment variables
├── .gitignore
├── requirements.txt
├── LICENSE
├── README.md
└── AGENTS.md
```

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Copy the environment template and configure:
```bash
cp .env.example .env
# Edit .env with your settings
```

## Usage

### Basic Usage

```bash
# Run with default settings (DuckDuckGo + Ollama, simple workflow)
python main.py

# Run with specific search provider
python main.py --search-provider tavily

# Run with specific workflow mode
python main.py --workflow simple
python main.py --workflow multi-agent

# Read topics from file
python main.py --input-file input_data/topics.json

# Save output to file
python main.py --output-file output_data/newsletter.md
```

### CLI Options

- `--search-provider`: Choose search provider (`duckduckgo` or `tavily`)
- `--llm-provider`: Choose LLM provider (`ollama`)
- `--workflow`: Choose workflow mode (`simple` or `multi-agent`)
- `--input-file`: Path to input file with topics
- `--output-file`: Path to output file for newsletter
- `--model`: Model name (default: `llama3.2`)
- `--topic`: Topic to search for (if not using input file)
- `--interactive`: Run in interactive mode

### Environment Variables

Create a `.env` file with the following variables:

```env
# Required for Tavily search
TVLY_API_KEY=your_tavily_api_key_here

# Ollama configuration
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=llama3.2

# Default settings
DEFAULT_SEARCH_PROVIDER=duckduckgo
DEFAULT_WORKFLOW=simple
```

## Workflow Modes

### Simple Workflow (2-agent)
- **News Agent**: Fetches news articles
- **Editor Agent**: Edits and formats articles for publishing

### Multi-Agent Workflow (3-agent)
- **Search Agent**: Searches for news articles
- **Writer Agent**: Writes newsletter draft with article details
- **Editor Agent**: Reviews and refines the newsletter
- **Triage Agent**: Orchestrates the workflow

## Input File Format

Create a JSON file in `input_data/`:

```json
{
  "topics": [
    "Artificial Intelligence",
    "Machine Learning",
    "Climate Change"
  ]
}
```

Or a text file with one topic per line:

```
Artificial Intelligence
Machine Learning
Climate Change
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
