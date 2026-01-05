# AI Agent – Developer Utility Toolkit

A CLI-based AI agent built with LangChain and LangGraph for invoking developer utility tools via natural language.

## Features

This project provides a set of developer-oriented tools for:

- **Repository Analysis**: Analyze file structures and statistics
- **Text Processing**: Count lines, words, normalize whitespace, and dedent text
- **Data Extraction**: Extract emails and URLs from text
- **Validation**: Check JSON validity and regex pattern validation
- **JSON Formatting**: Pretty print JSON strings

## Requirements

- Python >= 3.12
- OpenAI API key

## Installation

1. Clone the repository:
```bash
git clone <repo-url>
cd AI_Agent
```

2. Install dependencies using `uv` (recommended) or `pip`:
```bash
# Using uv
uv sync

# Or using pip
pip install -r requirements.txt
```

3. Create a `.env` file in the project root and add your OpenAI API key:
```env
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the AI agent:
```bash
uv run main.py
```

Once started, you can issue tool-oriented commands in the terminal. Type `quit` to exit.

### Example Interactions

- Count the words in this text: Hello world
- Extract all emails from this document: [paste text]
- Analyze the file structure of /path/to/repository
- Check if this is valid JSON: {"key": "value"}
- Pretty print this JSON: [paste JSON]

## Available Tools

### `repo_file_stats`
Analyzes repository file structure and provides statistics about file counts by extension.

### `is_valid_json`
Validates whether a given text string is valid JSON.

### `is_valid_regex`
Checks if a regex pattern is syntactically valid.

### `count_lines`
Counts the number of lines in a given text.

### `count_words`
Counts the number of words in a given text.

### `extract_emails`
Extracts all email addresses from a text string.

### `normalize_whitespace`
Normalizes whitespace by trimming, collapsing multiple spaces, and removing extra newlines.

### `dedent_text`
Removes common leading spaces from multi-line text.

### `extract_urls`
Extracts unique URLs from a text string.

### `json_pretty`
Formats a JSON string with proper indentation and sorting.

## Project Structure

```
AI_Agent/
├── main.py                 # Main entry point
├── pyproject.toml          # Project configuration
├── README.md              # This file
└── src/
    └── devtool/
        └── tools/
            └── repo_stats.py  # Tool implementations
```

## Dependencies

- `langchain` - Core LangChain framework
- `langchain-openai` - OpenAI integration for LangChain
- `langgraph` - Graph-based agent orchestration
- `python-dotenv` - Environment variable management

## License
MIT

