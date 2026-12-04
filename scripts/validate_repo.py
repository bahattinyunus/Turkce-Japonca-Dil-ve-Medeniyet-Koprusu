#!/usr/bin/env python3
"""Depo bütünlüğü, kodlama, Markdown bağlantıları, CSV şeması ve 214 radikal doğrulama betiği."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path
from typing import List, Set
from urllib.parse import unquote

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
DECK_DIR = REPO_ROOT / "04-kelime-ve-anki-desteleri" / "anki-desteleri"
RADICALS_FILE = REPO_ROOT / "03-kanji-mimarisi" / "radikaller-rehberi.md"

EXPECTED_CSV_HEADER = ["Japonca", "Okunus", "Romaji", "Turkce", "Ornek", "Etiket"]
MIN_TOTAL_CARDS = 400

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
RADICAL_ROW_PATTERN = re.compile(r"^\|\s*(\d+)\s*\|")


def check_encoding(files: List[Path], errors: List[str]) -> None:
    """Tüm metin dosyalarının BOM'suz ve null byte'sız geçerli UTF-8 olduğunu doğrular."""
    for path in files:
        raw = path.read_bytes()
        rel = path.relative_to(REPO_ROOT)
        if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
            errors.append(f"[Kodlama] UTF-16 BOM tespit edildi: {rel}")
            continue
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"[Kodlama] UTF-8 BOM tespit edildi (BOM'suz olmalı): {rel}")
        if b"\x00" in raw:
            errors.append(f"[Kodlama] Null byte (\\x00) tespit edildi: {rel}")
            continue
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"[Kodlama] Geçersiz UTF-8 ({exc}): {rel}")


def check_markdown_fences_and_links(md_files: List[Path], errors: List[str]) -> None:
    """Kod bloklarının dengeli olduğunu ve yerel göreli linklerin var olduğunu kontrol eder."""
    for path in md_files:
        rel = path.relative_to(REPO_ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        lines = text.splitlines()

        fence_count = 0
        in_fence = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("```"):
                fence_count += 1
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            for match in LINK_PATTERN.finditer(line):
                target = match.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_clean = unquote(target.split("#", 1)[0]).strip()
                if not target_clean:
                    continue
                resolved = (path.parent / target_clean).resolve()
                if not resolved.exists():
                    errors.append(f"[Kırık Link] {rel} -> '{target}'")

        if fence_count % 2 != 0:
            errors.append(f"[Markdown] Dengesiz kod bloğu (``` sayısı={fence_count}): {rel}")


def check_csv_decks(errors: List[str]) -> int:
    """Anki CSV destelerinin şemasını, zorunlu alanlarını ve toplam kart sayısını doğrular."""
    if not DECK_DIR.exists():
        errors.append(f"[CSV] Deste klasörü bulunamadı: {DECK_DIR.relative_to(REPO_ROOT)}")
        return 0

    csv_files = sorted(DECK_DIR.glob("*.csv"))
    if not csv_files:
        errors.append("[CSV] Hiç CSV dosyası bulunamadı.")
        return 0

    total_cards = 0
    for path in csv_files:
        rel = path.relative_to(REPO_ROOT)
        with path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))

        if not rows:
            errors.append(f"[CSV] Boş dosya: {rel}")
            continue

        if rows[0] != EXPECTED_CSV_HEADER:
            errors.append(
                f"[CSV] Beklenmeyen başlık {rows[0]} (beklenen {EXPECTED_CSV_HEADER}): {rel}"
            )
            continue

        deck_cards = 0
        for row_idx, row in enumerate(rows[1:], start=2):
            if len(row) != len(EXPECTED_CSV_HEADER):
                errors.append(
                    f"[CSV] {rel}:{row_idx} satırında {len(row)} sütun var (6 olmalı)"
                )
                continue
            if not row[0].strip() or not row[3].strip():
                errors.append(
                    f"[CSV] {rel}:{row_idx} satırında zorunlu Japonca/Turkce alanı boş"
                )
                continue
            deck_cards += 1
        total_cards += deck_cards

    if total_cards < MIN_TOTAL_CARDS:
        errors.append(
            f"[CSV] Toplam kart sayısı ({total_cards}) minimum hedefin ({MIN_TOTAL_CARDS}) altında."
        )
    return total_cards


def check_214_radicals(errors: List[str]) -> int:
    """214 Kangxi radikalinin 1'den 214'e kadar eksiksiz olduğunu doğrular."""
    if not RADICALS_FILE.exists():
        errors.append(f"[Radikaller] Dosya bulunamadı: {RADICALS_FILE.relative_to(REPO_ROOT)}")
        return 0

    found: Set[int] = set()
    duplicates: List[int] = []
    for line in RADICALS_FILE.read_text(encoding="utf-8").splitlines():
        match = RADICAL_ROW_PATTERN.match(line)
        if match:
            num = int(match.group(1))
            if 1 <= num <= 214:
                if num in found:
                    duplicates.append(num)
                found.add(num)

    expected = set(range(1, 215))
    missing = sorted(expected - found)
    if missing:
        errors.append(f"[Radikaller] Eksik radikal numaraları: {missing[:15]}")
    if duplicates:
        errors.append(f"[Radikaller] Tekrarlanan radikal numaraları: {duplicates[:15]}")
    return len(found)


def main() -> int:
    errors: List[str] = []

    text_files = sorted(
        p
        for ext in ("*.md", "*.csv", "*.py", "*.svg")
        for p in REPO_ROOT.rglob(ext)
        if ".git" not in p.parts
    )
    md_files = sorted(p for p in REPO_ROOT.rglob("*.md") if ".git" not in p.parts)

    check_encoding(text_files, errors)
    check_markdown_fences_and_links(md_files, errors)
    total_cards = check_csv_decks(errors)
    radicals_count = check_214_radicals(errors)

    print("🔍 Depo Doğrulama Raporu")
    print("=" * 60)
    print(f"  Kontrol edilen metin dosyası : {len(text_files)}")
    print(f"  Markdown dosyası             : {len(md_files)}")
    print(f"  Toplam Anki kartı            : {total_cards}")
    print(f"  Kangxi radikali              : {radicals_count}/214")
    print("=" * 60)

    if errors:
        print(f"\n❌ {len(errors)} hata tespit edildi:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\n✅ Tüm doğrulamalar hatasız geçti!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
