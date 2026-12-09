#!/usr/bin/env python3
"""Chuyển văn bản hoặc PDF thành file MP3 (giọng nam / nữ tiếng Việt).

Cài đặt (một lần):
    pip install edge-tts pypdf

Ví dụ:
    python doc_sang_mp3.py tailieu.pdf                   # giọng nữ, ra tailieu.mp3
    python doc_sang_mp3.py tailieu.pdf --giong nam
    python doc_sang_mp3.py ghichu.txt --toc 1.2 -o out.mp3
    python doc_sang_mp3.py --van-ban "Xin chào các bạn" -o chao.mp3
"""
import argparse
import asyncio
import re
import sys
from pathlib import Path

import edge_tts

GIONG = {"nu": "vi-VN-HoaiMyNeural", "nam": "vi-VN-NamMinhNeural"}


def doc_pdf(duong_dan: Path) -> str:
    from pypdf import PdfReader
    reader = PdfReader(str(duong_dan))
    return "\n\n".join((p.extract_text() or "") for p in reader.pages)


def lay_van_ban(args) -> tuple[str, Path]:
    if args.van_ban:
        return args.van_ban, Path("dau_ra.mp3")
    if not args.tep:
        sys.exit("Hãy cung cấp file .pdf/.txt hoặc dùng --van-ban \"...\"")
    p = Path(args.tep)
    if not p.exists():
        sys.exit(f"Không tìm thấy file: {p}")
    text = doc_pdf(p) if p.suffix.lower() == ".pdf" else p.read_text(encoding="utf-8")
    return text, p.with_suffix(".mp3")


async def chay(args):
    text, mac_dinh = lay_van_ban(args)
    text = re.sub(r"[ \t]+", " ", text).strip()
    if not text:
        sys.exit("Không có văn bản để đọc (PDF dạng ảnh quét cần OCR trước).")
    ra = Path(args.output) if args.output else mac_dinh
    toc = f"{round((args.toc - 1) * 100):+d}%"
    giong = GIONG[args.giong]
    print(f"Đang tạo {ra} bằng giọng {giong}, tốc độ {toc} …")
    await edge_tts.Communicate(text, giong, rate=toc).save(str(ra))
    print("Xong:", ra.resolve())


def main():
    ap = argparse.ArgumentParser(description="Văn bản/PDF → MP3")
    ap.add_argument("tep", nargs="?", help="file .pdf hoặc .txt")
    ap.add_argument("--van-ban", help="văn bản nhập trực tiếp")
    ap.add_argument("--giong", choices=["nu", "nam"], default="nu")
    ap.add_argument("--toc", type=float, default=1.0, help="tốc độ, 1.0 = bình thường")
    ap.add_argument("-o", "--output", help="tên file MP3 đầu ra")
    asyncio.run(chay(ap.parse_args()))


if __name__ == "__main__":
    main()
