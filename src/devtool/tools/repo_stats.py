from __future__ import annotations
from langchain.tools import tool
from pathlib import Path
import json
import re
import textwrap


@tool
def repo_file_stats(path: str):
    """Analyze repositoory file structure."""
    base = Path(path)
    
    if not base.exists():
        return {"error": "path_not_found"}

    if not base.is_dir():
        return {"error": "not_a_directory"}

    total_files = 0
    by_extension = {}

    skip_dirs = {".venv", "__pycache__"}
    
    for p in base.rglob("*"):
        if p.is_file():
            total_files += 1
            ext = p.suffix.lower() if p.suffix else "no_ext"
            by_extension[ext] = by_extension.get(ext, 0) + 1

    return {
        "total_files": total_files,
        "by_extension": by_extension
    }

@tool
def is_valid_json(text: str):
    """Check whether the given text is valid JSON."""

    try:
        json.loads(text)
        return{"valid": True}
    except json.JSONDecodeError:
        return{"valid": False}
    

@tool
def is_valid_regex(pattern: str) -> str:
    """Check wheter a regex pattern is valid""" 

    try:
        re.compile(pattern)
        return "The regex pattern is valid."
    except re.error as e:
        return f"The regex pattern is not valid: {e}"

@tool 
def count_lines(text: str) -> dict:
    """Count how mony line are in the given test."""
    lines = text.splitlines()
    return {"lines": len(lines)}

@tool
def count_words(text: str) -> str:
    """Count how many words are in the given text."""
    cleaned = text.strip()
    if not cleaned:
        return "The text contains 0 words."

    word_count = len(cleaned.split())
    return f"The text contains {word_count} words."

@tool
def extract_emails(text: str) -> dict:
    """Extract email adresses from the given text."""
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    emails = re.findall(pattern, text)

    unique = []
    for e in emails:
        if e not in unique:
            unique.append(e)

    return {"count": len(unique), "emails": unique}

@tool 
def normalize_whitespace(text: str) -> str:
    """Normalize whitespace: trim, collapse multiple spaces, and remove extra newlines."""
    text = text.strip()

    text = re.sub(r"\s+", " ", text)

    return text

@tool
def dedent_text(text: str) -> str:
    """Remove common leading spaces from a multi-line text."""

    return textwrap.dedent(text)

@tool
def extract_urls(text: str) -> dict:
    """Extract unique URLs from a text."""
    url_pattern = r'https?://[^\s"\'<>]+'
    found = re.findall(url_pattern, text)

    unique = sorted(set(found))
    return {"count": len(unique), "urls": unique}

@tool
def json_pretty(text: str) -> dict:
    """Pretty print a JSON string (or return an error message if not valid JSON)."""
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        return {  "ok": False, "error": "invalid_json", "message":str(e)  }
    
    pretty = json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True)
    return {"ok": True, "pretty": pretty}





