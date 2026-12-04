#!/usr/bin/env python3
"""Türkçe-Japonca Dil ve Medeniyet Köprüsü — Terminal Çalışma Aracı (CLI Quiz & Flashcard).

Harici bağımlılık gerektirmez (Python 3.8+ standart kütüphanesi).
Anki CSV desteleri üzerinden çoktan seçmeli test ve flashcard tekrarı sunar.
"""

from __future__ import annotations

import argparse
import csv
import random
import sys
from pathlib import Path
from typing import Dict, List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
DECK_DIR = REPO_ROOT / "04-kelime-ve-anki-desteleri" / "anki-desteleri"

DECK_ALIASES: Dict[str, str] = {
    "hiragana": "01-hiragana-katakana.csv",
    "kana": "01-hiragana-katakana.csv",
    "kanji": "02-n5-temel-kanji.csv",
    "n5kanji": "02-n5-temel-kanji.csv",
    "kelimeler": "03-n5-temel-kelimeler.csv",
    "kelime": "03-n5-temel-kelimeler.csv",
    "kaliplar": "04-gunluk-kaliplar-ve-edatlar.csv",
    "kalip": "04-gunluk-kaliplar-ve-edatlar.csv",
    "edatlar": "04-gunluk-kaliplar-ve-edatlar.csv",
    "n4kanji": "05-n4-temel-kanji.csv",
    "n4": "05-n4-temel-kanji.csv",
    "deyimler": "06-yojijukugo-atasozleri-ve-yansimalar.csv",
    "yojijukugo": "06-yojijukugo-atasozleri-ve-yansimalar.csv",
    "atasozleri": "06-yojijukugo-atasozleri-ve-yansimalar.csv",
    "yansimalar": "06-yojijukugo-atasozleri-ve-yansimalar.csv",
    "sayaclar": "06-yojijukugo-atasozleri-ve-yansimalar.csv",
}


def load_deck(csv_path: Path) -> List[Dict[str, str]]:
    """Verilen CSV destesinden tüm kartları yükler."""
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return [dict(row) for row in reader if row.get("Japonca") and row.get("Turkce")]


def discover_decks() -> List[Tuple[str, Path]]:
    """Deste klasöründeki tüm CSV dosyalarını sıralı olarak döndürür."""
    if not DECK_DIR.exists():
        return []
    return [(path.stem, path) for path in sorted(DECK_DIR.glob("*.csv"))]


def resolve_deck_cards(deck_name: str) -> Tuple[str, List[Dict[str, str]]]:
    """Deste takma adına veya adına göre kart listesini döndürür."""
    key = deck_name.strip().lower()
    if key in ("hepsi", "all"):
        all_cards: List[Dict[str, str]] = []
        for _, path in discover_decks():
            all_cards.extend(load_deck(path))
        return "Tüm Desteler (Birleşik)", all_cards

    if key in DECK_ALIASES:
        target = DECK_DIR / DECK_ALIASES[key]
        if target.exists():
            return target.stem, load_deck(target)

    for stem, path in discover_decks():
        if key == stem.lower() or key in stem.lower():
            return stem, load_deck(path)

    raise FileNotFoundError(
        f"Deste bulunamadı: '{deck_name}'. Kullanılabilir desteler için '--list' çalıştırın."
    )


def print_deck_list() -> None:
    """Mevcut CSV destelerini ve kart sayılarını listeler."""
    decks = discover_decks()
    if not decks:
        print("Hiç CSV destesi bulunamadı.")
        return

    print("📚 Mevcut Anki CSV Desteleri:")
    print("-" * 64)
    total = 0
    for stem, path in decks:
        cards = load_deck(path)
        count = len(cards)
        total += count
        alias = next((k for k, v in DECK_ALIASES.items() if v == path.name), stem)
        print(f"  • {stem:<34} | {count:>4} kart | --deck {alias}")
    print("-" * 64)
    print(f"  Toplam: {len(decks)} deste, {total} kart")


