from pathlib import Path
import pymupdf

PDF_PATH = Path(__file__).resolve().parent.parent / "original" / "sunkoshi_design_report.pdf"
WORD_THRESHOLD = 30  # adjust if your fast_scan.py used a different cutoff

doc = pymupdf.open(PDF_PATH)
low_text_pages = []

for i, page in enumerate(doc, start=1):
    text = page.get_text("text").strip()
    words = len(text.split())
    images = len(page.get_images())
    if words < WORD_THRESHOLD:
        low_text_pages.append((i, words, images))

print(f"Found {len(low_text_pages)} pages with fewer than {WORD_THRESHOLD} words:\n")
print(f"{'Page':>6} | {'Words':>6} | {'Images':>6} | Likely Type")
print("-" * 48)
for pnum, words, images in low_text_pages:
    kind = "Scanned / Drawing" if images > 0 else "Mostly Blank / Divider"
    print(f"{pnum:>6} | {words:>6} | {images:>6} | {kind}")
# this is done by sudarsan karki on 2027-01-01