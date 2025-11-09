from __future__ import annotations

import sys
from pathlib import Path

from pypdf import PdfReader


def extract_pdf_to_txt(pdf_path: Path) -> None:
    if not pdf_path.exists():
        print(f"[WARN] Missing {pdf_path}")
        return

    txt_path = pdf_path.with_suffix(".txt")
    print(f"[INFO] Extracting {pdf_path.name} -> {txt_path.name}")

    reader = PdfReader(str(pdf_path))
    num_pages = len(reader.pages)

    with txt_path.open("w", encoding="utf-8") as txt_file:
        for index, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            txt_file.write(text)
            txt_file.write("\n")

            if index % 100 == 0 or index == num_pages:
                print(f"  processed {index}/{num_pages} pages")

    print(f"[INFO] Completed {pdf_path.name} ({num_pages} pages)")


def main(argv: list[str]) -> None:
    if argv:
        pdf_files = [Path(arg) for arg in argv]
    else:
        pdf_files = [Path("8720a.pdf"), Path("spruh73q.pdf")]

    for pdf_path in pdf_files:
        extract_pdf_to_txt(pdf_path)


if __name__ == "__main__":
    main(sys.argv[1:])
