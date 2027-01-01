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
