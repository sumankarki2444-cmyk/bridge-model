# AI HANDOFF PROMPT — Sunkoshi River Bridge Thesis
_Auto-generated on 2027-01-01 16:46:44 | Latest Note: Logged scour FOS clarification (7.18+2.0=9.18 m), assumed soil gamma=20.0 kN/m^3, and tentative ULS max axial load 30608.7 kN (flagged R-16 as possible error source)._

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

**Active Phase:** Phase 2 Extraction Complete — Awaiting Final Sign-Off Before Soil-Spring Computation

## Completed
- [x] Moved project to `/Users/sumankarki/Projects/Sunkoshi_Research` and connected GitHub (`bridge-model`).
- [x] Completed full PDF scan (`fast_scan.py`) and built `extracted_data/audit_index.md`.
- [x] Initialized `AGENTS.md`, `CURRENT_STATE.md`, `docs/01..04_*.md`, and `scripts/update_handoff.py`.
- [x] Fixed `PAGE_HEADER_RE` in `scripts/slice_sections.py` and generated all 4 topic Markdown files (`544` pages detected, `missing: []`).
- [x] Completed Phase 2 extraction across all 5 core input blocks (A–E) into `extracted_data/verification_register.csv` (71 rows, no duplicates) and `docs/01_inputs_and_codes.md`.
- [x] Documented team decisions: liquefaction non-liquefiable (p. 39), `Vs`/cyclic tests to use standard empirical correlations, **human-modified damping = 5%** (overriding 15%), pier scour `9.18 m` (`7.18 + 2.0 m` assumed FOS), assumed soil $\gamma = 20.0\text{ kN/m}^3$ (vs `18.0` Geotech), and tentative ULS max axial `30608.7 kN` ($P_{\max(LL)}$, flagged as possible error source `R-16`).
- [x] Logged all report discrepancies, typos, OCR traps, and human overrides (`R-01` to `R-16`) in `docs/04_failure_and_debug_log.md`.

## Immediate Next Steps
- [ ] Double-check tentative ULS max axial (`30608.7 kN`) / side-to-side worst-case if modeling errors appear (`R-16`).
- [ ] Install `openseespy`, `pandas`, `matplotlib`, `scipy`, `opstool` in `sunkoshi-env` and build Layer 1 single-pile BNWF soil-spring benchmark.

## 3. Living Docs (`docs/`)
- **`docs/01_inputs_and_codes.md`** (137 lines, updated 2027-01-01 16:46, `MISSING`: 1)
- **`docs/02_math_and_logic.md`** (5 lines, updated 2027-01-01 12:34, `MISSING`: 0)
- **`docs/03_tools_and_libraries.md`** (4 lines, updated 2027-01-01 12:34, `MISSING`: 0)
- **`docs/04_failure_and_debug_log.md`** (27 lines, updated 2027-01-01 16:46, `MISSING`: 1)

## 4. Scripts (`scripts/`)
- **`scripts/build_audit_index.py`**: No docstring yet.
- **`scripts/check_low_text_pages.py`**: No docstring yet.
- **`scripts/fast_scan.py`**: No docstring yet.
- **`scripts/slice_sections.py`**: Purpose:     Slices fast_scan/complete_extraction.md into 4 topic-specific Markdown files
- **`scripts/update_handoff.py`**: Audits the Sunkoshi Bridge thesis repo and generates: 1. AI_HANDOFF_PROMPT.md (up-to-date context for teammates / AI agents)

## 5. Datasets (`extracted_data/`)
- **`extracted_data/audit_index.md`**: Markdown (119 lines)
- **`extracted_data/verification_register.csv`**: 71 rows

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
- 7b83b76 | 2027-01-01 | slicicing and verification of all 4  sections
- a4eafac | 2027-01-01 | adding agents,ai handoff,current status and gitinore and update handoff file
- 547657a | 2027-01-01 | reference
- f05f63b | 2027-01-01 | Ignore large design report
- 3928c73 | 2027-01-01 | Merge remote GitHub history with local project
