# 02 — Governing Math, SSI Formulations & Modeling Logic
* **Approach:** Beam-on-Nonlinear-Winkler-Foundation (BNWF) in OpenSeesPy.
* **RC Pile & Pier:** Fiber-section `forceBeamColumn` (`Concrete02`, `Steel02`) with `P-Delta`.
* **Soil Springs:** `PySimple1` (*p-y*), `TzSimple1` (*t-z*), `QzSimple1` (*q-z*).
* **Scour:** Progressive removal of upper springs down to scour depth $d_s$ with updated effective overburden stress.
