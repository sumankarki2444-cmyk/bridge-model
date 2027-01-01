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
