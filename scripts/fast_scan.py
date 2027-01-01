import pymupdf4llm
import json
import time
from pathlib import Path

PDF_PATH = Path(
    "~/Projects/Sunkoshi_Research/original/sunkoshi_design_report.pdf"
).expanduser()

OUTPUT_DIR = Path(
    "~/Projects/Sunkoshi_Research/fast_scan"
).expanduser()

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Starting PDF extraction...")
start = time.time()

pages = pymupdf4llm.to_markdown(
    str(PDF_PATH),
    page_chunks=True
)

page_index = []
all_text = []

for i, page in enumerate(pages):
    page_number = i + 1
    text = page.get("text", "")
    word_count = len(text.split())

    page_index.append({
        "page": page_number,
        "word_count": word_count,
        "text_length": len(text)
    })

    all_text.append(
        f"\n\n{'='*60}\n"
        f"ORIGINAL PDF PAGE: {page_number}\n"
        f"{'='*60}\n\n"
        f"{text}"
    )

    if page_number % 25 == 0:
        print(f"Processed {page_number} pages")

with open(OUTPUT_DIR / "complete_extraction.md", "w", encoding="utf-8") as f:
    f.write("".join(all_text))

with open(OUTPUT_DIR / "page_index.json", "w", encoding="utf-8") as f:
    json.dump(page_index, f, indent=4)

low_text_pages = [p["page"] for p in page_index if p["word_count"] < 20]

summary = {
    "total_pages": len(pages),
    "total_words": sum(p["word_count"] for p in page_index),
    "low_text_or_scanned_pages_count": len(low_text_pages),
    "processing_time_seconds": round(time.time() - start, 2)
}

with open(OUTPUT_DIR / "summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

print("\nEXTRACTION COMPLETE")
print(json.dumps(summary, indent=4))
