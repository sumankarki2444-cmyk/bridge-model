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
