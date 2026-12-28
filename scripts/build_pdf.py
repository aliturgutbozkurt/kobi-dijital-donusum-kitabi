#!/usr/bin/env python3
"""
10 Bölüm · 50 Ders Markdown dosyalarını birleştirip XeLaTeX + Pandoc ile
profesyonel Türkçe PDF kitap üretir.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS_DIR = ROOT / "chapters"
OUTPUT_DIR = ROOT / "output"
HEADER_TEX = ROOT / "scripts" / "header.tex"
COMBINED_MD = OUTPUT_DIR / "combined_book.md"
OUTPUT_PDF = OUTPUT_DIR / "KOBI-Dijital-Donusum-ve-Otomasyon-Yol-Haritasi.pdf"

CHAPTER_TITLES = {
    "01-pazar-ve-strateji": "Türkiye KOBİ ve Orta Ölçekli Şirket Pazarı ve Stratejik Konumlandırma",
    "02-sirket-hukuk-ve-finans": "Şahıs Şirketi ile Kuruluş, Hukuki Yapı, Ekip Yönetişimi ve Finans",
    "03-ekip-ve-teslimat-surecleri": "8 Kişilik Süper Ekibin Organizasyonu ve Kurumsal Teslimat Süreçleri",
    "04-teknik-mimari-spring-d365": "Teknik Mimari: Java Spring Kurumsal Sistemler ve Dynamics 365 ERP Sinerjisi",
    "05-yapay-zeka-ve-otomasyon": "Yapay Zeka, RPA ve İş Süreçleri Otomasyonu (Yeni Çağa Uyum)",
    "06-b2b-pazarlama-ve-talep-uretme": "B2B Pazarlama ve Sürekli Talep Üretme Motoru",
    "07-b2b-satis-ve-ikna": "Çok İş Almak: B2B Satış Sistemi ve İkna Mimarisi",
    "08-karlilik-fiyatlama-ve-urunlestirme": "Kârlı İşler Yapmak: Fiyatlama, Ürünleştirme ve Yinelenen Gelir",
    "09-musteri-basarisi-ve-degisim-yonetimi": "Müşteri Başarısı, Değişim Yönetimi ve Uzun Vadeli Büyüme",
    "10-olceklenme-ve-eylem-plani": "Ölçeklenme, Yeni Çağa Liderlik ve 90 Günlük Eylem Planı",
}

# Remove emoji or unsupported symbols that might break XeLaTeX font rendering
EMOJI_PATTERN = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "\uFE0F"
    "]+",
    flags=re.UNICODE,
)


def sanitize_markdown(text: str) -> str:
    text = EMOJI_PATTERN.sub("", text)
    # Shift headings down by 1 level so chapter divider is # (section) and lesson title is ## (subsection)
    lines = []
    in_code_block = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            lines.append(line)
            continue
        if not in_code_block and re.match(r"^#{1,5}\s+", line):
            line = "#" + line
        lines.append(line)
    return "\n".join(lines).strip()


def build():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    parts = []

    frontmatter = """---
title: "KOBİ ve Orta Ölçekli İşletmeler İçin Dijital Dönüşüm, ERP ve Yapay Zeka Otomasyonu"
subtitle: "8 Kişilik Kurumsal Mühendislik Ekibinin (Java/Spring, Dynamics 365, Analiz, PO, MBA) Türkiye Pazarında Liderlik, Çok İş Alma, Kârlılık ve Ölçeklenme Yol Haritası"
author: "Kurumsal Dijital Dönüşüm ve Otomasyon Ekibi"
date: "2026"
lang: tr
documentclass: article
fontsize: 10.5pt
toc: true
toc-depth: 2
numbersections: false
---

\\newpage

"""
    parts.append(frontmatter)

    chapter_dirs = sorted(
        [d for d in CHAPTERS_DIR.iterdir() if d.is_dir() and d.name in CHAPTER_TITLES]
    )

    total_lessons = 0
    for idx, ch_dir in enumerate(chapter_dirs, start=1):
        ch_title = CHAPTER_TITLES[ch_dir.name]
        if idx > 1:
            parts.append("\n\\newpage\n")
        parts.append(f"# {idx}. {ch_title}\n\n")

        lesson_files = sorted(ch_dir.glob("*.md"))
        for l_idx, l_file in enumerate(lesson_files, start=1):
            raw = l_file.read_text(encoding="utf-8")
            cleaned = sanitize_markdown(raw)
            if l_idx > 1:
                parts.append("\n\\newpage\n")
            parts.append(cleaned + "\n\n")
            total_lessons += 1

    print(f"Birleştirilen bölüm sayısı: {len(chapter_dirs)}, ders sayısı: {total_lessons}")
    COMBINED_MD.write_text("\n".join(parts), encoding="utf-8")

    cmd = [
        "pandoc",
        str(COMBINED_MD),
        "-o",
        str(OUTPUT_PDF),
        "--pdf-engine=xelatex",
        "--include-in-header",
        str(HEADER_TEX),
        "--highlight-style=tango",
        "--top-level-division=section",
        "-V",
        "toc-title=İçindekiler",
    ]
    print("Pandoc + XeLaTeX derlemesi başlatılıyor...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr, file=sys.stderr)
        sys.exit(result.returncode)

    size_mb = OUTPUT_PDF.stat().st_size / (1024 * 1024)
    print(f"PDF başarıyla oluşturuldu: {OUTPUT_PDF} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    build()