def print_repo_stats() -> None:
    """Depodaki modüller, Markdown dosyaları ve kart istatistiklerini yazdırır."""
    modules = sorted(
        p for p in REPO_ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit() and "-" in p.name
    )
    md_files = list(REPO_ROOT.rglob("*.md"))
    decks = discover_decks()
    total_cards = sum(len(load_deck(path)) for _, path in decks)

    print("📊 Türkçe-Japonca Dil ve Medeniyet Köprüsü — Depo İstatistikleri")
    print("=" * 68)
    print(f"  Modül Sayısı         : {len(modules)}")
    print(f"  Toplam Markdown (.md): {len(md_files)}")
    print(f"  Anki CSV Desteleri   : {len(decks)}")
    print(f"  Toplam Anki Kartı    : {total_cards}")
    print("-" * 68)
    for mod in modules:
        mod_mds = len(list(mod.rglob("*.md")))
        print(f"  📁 {mod.name:<38} ({mod_mds} belge)")
    print("=" * 68)


def format_jp_prompt(card: Dict[str, str]) -> str:
    """Japonca ön yüzünü okunuş ve romaji ile birlikte biçimlendirir."""
    jp = card["Japonca"].strip()
    okunus = card.get("Okunus", "").strip()
    romaji = card.get("Romaji", "").strip()
    if okunus and okunus != jp:
        return f"{jp}  [{okunus} / {romaji}]"
    if romaji:
        return f"{jp}  [{romaji}]"
    return jp


def print_sample(cards: List[Dict[str, str]], deck_label: str, sample_size: int) -> None:
    """Etkileşimsiz modda rastgele N örnek kart yazdırır."""
    chosen = random.sample(cards, min(sample_size, len(cards)))
    print(f"🎴 Deste: {deck_label} — Rastgele {len(chosen)} Örnek Kart")
    print("-" * 72)
    for idx, card in enumerate(chosen, start=1):
        print(f"{idx:>2}. {format_jp_prompt(card)}")
        print(f"    Anlam : {card['Turkce']}")
        if card.get("Ornek"):
            print(f"    Örnek : {card['Ornek']}")
        if card.get("Etiket"):
            print(f"    Etiket: {card['Etiket']}")
    print("-" * 72)


def search_cards(query: str) -> None:
    """Tüm CSV destelerinde büyük/küçük harf duyarsız arama yapar."""
    needle = query.strip().lower()
    if not needle:
        print("Arama sorgusu boş olamaz.")
        return

    matches: List[Tuple[str, Dict[str, str]]] = []
    for stem, path in discover_decks():
        for card in load_deck(path):
            haystack = " ".join(card.get(k, "") for k in ("Japonca", "Okunus", "Romaji", "Turkce", "Ornek", "Etiket")).lower()
            if needle in haystack:
                matches.append((stem, card))

    print(f"🔎 Arama: '{query}' — {len(matches)} sonuç bulundu")
    print("-" * 72)
    for idx, (stem, card) in enumerate(matches[:30], start=1):
        print(f"{idx:>2}. [{stem}] {format_jp_prompt(card)}")
        print(f"    Anlam : {card['Turkce']}")
        if card.get("Ornek"):
            print(f"    Örnek : {card['Ornek']}")
    if len(matches) > 30:
        print(f"... ve {len(matches) - 30} ek sonuç daha.")
    print("-" * 72)


def run_quiz(
    cards: List[Dict[str, str]],
    deck_label: str,
    count: int,
    direction: str,
) -> None:
    """Çoktan seçmeli etkileşimli test çalıştırır."""
    if len(cards) < 4:
        print("Çoktan seçmeli test için destede en az 4 kart olmalıdır.")
        return

    questions = random.sample(cards, min(count, len(cards)))
    score = 0

    print(f"\n📝 Test Başlıyor: {deck_label} ({len(questions)} soru, yön: {direction})")
    print("Çıkmak için 'q' yazabilirsiniz.\n")

    for idx, card in enumerate(questions, start=1):
        distractors = random.sample([c for c in cards if c is not card], 3)
        options = [card] + distractors
        random.shuffle(options)

        if direction == "jp-tr":
            question_text = format_jp_prompt(card)
            option_labels = [opt["Turkce"] for opt in options]
        else:
            question_text = card["Turkce"]
            option_labels = [format_jp_prompt(opt) for opt in options]

        correct_index = options.index(card) + 1
        print(f"Soru {idx}/{len(questions)}: {question_text}")
        for opt_i, label in enumerate(option_labels, start=1):
            print(f"  {opt_i}) {label}")

        while True:
            try:
                raw = input("Cevabınız (1-4): ").strip().lower()
            except EOFError:
                print("\nGirdi akışı sonlandı.")
                return
            if raw == "q":
                print(f"\nTest sonlandırıldı. Skor: {score}/{idx - 1}")
                return
            if raw in {"1", "2", "3", "4"}:
                choice = int(raw)
                break
            print("Lütfen 1 ile 4 arasında bir sayı girin (veya çıkmak için 'q').")

        if choice == correct_index:
            score += 1
            print("  ✅ Doğru!")
        else:
            print(f"  ❌ Yanlış. Doğru cevap: {correct_index}) {option_labels[correct_index - 1]}")
        if card.get("Ornek"):
            print(f"  💡 Örnek: {card['Ornek']}")
        print()

    pct = (score / len(questions)) * 100
    print(f"🏁 Sonuç: {score}/{len(questions)} doğru (%{pct:.1f})")


