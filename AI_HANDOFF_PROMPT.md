# AI HANDOFF PROMPT — Sunkoshi River Bridge Thesis
_Auto-generated on 2027-01-01 14:50:36 | Latest Note: Completed extraction and visual PDF verification of all 4 sections (hydraulics/scour, geotech/boreholes, materials/seismic, foundation/piles) and logged R-01..R-14 irregularities._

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

**Active Phase:** Ready for OpenSeesPy Layer 1 Modeling (Data Extraction & Verification Complete)

## Completed
- [x] Moved project to `/Users/sumankarki/Projects/Sunkoshi_Research` and connected GitHub (`bridge-model`).
- [x] Completed full PDF scan (`fast_scan.py`) and built `extracted_data/audit_index.md`.
- [x] Initialized `AGENTS.md`, `CURRENT_STATE.md`, `docs/01..04_*.md`, and `scripts/update_handoff.py`.
- [x] Fixed `PAGE_HEADER_RE` in `scripts/slice_sections.py` and generated all 4 topic Markdown files (`544` pages detected, `missing: []`).
- [x] Extracted & verified all 4 section files (`01_hydraulics_scour.md`, `02_geotech_boreholes.md`, `03_materials_seismic.md`, `04_foundation_piles.md`) against rendered PDF pages (`28–29, 56, 59–61, 106, 258, 356, 397, 406–407`).
- [x] Populated `extracted_data/verification_register.csv` and `docs/01_inputs_and_codes.md`.
- [x] Logged all report discrepancies, typos, and OCR traps (`R-01` to `R-14`) in `docs/04_failure_and_debug_log.md`.

## Immediate Next Steps
- [ ] User pushes updated repo to GitHub.
- [ ] Install `openseespy`, `pandas`, `matplotlib`, `scipy`, `opstool` in `sunkoshi-env`.
- [ ] Build Layer 1 single-pile benchmark (`1.20 m` dia, `M35`/`Fe 500`, `40–#25`, BNWF *p-y*/*t-z*/*q-z* springs).

## 3. Living Docs (`docs/`)
- **`docs/01_inputs_and_codes.md`** (100 lines, updated 2027-01-01 14:49, `MISSING`: 2)
- **`docs/02_math_and_logic.md`** (5 lines, updated 2027-01-01 12:34, `MISSING`: 0)
- **`docs/03_tools_and_libraries.md`** (4 lines, updated 2027-01-01 12:34, `MISSING`: 0)
- **`docs/04_failure_and_debug_log.md`** (25 lines, updated 2027-01-01 14:49, `MISSING`: 1)

## 4. Scripts (`scripts/`)
- **`scripts/build_audit_index.py`**: No docstring yet.
- **`scripts/check_low_text_pages.py`**: No docstring yet.
- **`scripts/fast_scan.py`**: No docstring yet.
- **`scripts/slice_sections.py`**: Purpose:     Slices fast_scan/complete_extraction.md into 4 topic-specific Markdown files
- **`scripts/update_handoff.py`**: Audits the Sunkoshi Bridge thesis repo and generates: 1. AI_HANDOFF_PROMPT.md (up-to-date context for teammates / AI agents)

## 5. Datasets (`extracted_data/`)
- **`extracted_data/audit_index.md`**: Markdown (119 lines)
- **`extracted_data/verification_register.csv`**: 54 rows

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
- a4eafac | 2027-01-01 | adding agents,ai handoff,current status and gitinore and update handoff file
- 547657a | 2027-01-01 | reference
- f05f63b | 2027-01-01 | Ignore large design report
- 3928c73 | 2027-01-01 | Merge remote GitHub history with local project
- dea9809 | 2027-01-01 | Initial commit
