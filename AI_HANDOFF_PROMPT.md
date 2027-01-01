# AI HANDOFF PROMPT — Sunkoshi River Bridge Thesis
_Auto-generated on 2027-01-01 12:37:15 | Latest Note: Initialized AGENTS.md, 4 living docs, and handoff automation_

## 1. Project Rules (`AGENTS.md`)
# Agent Instructions — Sunkoshi Bridge Foundation Thesis

## Mandatory Session Protocol
1. **Start of every session:** Read `CURRENT_STATE.md` and `docs/01_inputs_and_codes.md` before writing code or editing datasets.
2. **Code documentation rule:** Every script in `scripts/` MUST start with a clear docstring summarizing its Purpose, Inputs, Outputs, and Engineering Method.
3. **End of every session:** Update `CURRENT_STATE.md`, log new parameters/formulas/errors in `docs/01..04_*.md`, and run `python3 scripts/update_handoff.py "<summary>"` before pushing to GitHub.

## Project Context
* **Title:** Seismic Performance Assessment of the Sunkoshi River Bridge Foundation Considering Nonlinear Soil–Structure Interaction and Riverbed Scour.
* **Site:** Sunkoshi River Bridge, Batase, Khotang, Nepal.
* **Codes:** IRC:78, IRC:6-2017, Nepal Bridge Standards (NBS).
* **Simulation Engine:** OpenSeesPy (BNWF nonlinear *p-y*, *t-z*, *q-z* springs + fiber-section RC piles/piers). No PLAXIS 3D required.

## Strict Engineering Rigor Rules
* **Zero Hallucination:** Never invent missing bridge, soil, or load values. Mark unavailable parameters as `MISSING`.
* **Traceability:** Every extracted parameter must cite its exact PDF page number in `sunkoshi_design_report.pdf`, SI units, and source type.
* **SI Units Standard:** Use consistent SI units (`m`, `kN`, `kPa`, `MPa`, `s`).

## 2. Live Status (`CURRENT_STATE.md`)
# Current Project State

**Active Phase:** Days 1–3 — PDF Audit & Engineering Data Extraction

## Completed
- [x] Moved project to `/Users/sumankarki/Projects/Sunkoshi_Research` and connected GitHub (`bridge-model`).
- [x] Completed full PDF scan (`fast_scan.py`) and built `extracted_data/audit_index.md`.
- [x] Initialized `AGENTS.md`, `CURRENT_STATE.md`, `docs/01..04_*.md`, and `scripts/update_handoff.py`.

## Immediate Next Steps
- [ ] Review `fast_scan/summary.json` and `extracted_data/audit_index.md` to pinpoint critical foundation, borehole, load, seismic, and scour pages.
- [ ] Populate verified CSV datasets in `extracted_data/` and update `docs/01_inputs_and_codes.md`.
- [ ] Install `openseespy`, `pandas`, `matplotlib`, `scipy`, `opstool` and build Layer 1 single-pile benchmark.

## 3. Living Docs (`docs/`)
- **`docs/01_inputs_and_codes.md`** (14 lines, updated 2027-01-01 12:34, `MISSING`: 4)
- **`docs/02_math_and_logic.md`** (5 lines, updated 2027-01-01 12:34, `MISSING`: 0)
- **`docs/03_tools_and_libraries.md`** (4 lines, updated 2027-01-01 12:34, `MISSING`: 0)
- **`docs/04_failure_and_debug_log.md`** (5 lines, updated 2027-01-01 12:34, `MISSING`: 0)

## 4. Scripts (`scripts/`)
- **`scripts/build_audit_index.py`**: No docstring yet.
- **`scripts/check_low_text_pages.py`**: No docstring yet.
- **`scripts/fast_scan.py`**: No docstring yet.
- **`scripts/update_handoff.py`**: Audits the Sunkoshi Bridge thesis repo and generates: 1. AI_HANDOFF_PROMPT.md (up-to-date context for teammates / AI agents)

## 5. Datasets (`extracted_data/`)
- **`extracted_data/audit_index.md`**: Markdown (119 lines)

## 6. PDF Scan (`fast_scan/summary.json`)
```json
{
  "total_pages": 544,
  "total_words": 88441,
  "low_text_or_scanned_pages_count": 11,
  "processing_time_seconds": 364.16
}
```

## 7. Recent Git Commits
- 547657a | 2027-01-01 | reference
- f05f63b | 2027-01-01 | Ignore large design report
- 3928c73 | 2027-01-01 | Merge remote GitHub history with local project
- dea9809 | 2027-01-01 | Initial commit
- d42ba7d | 2027-01-01 | Initial commit
