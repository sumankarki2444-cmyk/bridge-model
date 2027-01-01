import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "fast_scan" / "complete_extraction.md"
OUT_PATH = ROOT / "extracted_data" / "audit_index.md"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

CATEGORIES = {
    "Foundation & Pile Geometry": [
        r"\bpile\b", r"pile\s*cap", r"well\s*foundation", r"open\s*foundation",
        r"diameter", r"socketing", r"embedment", r"fck", r"m30|m35|m40|m45", r"fe\s*500"
    ],
    "Geotechnical & Boreholes": [
        r"bore\s*hole|bh[- ]?\d+", r"\bspt\b", r"n[- ]?value", r"friction\s*angle",
        r"cohesion", r"unit\s*weight", r"water\s*table", r"stratigraph", r"boulder|gravel|rock"
    ],
    "Hydraulics & Scour": [
        r"\bscour\b", r"\bhfl\b", r"high\s*flood", r"lacey",
        r"silt\s*factor", r"design\s*flood", r"discharge", r"velocity"
    ],
    "Seismic & IRC Codes": [
        r"seismic", r"zone\s*factor", r"irc\s*:\s*6", r"irc\s*:\s*78", r"irc\s*:\s*112",
        r"nepal\s*bridge|nbs", r"response\s*reduction", r"importance\s*factor", r"liquefaction"
    ],
}

def main():
    text = MD_PATH.read_text(encoding="utf-8", errors="ignore")
    # Split on the exact banner format found in complete_extraction.md
    chunks = re.split(r"={10,}\s*ORIGINAL PDF PAGE:\s*(\d+)\s*={10,}", text)

    pages = []
    for i in range(1, len(chunks), 2):
        pages.append((int(chunks[i]), chunks[i + 1]))

    lines = [
        "# Sunkoshi Design Report — Audit Index",
        f"- Source: `{MD_PATH.name}`",
        f"- Exact PDF pages parsed: `{len(pages)}`",
        "",
    ]

    for cat, patterns in CATEGORIES.items():
        rx = re.compile("|".join(patterns), re.IGNORECASE)
        hits = []
        for pnum, body in pages:
            matches = rx.findall(body)
            if matches:
                unique_terms = sorted({m.lower().strip() for m in matches})
                hits.append((pnum, len(matches), ", ".join(unique_terms[:6])))

        hits.sort(key=lambda x: x[1], reverse=True)
        lines.append(f"## {cat}")
        lines.append("| PDF Page | Hit Count | Key Terms Found |")
        lines.append("| ---: | ---: | :--- |")
        for pnum, count, terms in hits[:25]:
            lines.append(f"| {pnum} | {count} | {terms} |")
        lines.append("")

    OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Done! Indexed {len(pages)} exact PDF pages -> {OUT_PATH}")

if __name__ == "__main__":
    main()