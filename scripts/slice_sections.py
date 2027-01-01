"""
Purpose:
    Slices fast_scan/complete_extraction.md into 4 topic-specific Markdown files
    based on the page clusters identified in extracted_data/audit_index.md.

Inputs:
    - fast_scan/complete_extraction.md

Outputs:
    - extracted_data/sections/01_hydraulics_scour.md
    - extracted_data/sections/02_geotech_boreholes.md
    - extracted_data/sections/03_materials_seismic.md
    - extracted_data/sections/04_foundation_piles.md
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT_MD = ROOT / "fast_scan" / "complete_extraction.md"
OUT_DIR = ROOT / "extracted_data" / "sections"

SECTIONS = {
    "01_hydraulics_scour.md": [19, 22, 23, 24, 25, 27, 28, 302, 325],
    "02_geotech_boreholes.md": [
        32, 33, 34, 42, 44, 45, 47, 59, 60, 61,
        80, 81, 82, 83, 84, 87, 89, 91, 93, 94, 95, 96, 97,
    ],
    "03_materials_seismic.md": [37, 38, 106, 141, 258, 307, 356, 357, 364, 365, 375],
    "04_foundation_piles.md": [
        360, 389, 390, 393, 394, 395, 397, 398, 400, 405, 406, 407, 408, 409,
    ],
}

# Matches page headers formatted as: "ORIGINAL PDF PAGE: <number>"
PAGE_HEADER_RE = re.compile(r"^ORIGINAL PDF PAGE:\s*(\d+)\s*$", re.MULTILINE)


def parse_pages(text: str) -> dict[int, str]:
    matches = list(PAGE_HEADER_RE.finditer(text))
    if not matches:
        raise ValueError(
            "Could not detect page headers. Run `head -n 20 fast_scan/complete_extraction.md` "
            "to check the exact page marker format."
        )
    pages = {}
    for i, m in enumerate(matches):
        page_num = int(m.group(1))
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        pages[page_num] = text[start:end].strip()
    return pages


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    raw_text = INPUT_MD.read_text(encoding="utf-8")
    pages = parse_pages(raw_text)
    print(f"Detected {len(pages)} pages in {INPUT_MD.name}.")

    for filename, page_list in SECTIONS.items():
        chunks = [f"# {filename.replace('.md', '').replace('_', ' ').title()}\n"]
        found, missing = [], []
        for p in page_list:
            if p in pages:
                chunks.append(f"\n---\n{pages[p]}\n")
                found.append(p)
            else:
                missing.append(p)

        out_path = OUT_DIR / filename
        out_path.write_text("\n".join(chunks), encoding="utf-8")
        print(f"Wrote {out_path.relative_to(ROOT)} ({len(found)} pages; missing: {missing})")


if __name__ == "__main__":
    main()
