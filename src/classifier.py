from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from config.settings import EXTENSION_MAP, KEYWORD_MAP
from src.llm_client import classify_with_ollama


@dataclass
class FileDecision:
    file_name: str
    category: str
    reason: str


def classify_file(file_path: Path, model: Optional[str] = None) -> FileDecision:
    suffix = file_path.suffix.lower()
    file_name_lower = file_path.name.lower()

    if suffix in EXTENSION_MAP:
        return FileDecision(file_name=file_path.name, category=EXTENSION_MAP[suffix], reason=f"extension:{suffix}")

    for keyword, category in KEYWORD_MAP.items():
        if keyword in file_name_lower:
            return FileDecision(file_name=file_path.name, category=category, reason=f"keyword:{keyword}")

    try:
        category = classify_with_ollama(
            file_name=file_path.name,
            extension=suffix,
            parent_folder=file_path.parent.name,
            model=model,
        )
        return FileDecision(file_name=file_path.name, category=category, reason="llm:ollama")
    except Exception as exc:
        return FileDecision(file_name=file_path.name, category="Other", reason=f"fallback:{type(exc).__name__}")
