#!/usr/bin/env python3
"""Extract the Word-based ten-year notes archive into browser-ready JSON.

Usage:
  python3 scripts/extract_notes.py

The source Word document remains private source material. The generated JSON is
the public reading dataset used by notes/index.html.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

from docx import Document


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "黄师傅十年手记.docx"
OUTPUT = ROOT / "notes" / "data.json"
KEYWORDS = (
    "思想", "世界", "人生", "自由", "学习", "文化", "文明", "历史", "哲学",
    "生命", "读书", "行走", "山河", "理想", "问题", "商业", "未来", "勇气",
    "相遇", "成长", "孤独", "意义", "时间", "朋友", "老师", "教育",
)
PRIVATE_TERMS = ("小黄豆", "幼儿园", "孩子", "儿子", "女儿", "妻", "老婆", "婚礼")


def compact(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def normalise_year(value: str | None, fallback: str = "未标注") -> str:
    match = re.search(r"(20\d{2})", value or "")
    return match.group(1) if match else fallback


def score(entry: dict) -> int:
    body = entry["body"]
    length = len(body)
    keyword_score = sum(body.count(word) for word in KEYWORDS) * 12
    ideal_length = 70 if 180 <= length <= 1100 else 20 if length > 100 else -30
    private_penalty = 500 if any(term in body for term in PRIVATE_TERMS) else 0
    return ideal_length + keyword_score + min(length // 18, 65) - private_penalty


def parse_entries() -> list[dict]:
    document = Document(SOURCE)
    entries: list[dict] = []
    current_year = "未标注"
    current: dict | None = None

    def flush() -> None:
        nonlocal current
        if not current:
            return
        body = compact("\n".join(current.pop("parts", [])))
        if body:
            current["body"] = body
            current["year"] = normalise_year(current["date"], current["year"])
            entries.append(current)
        current = None

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()
        style = paragraph.style.name
        if not text:
            continue
        if style == "YearTitle":
            current_year = normalise_year(text, current_year)
            continue
        if style == "MomentDate":
            flush()
            current = {"date": text, "year": current_year, "parts": []}
            continue
        if style == "MomentBody" and current:
            current["parts"].append(text)
    flush()

    for index, entry in enumerate(entries, start=1):
        entry["id"] = f"note-{index:04d}"
        entry["excerpt"] = entry["body"][:280].rstrip("，。；、 ") + ("…" if len(entry["body"]) > 280 else "")
        entry["featured"] = False
        entry["score"] = score(entry)
    return entries


def choose_featured(entries: list[dict]) -> None:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        grouped[entry["year"]].append(entry)
    for year, year_entries in grouped.items():
        if not year.isdigit():
            continue
        quota = 4 if year == "2026" else 8
        for entry in sorted(year_entries, key=lambda item: (-item["score"], item["id"]))[:quota]:
            entry["featured"] = True


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Source document not found: {SOURCE}")
    entries = parse_entries()
    choose_featured(entries)
    for entry in entries:
        entry.pop("score", None)
    years = sorted({entry["year"] for entry in entries if entry["year"].isdigit()})
    payload = {
        "title": "黄师傅十年手记",
        "source": "2017—2026 朋友圈实录",
        "generatedAt": date.today().isoformat(),
        "entryCount": len(entries),
        "featuredCount": sum(1 for entry in entries if entry["featured"]),
        "years": years,
        "entries": entries,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}: {payload['entryCount']} notes, {payload['featuredCount']} featured")


if __name__ == "__main__":
    main()
