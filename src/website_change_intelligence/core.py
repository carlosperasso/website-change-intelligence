from __future__ import annotations

import difflib
import re
from dataclasses import asdict, dataclass
from html.parser import HTMLParser


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self._ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self._ignored += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self._ignored:
            self._ignored -= 1

    def handle_data(self, data):
        if not self._ignored:
            value = " ".join(data.split())
            if value:
                self.parts.append(value)


PRICE = re.compile(r"(?:[$€£]\s?\d[\d.,]*|\b\d[\d.,]*\s?(?:USD|EUR|GBP)\b)", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"\+?\d[\d ()-]{7,}\d")


@dataclass(frozen=True)
class ChangeReport:
    classification: str
    severity: str
    similarity: float
    added: tuple[str, ...]
    removed: tuple[str, ...]
    old_prices: tuple[str, ...]
    new_prices: tuple[str, ...]
    contact_changed: bool
    critical_removed: tuple[str, ...]

    def to_dict(self) -> dict:
        data = asdict(self)
        for key in ("added", "removed", "old_prices", "new_prices", "critical_removed"):
            data[key] = list(data[key])
        return data


def visible_text(html: str) -> str:
    parser = TextExtractor()
    parser.feed(html)
    return "\n".join(parser.parts)


def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def compare_snapshots(old_html: str, new_html: str, critical_headings: tuple[str, ...] = ()) -> ChangeReport:
    old = visible_text(old_html)
    new = visible_text(new_html)
    old_lines, new_lines = _lines(old), _lines(new)
    matcher = difflib.SequenceMatcher(a=old_lines, b=new_lines)
    added: list[str] = []
    removed: list[str] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in {"insert", "replace"}:
            added.extend(new_lines[j1:j2])
        if tag in {"delete", "replace"}:
            removed.extend(old_lines[i1:i2])

    old_prices = tuple(PRICE.findall(old))
    new_prices = tuple(PRICE.findall(new))
    old_contacts = set(EMAIL.findall(old)) | set(PHONE.findall(old))
    new_contacts = set(EMAIL.findall(new)) | set(PHONE.findall(new))
    critical_removed = tuple(heading for heading in critical_headings if heading.lower() in old.lower() and heading.lower() not in new.lower())

    if old_lines == new_lines:
        classification, severity = "NO_MEANINGFUL_CHANGE", "none"
    elif critical_removed:
        classification, severity = "CRITICAL_SECTION_REMOVED", "critical"
    elif old_prices != new_prices:
        classification, severity = "PRICE_CHANGED", "high"
    elif old_contacts != new_contacts:
        classification, severity = "CONTACT_CHANGED", "medium"
    else:
        classification = "CONTENT_UPDATED"
        severity = "medium" if matcher.ratio() < 0.75 else "low"

    return ChangeReport(classification, severity, round(matcher.ratio(), 3), tuple(added), tuple(removed), old_prices, new_prices, old_contacts != new_contacts, critical_removed)
