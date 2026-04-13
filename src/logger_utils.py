from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable


def write_log(log_path: Path, rows: Iterable[dict]) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = log_path.exists()
    with open(log_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["file_name", "category", "reason", "source_path", "new_path", "mode"],
        )
        if not file_exists:
            writer.writeheader()
        writer.writerows(rows)
