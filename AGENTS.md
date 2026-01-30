# AGENTS.md - Project Conventions

This document contains conventions, guidelines, and important information for AI agents working on this project.

## Project Overview

This is an AI Newsletter Generator that creates newsletters by:
1. Searching for news articles on given topics
2. Writing newsletter drafts from search results
3. Reviewing and editing the final newsletter

## Code Conventions

### Python Style
- Use PEP 8 style guide
- Use type hints where appropriate
- Maximum line length: 100 characters
- Use docstrings for all public functions and classes

### Imports
Order imports as follows:
1. Standard library imports
2. Third-party library imports
3. Local application imports (alphabetically)

Example:
```python
import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv

from src.agents.base import BaseAgent
from src.search_providers.base import BaseSearchProvider
```

### Error Handling
- Always use try-except blocks for external API calls
- Log errors appropriately
- Return sensible defaults on failure (e.g., empty list)

### Comments
- Use inline comments sparingly, only for complex logic
- Use docstrings to explain function purpose
- Keep comments up-to-date when code changes

## Project Structure Rules

### Adding New Search Providers
1. Create a new file in `src/search_providers/`
2. Inherit from `BaseSearchProvider`
3. Implement the `search()` method
4. Register in `config.py`

### Adding New LLM Clients
1. Create a new file in `src/llm_clients/`
2. Inherit from `BaseLLMClient`
3. Implement required methods
4. Register in `config.py`

### Adding New Agents
1. Create a new file in `src/agents/`
2. Inherit from `BaseAgent`
3. Define agent instructions and functions
4. Register in the appropriate workflow

## Configuration

All configuration is environment-based:
- No hardcoded API keys or secrets
- Use `.env` file for local development
- Environment variables for production

## Testing

When testing:
1. Test with mock data where possible
2. Never commit real API keys
3. Test all workflow modes
4. Verify file I/O operations

## Common Tasks

### Adding a New Search Provider
```
1. Create src/search_providers/new_provider.py
2. Implement BaseSearchProvider interface
3. Add configuration options to config.py
4. Update README.md with usage instructions
```

### Adding a New Workflow Mode
```
1. Create src/workflow_engine/new_workflow.py
2. Inherit from BaseWorkflow
3. Implement run() method
4. Register in main.py CLI options
```

### Modifying Agent Instructions
```
1. Edit the appropriate agent file in src/agents/
2. Update instructions string
3. Test the workflow
4. Document changes in commit message
```

## Important Notes

- Never expose API keys or credentials in code
- Always validate user input before processing
- Handle file I/O errors gracefully
- Keep the codebase modular for easy extension
- Document any breaking changes

## Dependencies

Key dependencies and their purposes:
- `swarm`: Multi-agent orchestration framework
- `openai`: OpenAI-compatible API client (used with Ollama)
- `duckduckgo-search`: Free web search
- `tavily-python`: Advanced search API
- `python-dotenv`: Environment variable management

## Known Limitations

- Ollama must be running locally on the configured port
- Tavily API requires an API key
- DuckDuckGo search may have rate limits
- Output files overwrite existing files with same name
