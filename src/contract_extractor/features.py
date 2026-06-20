"""Plain-text document extraction helpers."""
import re
from pathlib import Path

def read_text(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8", errors="ignore")

def extract_business_terms(text: str) -> dict[str, list[str]]:
    return {
        "dates": re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text),
        "amounts": re.findall(r"(?:EUR|€)\s?\d+(?:[.,]\d{2})?", text),
        "emails": re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text),
        "obligations": re.findall(r"(?i)\b(?:must|shall|required to)\b[^.]{0,120}", text),
    }
