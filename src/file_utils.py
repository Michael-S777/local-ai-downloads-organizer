from __future__ import annotations

import shutil
from pathlib import Path


def safe_target_path(target_dir: Path, file_name: str) -> Path:
    target_path = target_dir / file_name
    if not target_path.exists():
        return target_path

    stem = Path(file_name).stem
    suffix = Path(file_name).suffix
    counter = 1
    while True:
        candidate = target_dir / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def move_file(file_path: Path, target_root: Path, category: str) -> Path:
    target_dir = target_root / category
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = safe_target_path(target_dir, file_path.name)
    shutil.move(str(file_path), str(destination))
    return destination
