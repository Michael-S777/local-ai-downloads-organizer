from __future__ import annotations

import requests
from typing import Optional

from config.settings import CATEGORIES, DEFAULT_MODEL, OLLAMA_TIMEOUT_SECONDS, OLLAMA_URL


def build_prompt(file_name: str, extension: str, parent_folder: str) -> str:
    category_text = ", ".join(CATEGORIES)
    return f'''Classify the file into exactly one category from this list:
{category_text}

Rules:
- Return only the category name.
- Do not explain your answer.
- If uncertain, return Other.
- Use the filename, file extension, and parent folder name.

Filename: {file_name}
Extension: {extension or "none"}
Parent folder: {parent_folder or "unknown"}'''


def classify_with_ollama(file_name: str, extension: str, parent_folder: str, model: Optional[str] = None) -> str:
    prompt = build_prompt(file_name=file_name, extension=extension, parent_folder=parent_folder)
    payload = {"model": model or DEFAULT_MODEL, "prompt": prompt, "stream": False}
    response = requests.post(OLLAMA_URL, json=payload, timeout=OLLAMA_TIMEOUT_SECONDS)
    response.raise_for_status()
    text = response.json().get("response", "").strip()

    allowed = set(CATEGORIES)
    if text not in allowed:
        return "Other"
    return text
