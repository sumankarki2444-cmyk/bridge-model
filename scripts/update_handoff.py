
"""
Audits the Sunkoshi Bridge thesis repo and generates:
1. AI_HANDOFF_PROMPT.md (up-to-date context for teammates / AI agents)
2. Timestamped entry in logs/work_log.md
"""
import ast
import csv
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_text_safe(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip() if path.exists() else "_File not found._"


def get_git_commits(limit: int = 5) -> list[str]:
    try:
        out = subprocess.check_output(
            ["git", "log", f"-n{limit}", "--pretty=format:%h | %ad | %s", "--date=short"],
            cwd=ROOT, stderr=subprocess.DEVNULL, text=True,
        ).strip()
        return out.splitlines() if out else ["No git commits yet."]
    except Exception:
        return ["Git not initialized."]


def summarize_scripts() -> list[str]:
    lines = []
    for py_file in sorted((ROOT / "scripts").glob("*.py")):
        try:
            doc = ast.get_docstring(ast.parse(py_file.read_text(encoding="utf-8"))) or "No docstring yet."
            first_line = " ".join(doc.strip().splitlines()[:2])
        except Exception as exc:
            first_line = f"Parse error ({exc})"
        lines.append(f"- **`scripts/{py_file.name}`**: {first_line}")
    return lines or ["- No scripts found."]


def summarize_living_docs() -> list[str]:
    lines = []
    for md_file in sorted((ROOT / "docs").glob("*.md")):
        content = md_file.read_text(encoding="utf-8")
        missing_count = content.count("MISSING")
        mtime = datetime.fromtimestamp(md_file.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        lines.append(f"- **`docs/{md_file.name}`** ({len(content.splitlines())} lines, updated {mtime}, `MISSING`: {missing_count})")
    return lines or ["- No files in `docs/`."]


def summarize_datasets() -> list[str]:
    lines = []
    for file in sorted((ROOT / "extracted_data").iterdir()):
        if file.suffix == ".csv":
            with file.open(encoding="utf-8", newline="") as f:
                rows = list(csv.reader(f))
            lines.append(f"- **`extracted_data/{file.name}`**: {max(len(rows)-1, 0)} rows")
        elif file.suffix == ".md":
            lines.append(f"- **`extracted_data/{file.name}`**: Markdown ({len(file.read_text(encoding='utf-8').splitlines())} lines)")
    return lines or ["- No datasets yet."]


def summarize_fast_scan() -> str:
    summary_path = ROOT / "fast_scan" / "summary.json"
    if not summary_path.exists():
        return "_Not generated yet._"
    return "```json\n" + json.dumps(json.loads(summary_path.read_text(encoding="utf-8")), indent=2) + "\n```"


def main() -> None:
    note = " ".join(sys.argv[1:]).strip() or "Routine handoff snapshot"
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = (
        f"# AI HANDOFF PROMPT — Sunkoshi River Bridge Thesis\n"
        f"_Auto-generated on {ts} | Latest Note: {note}_\n\n"
        f"## 1. Project Rules (`AGENTS.md`)\n{read_text_safe(ROOT / 'AGENTS.md')}\n\n"
        f"## 2. Live Status (`CURRENT_STATE.md`)\n{read_text_safe(ROOT / 'CURRENT_STATE.md')}\n\n"
        f"## 3. Living Docs (`docs/`)\n" + "\n".join(summarize_living_docs()) + "\n\n"
        f"## 4. Scripts (`scripts/`)\n" + "\n".join(summarize_scripts()) + "\n\n"
        f"## 5. Datasets (`extracted_data/`)\n" + "\n".join(summarize_datasets()) + "\n\n"
        f"## 6. PDF Scan (`fast_scan/summary.json`)\n{summarize_fast_scan()}\n\n"
        f"## 7. Recent Git Commits\n" + "\n".join(f"- {c}" for c in get_git_commits()) + "\n"
    )
    (ROOT / "AI_HANDOFF_PROMPT.md").write_text(content, encoding="utf-8")

    log_path = ROOT / "logs" / "work_log.md"
    if not log_path.exists():
        log_path.write_text("# Project Work & Handoff Log\n\n", encoding="utf-8")
    with log_path.open("a", encoding="utf-8") as f:
        f.write(f"## {ts} — {note}\n\n")
    print("Updated AI_HANDOFF_PROMPT.md and logs/work_log.md.")


if __name__ == "__main__":
    main()

