from pathlib import Path

DEFAULT_SOURCE_DIR = Path.home() / "Downloads"
DEFAULT_LOG_PATH = Path("logs") / "organizer_log.csv"

DEFAULT_MODEL = "llama3.2"
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_TIMEOUT_SECONDS = 45

CATEGORIES = [
    "Documents", "Images", "Archives", "Installers", "Spreadsheets",
    "Code", "Research", "Job_Applications", "Invoices", "Audio", "Video", "Other",
]

EXTENSION_MAP = {
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents", ".txt": "Documents",
    ".ppt": "Documents", ".pptx": "Documents", ".rtf": "Documents",
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
    ".bmp": "Images", ".webp": "Images", ".svg": "Images",
    ".csv": "Spreadsheets", ".xlsx": "Spreadsheets", ".xls": "Spreadsheets",
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives", ".gz": "Archives",
    ".exe": "Installers", ".msi": "Installers", ".dmg": "Installers", ".pkg": "Installers",
    ".py": "Code", ".ipynb": "Code", ".sql": "Code", ".js": "Code", ".ts": "Code",
    ".html": "Code", ".css": "Code", ".json": "Code", ".java": "Code", ".cpp": "Code", ".c": "Code",
    ".mp3": "Audio", ".wav": "Audio", ".m4a": "Audio",
    ".mp4": "Video", ".mov": "Video", ".avi": "Video", ".mkv": "Video",
}

KEYWORD_MAP = {
    "invoice": "Invoices", "receipt": "Invoices", "payment": "Invoices", "bill": "Invoices",
    "cv": "Job_Applications", "resume": "Job_Applications", "cover letter": "Job_Applications",
    "job": "Job_Applications", "application": "Job_Applications",
    "paper": "Research", "research": "Research", "thesis": "Research",
    "survey": "Research", "experiment": "Research", "dataset": "Research",
}
