from __future__ import annotations

import csv
import json
import re
from email import policy
from email.parser import BytesParser
from pathlib import Path
from typing import Protocol

import docx
import fitz
from pptx import Presentation


class Parser(Protocol):
    def parse(self, path: Path) -> str: ...


class TextParser:
    def parse(self, path: Path) -> str:
        return path.read_text(encoding="utf-8", errors="ignore")


class MarkdownParser(TextParser):
    pass


class LatexParser:
    def parse(self, path: Path) -> str:
        raw = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = re.sub(r"\\\\(label|cite|ref)\{[^}]*\}", "", raw)
        return re.sub(r"\\\w+", "", cleaned)


class PdfParser:
    def parse(self, path: Path) -> str:
        parts: list[str] = []
        with fitz.open(path) as pdf:
            for page in pdf:
                parts.append(page.get_text("text"))
        return "\n".join(parts)


class DocxParser:
    def parse(self, path: Path) -> str:
        d = docx.Document(path)
        return "\n".join(p.text for p in d.paragraphs if p.text.strip())


class PptxParser:
    def parse(self, path: Path) -> str:
        prs = Presentation(str(path))
        out: list[str] = []
        for i, slide in enumerate(prs.slides, 1):
            out.append(f"# Slide {i}")
            for shape in slide.shapes:
                txt = getattr(shape, "text", "")
                if txt:
                    out.append(txt)
        return "\n".join(out)


class NotebookParser:
    def parse(self, path: Path) -> str:
        obj = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
        lines: list[str] = []
        for c in obj.get("cells", []):
            prefix = "## markdown" if c.get("cell_type") == "markdown" else "## code"
            lines.append(prefix)
            lines.extend(c.get("source", []))
        return "\n".join(lines)


class CsvParser:
    def parse(self, path: Path) -> str:
        rows: list[str] = []
        with path.open("r", encoding="utf-8", errors="ignore") as f:
            reader = csv.reader(f)
            for i, row in enumerate(reader):
                rows.append(f"row_{i}: " + " | ".join(row))
        return "\n".join(rows)


class EmlParser:
    def parse(self, path: Path) -> str:
        with path.open("rb") as f:
            msg = BytesParser(policy=policy.default).parse(f)
        body = msg.get_body(preferencelist=("plain",))
        body_text = body.get_content() if body else ""
        headers = [f"Subject: {msg.get('subject', '')}", f"From: {msg.get('from', '')}"]
        return "\n".join(headers + [body_text])


class ParserRouter:
    def __init__(self) -> None:
        self._map: dict[str, Parser] = {
            ".txt": TextParser(),
            ".md": MarkdownParser(),
            ".markdown": MarkdownParser(),
            ".tex": LatexParser(),
            ".pdf": PdfParser(),
            ".docx": DocxParser(),
            ".pptx": PptxParser(),
            ".ipynb": NotebookParser(),
            ".csv": CsvParser(),
            ".eml": EmlParser(),
        }

    def parse(self, path: Path) -> str:
        ext = path.suffix.lower()
        if ext not in self._map:
            raise ValueError(f"Unsupported extension: {ext}")
        return self._map[ext].parse(path)
