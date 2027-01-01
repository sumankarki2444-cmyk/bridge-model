# 04 — Failure & Debug Log
| Date | Issue / Error | Root Cause | Resolution |
| :--- | :--- | :--- | :--- |
| Setup | Wheel errors on Python 3.15 | Missing prebuilt wheels | Recreated Python 3.12 venv (`sunkoshi-env`) |
| Setup | iCloud sync interference | Project in `Documents/` | Moved to `/Users/sumankarki/Projects/Sunkoshi_Research` |

## Report Irregularities, Discrepancies & OCR Traps (Audit of `sunkoshi_design_report.pdf`)
> Always cross-check these items visually before citing them in calculations, OpenSeesPy scripts, or thesis text.

| ID | Category | PDF Page(s) | Irregularity / Discrepancy | Impact & Handling Rule |
| :--- | :--- | :--- | :--- | :--- |
| R-01 | Script / OCR | All | `slice_sections.py` regex missed `ORIGINAL PDF PAGE: <n>` headers in `complete_extraction.md` | Fixed regex; verified 544/544 pages detected |
| R-02 | OCR Error | 29 (printed p. 15) | OCR misread Pier Max Scour Depth from HFL as `21.20 m` (actual: **`21.29 m`**) and Elevation as `319.33 masl` (actual: **`311.33 masl`**) | Visually verified rendered pp. 28–29; always trust `21.29 m` / `311.33 masl` |
| R-03 | Report Typo | 29 (printed p. 15) | Summary Table 1.8 prints unit `masl` for Row 16 (`Silt Factor = 6.82`) and Row 28 (`Max scour depth at Abutment from HFL = 13.52`) | Treat Silt Factor as dimensionless and scour depth as `m` |
| R-04 | Table Ambiguity | 28 (printed p. 14) | In "For Pier" rows (`B+C+CSU`, `L+C+COL`, etc.), blank abutment scour cell causes `HFL − 0` to display **`332.620`** in the Abutment Scour Level column; Melville row shows **`327.82`** (Melville Pier Scour Level, not governing depth) | Do **not** cite `332.620` or `327.82` as governing max scour depths |
| R-05 | Cross-Section Conflict | 29 vs 389, 397, 405 | **Pier scour depth below bed level:** Hydrological Summary gives **`7.18 m`** (`318.51 − 311.33`), whereas Pier Pile Design spreadsheet uses **`9.18 m`** (`+2.0 m` extra) | Document explicitly in thesis; run sensitivity/scour sweep covering both `7.18 m` and `9.18 m` |
| R-06 | Formula Check | 24 | Lacey formula `1.34 * (60.33^2 / 6.82)^(1/3)` gives `~10.87 m`, whereas report prints `Y_ms = 10.65 m` | Check PDF p. 24 visually if citing intermediate `Y_ms` in hand-verification appendix |
| R-07 | OCR Merge | 302, 325 | OCR on p. 325 merges `Lowest River Bed Level` with abutment AGL `337.53 m` | Use `LBL = 318.51 masl` (p. 29) and `AGL = 337.530 m` (p. 302) |
| R-08 | Cross-Section Conflict | 29 vs 56 | **Bed material size:** Hydrological Report uses `d50 = 15.00 mm`, `d90 = 65.00 mm` (p. 29); Geotechnical Report uses `d_m = 24.31 mm`, `d90 = 53 mm` (p. 56) | Keep both cited to their exact chapters; note sensitivity if used for Lacey/scour |
| R-09 | Cross-Section Conflict | 47, 56 vs 389, 397, 405 | **Soil unit weight ($\gamma$):** Geotechnical Report uses **`18.0 kN/m³`**; Pier Pile Design spreadsheet assumes **`20.0 kN/m³`** | Use `18.0 kN/m³` as primary tested/design soil property; note spreadsheet assumption |
| R-10 | Borehole Datum | 61 | **BH-3 (Right Abutment):** UTM coordinate header lists `Z = 332.8 m`, while graphical depth scale starts at `330.0 m` (`2.8 m` offset) | Verify elevation datum before building 3D site profile |
| R-11 | Missing Data | Soil Report | No shear-wave velocity ($V_s$), cyclic triaxial, or modulus-reduction curves exist in the report | Marked `MISSING`; derive BNWF *p-y*/*t-z*/*q-z* params transparently from SPT/DCPT + $\gamma$, $\phi$ |
| R-12 | Concrete $E_{cm}$ | 106 vs 356, 397 | Deck Slab ref. uses `E_cm = 32 GPa`; Pier/Pile Design uses `E_cm = 32.30825 GPa` (`32308250 kN/m²`) | Standardize in OpenSeesPy and document choice (`M35`: `32.308 GPa` matches report pier/pile stiffness) |
| R-13 | Spreadsheet Typo | 407 (printed p. 240) | Row 4 pile coordinate cells display `X = 4.000, Z = 5.400` in the printed table, while $\Sigma X^2 = 259.20$ proves actual grid is `X = 5.400 m` and `Z = −5.4, −1.8, 1.8, 5.4 m` | Use symmetric `4 × 4` grid (`±1.800`, `±5.400 m`, `3.6 m` c/c) in OpenSeesPy |
| R-14 | Scour-Case Note | 356 (printed p. 189) | Report explicitly notes: *"Pier is critical for no scouring case. Pile is critical for full scouring case."* | Reflect this dual critical-case check in the OpenSeesPy seismic comparison matrix |
| R-15 | Human Override | N/A | **Damping ratio ($\zeta$):** Human thesis team explicitly chose **`5%`** instead of `15%` | Documented as **Human_Modified** in `01_inputs_and_codes.md` and `verification_register.csv` (must disclose in thesis methodology) |
| R-16 | Tentative / Possible Modeling Error | TBD (User note) | Team clarified: (a) pier scour `9.18 m` = `7.18 m` + **`2.0 m` assumed FOS**, (b) soil unit weight **`20.0 kN/m³`** is the spreadsheet **assumed** value (vs `18.0 kN/m³` Geotech), and (c) ULS max axial load = **`30608.7 kN`** (Basic comb., $P_{\max(LL)}$), though team is **not fully certain** on ULS side-to-side/worst-case | **Backtrack here first** if OpenSeesPy forces, moments, or demand/capacity ratios look unexpected |
