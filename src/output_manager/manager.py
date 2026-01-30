"""
Output manager for file I/O operations.

This module handles all file input and output operations,
including reading topics from files and saving newsletters to files.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


class OutputManager:
    """
    Manager for file input and output operations.

    This class handles:
    - Reading topics from input files (JSON, TXT)
    - Writing newsletters to output files
    - Managing output directories
    """

    def __init__(self, input_dir: str = "input_data", output_dir: str = "output_data"):
        """
        Initialize the output manager.

        Args:
            input_dir: Directory for input files
            output_dir: Directory for output files
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)

        # Ensure directories exist
        self.input_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def read_topics_from_file(self, filename: str) -> List[str]:
        """
        Read topics from an input file.

        Supports JSON and TXT formats:
        - JSON: {"topics": ["topic1", "topic2"]}
        - TXT: One topic per line

        Args:
            filename: Name of the input file

        Returns:
            List of topic strings

        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file format is invalid
        """
        filepath = self.input_dir / filename

        if not filepath.exists():
            raise FileNotFoundError(f"Input file not found: {filepath}")

        # Read based on file extension
        if filepath.suffix.lower() == ".json":
            return self._read_json_topics(filepath)
        elif filepath.suffix.lower() in [".txt", ".text", ""]:
            return self._read_txt_topics(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath.suffix}")

    def _read_json_topics(self, filepath: Path) -> List[str]:
        """Read topics from JSON file."""
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, dict) and "topics" in data:
            return data["topics"]
        elif isinstance(data, list):
            return data
        else:
            raise ValueError("JSON file must contain a 'topics' list or be a list")

    def _read_txt_topics(self, filepath: Path) -> List[str]:
        """Read topics from text file."""
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Filter out empty lines and comments
        topics = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith("#"):
                topics.append(line)

        return topics

    def write_newsletter(
        self, content: str, filename: Optional[str] = None, format: str = "markdown"
    ) -> str:
        """
        Write a newsletter to the output directory.

        Args:
            content: Newsletter content to write
            filename: Output filename (auto-generated if not provided)
            format: Output format (markdown, txt, json)

        Returns:
            Path to the written file
        """
        if filename is None:
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"newsletter_{timestamp}.{format}"

        filepath = self.output_dir / filename

        # Write content based on format
        if format.lower() in ["md", "markdown"]:
            self._write_markdown(filepath, content)
        elif format.lower() == "txt":
            self._write_txt(filepath, content)
        elif format.lower() == "json":
            self._write_json(filepath, content)
        else:
            # Default to plain text
            self._write_txt(filepath, content)

        print(f"Newsletter saved to: {filepath}")
        return str(filepath)

    def _write_markdown(self, filepath: Path, content: str):
        """Write content as Markdown file."""
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    def _write_txt(self, filepath: Path, content: str):
        """Write content as plain text file."""
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    def _write_json(self, filepath: Path, content: str):
        """Write content as JSON file."""
        data = {"newsletter": content, "generated_at": datetime.now().isoformat()}
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def list_input_files(self) -> List[str]:
        """List all available input files."""
        files = []
        for ext in ["*.json", "*.txt"]:
            files.extend([f.name for f in self.input_dir.glob(ext)])
        return sorted(files)

    def list_output_files(self) -> List[str]:
        """List all generated output files."""
        return sorted([f.name for f in self.output_dir.glob("*") if f.is_file()])
