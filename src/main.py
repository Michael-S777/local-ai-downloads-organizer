from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from config.settings import DEFAULT_LOG_PATH, DEFAULT_MODEL, DEFAULT_SOURCE_DIR
from src.classifier import classify_file
from src.file_utils import move_file
from src.logger_utils import write_log


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Organize a Downloads folder using rules and a local open-source LLM.")
    parser.add_argument("--source", type=str, default=str(DEFAULT_SOURCE_DIR), help="Folder to organize")
    parser.add_argument("--model", type=str, default=DEFAULT_MODEL, help="Ollama model name")
    parser.add_argument("--dry-run", action="store_true", help="Preview file moves without actually moving them")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source_dir = Path(args.source).expanduser().resolve()
    log_rows: list[dict] = []

    if not source_dir.exists():
        raise FileNotFoundError(f"Source folder does not exist: {source_dir}")

    print("=" * 80)
    print(f"ORGANIZING: {source_dir}")
    print(f"MODEL: {args.model}")
    print(f"MODE: {'DRY RUN' if args.dry_run else 'MOVE FILES'}")
    print("=" * 80)

    for item in source_dir.iterdir():
        if not item.is_file():
            continue

        decision = classify_file(item, model=args.model)

        if args.dry_run:
            new_path = source_dir / decision.category / item.name
            print(f"[PREVIEW] {item.name} -> {decision.category} ({decision.reason})")
            mode = "dry_run"
        else:
            new_path = move_file(item, source_dir, decision.category)
            print(f"[MOVED] {item.name} -> {decision.category} ({decision.reason})")
            mode = "move"

        log_rows.append(
            {
                "file_name": item.name,
                "category": decision.category,
                "reason": decision.reason,
                "source_path": str(item),
                "new_path": str(new_path),
                "mode": mode,
            }
        )

    if log_rows:
        write_log(DEFAULT_LOG_PATH, log_rows)
        print(f"\nLogged {len(log_rows)} actions to {DEFAULT_LOG_PATH}")
    else:
        print("No files found to organize.")


if __name__ == "__main__":
    main()