def run_flashcards(
    cards: List[Dict[str, str]],
    deck_label: str,
    count: int,
    direction: str,
) -> None:
    """Etkileşimli flashcard tekrar oturumu çalıştırır."""
    chosen = random.sample(cards, min(count, len(cards)))
    known = 0

    print(f"\n🗂️ Flashcard Oturumu: {deck_label} ({len(chosen)} kart, yön: {direction})")
    print("Cevabı görmek için Enter'a basın; çıkmak için 'q' yazın.\n")

    for idx, card in enumerate(chosen, start=1):
        front = format_jp_prompt(card) if direction == "jp-tr" else card["Turkce"]
        back = card["Turkce"] if direction == "jp-tr" else format_jp_prompt(card)

        print(f"[{idx}/{len(chosen)}] Ön Yüz: {front}")
        try:
            cmd = input("Cevabı görmek için Enter ('q' çıkış): ").strip().lower()
        except EOFError:
            print("\nGirdi akışı sonlandı.")
            return
        if cmd == "q":
            break

        print(f"  Arka Yüz : {back}")
        if card.get("Ornek"):
            print(f"  Örnek    : {card['Ornek']}")

        try:
            mark = input("Hatırladınız mı? (e=evet / h=hayır / q=çık): ").strip().lower()
        except EOFError:
            return
        if mark == "q":
            break
        if mark in {"e", "evet", "y", ""}:
            known += 1
        print()

    print(f"🏁 Oturum Tamamlandı: {known}/{len(chosen)} kart hatırlandı.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Türkçe-Japonca Anki CSV desteleri için terminal çalışma aracı."
    )
    parser.add_argument("--list", action="store_true", help="Mevcut CSV destelerini listeler.")
    parser.add_argument("--stats", action="store_true", help="Depo ve kart istatistiklerini gösterir.")
    parser.add_argument(
        "--deck",
        default="kelimeler",
        help="Deste adı (hiragana, kanji, kelimeler, kaliplar, hepsi). Varsayılan: kelimeler",
    )
    parser.add_argument(
        "--count", type=int, default=10, help="Test veya flashcard soru sayısı (varsayılan: 10)."
    )
    parser.add_argument(
        "--mode",
        choices=("quiz", "flashcard"),
        default="quiz",
        help="Çalışma modu: quiz veya flashcard (varsayılan: quiz).",
    )
    parser.add_argument(
        "--direction",
        choices=("jp-tr", "tr-jp"),
        default="jp-tr",
        help="Soru yönü: jp-tr veya tr-jp (varsayılan: jp-tr).",
    )
    parser.add_argument(
        "--sample",
        type=int,
        default=0,
        help="Etkileşimsiz modda rastgele N örnek kart basar.",
    )
    parser.add_argument(
        "--search",
        default="",
        help="Tüm destelerde Japonca, okunuş, romaji veya Türkçe anlam arar.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.list:
        print_deck_list()
        return 0
    if args.stats:
        print_repo_stats()
        return 0
    if args.search:
        search_cards(args.search)
        return 0

    try:
        deck_label, cards = resolve_deck_cards(args.deck)
    except FileNotFoundError as exc:
        print(f"Hata: {exc}", file=sys.stderr)
        return 1

    if not cards:
        print("Seçilen destede geçerli kart bulunamadı.", file=sys.stderr)
        return 1

    if args.sample > 0:
        print_sample(cards, deck_label, args.sample)
        return 0

    if args.mode == "quiz":
        run_quiz(cards, deck_label, max(1, args.count), args.direction)
    else:
        run_flashcards(cards, deck_label, max(1, args.count), args.direction)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
