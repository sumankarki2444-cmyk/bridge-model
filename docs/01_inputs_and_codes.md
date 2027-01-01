# 01 — Verified Inputs & Governing Codes
> Every value MUST include its exact PDF page number and SI units. Mark unknown values as `MISSING`.

## 1. Governing Design Codes
* **IRC:78** — Foundations & Substructure (Scour depth, pile design)
* **IRC:6-2017** — Loads, Seismic Parameters, Seismic + Scour Load Combinations
* **Nepal Bridge Standards (NBS)** — Local bridge design requirements

## 2. Bridge & Foundation Geometry
| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Bridge Span Configuration | `32.5 + 108 + 52.7` (`200.0` total) | m | 397 | Verified |
| Pier Stem Base Dimensions | `2.800 × 2.800` | m | 397, 407 | Verified |
| Pile Cap Dimensions ($L_x \times L_z \times D$) | `12.30 × 12.30 × 1.80` | m | 397, 406 | Verified |
| Pile Group Arrangement ($n \times m$) | `4 × 4` (`16` piles) @ `3.6` m c/c (`3D`) | m | 397 | Verified |
| Pile Diameter ($D$) | `1.20` | m | 397, 406 | Verified |
| Pile Length (from cap top / below cap bottom) | `21.8` / `20.00` | m | 397 | Verified |

## 3. Hydraulics & Scour Parameters
> Source: `sunkoshi_design_report.pdf` — Hydrological Study Report (PDF viewer pp. 28–29, printed pp. 14–15). Verified visually against rendered PDF pages.

| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| 100-Year Return Period Flood Discharge ($Q$) | `8912` | m³/s | 28 | Verified |
| Design Discharge ($Q_d$) | `10783` | m³/s | 29 | Verified |
| Design Discharge for Scour / Foundation ($Q_s$) | `10497` | m³/s | 29 | Verified |
| Bed Material Size ($d_{50}$ / $d_{90}$) | `15.00` / `65.00` | mm | 29 | Verified |
| Lacey's Silt Factor ($f$ / $K_{sf}$) | `6.82` | — | 29 | Verified |
| Lowest Bed Level (LBL) | `318.51` | masl | 29 | Verified |
| High Flood Level without Bridge ($HFL_{wob}$) | `332.62` | m | 28, 29 | Verified |
| High Flood Level with Bridge ($HFL_{wb}$) | `332.73` | masl | 29 | Verified |
| Depth of Flow without / with Bridge | `14.11` / `14.22` | m | 29 | Verified |
| Average Velocity without / with Bridge | `5.95` / `6.17` | m/s | 29 | Verified |
| Linear Waterway (Calculated / Design Flood / Adopted) | `236.01` / `174.00` / `200.00` | m | 29 | Verified |
| Freeboard (Minimum) | `2` | m | 29 | Verified |
| Max Scour Depth — Abutment from HFL ($d_{\max}$) | `13.52` | m | 28, 29 | Verified |
| Max Scour Depth — Abutment from Bed Level | `-0.59` | m | 29 | Verified |
| Scour Level — Abutment | `319.10` | masl | 28, 29 | Verified |
| Max Scour Depth — Pier from HFL ($d_{\max}$) | `21.29` | m | 28, 29 | Verified |
| Max Scour Depth — Pier from Bed Level | `7.18` | m | 29 | Verified |
| Scour Level — Pier | `311.33` | masl | 28, 29 | Verified |

> **Note:** On PDF viewer p. 29, the report prints unit typo `masl` for Row 16 (`Silt Factor = 6.82`) and Row 28 (`Max scour depth at Abutment from HFL = 13.52`). Arithmetic check: `332.62 − 13.52 = 319.10 masl` (`13.52 − 14.11 = -0.59 m`); `332.62 − 21.29 = 311.33 masl` (`21.29 − 14.11 = 7.18 m`).

## 4. Geotechnical & Borehole Parameters
> Source: `sunkoshi_design_report.pdf` — Soil Investigation Report (PDF viewer pp. 47, 56, 59–61, 80–97). Verified visually against rendered PDF pages.

| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Bulk Unit Weight of Soil ($\gamma$) | `18.0` | kN/m³ | 47, 56 | Verified |
| Design Friction Angle ($\phi$) | `33` | ° | 47, 56 | Verified |
| Design Cohesion ($c$) | `0.0` | kPa | 47 | Verified |
| Weighted Mean Particle Size ($d_m$, Geotech) | `24.31` | mm | 56 | Verified |
| Particle Sizes ($d_{10}$ / $d_{75}$ / $d_{90}$, Geotech) | `0.5` / `37` / `53` | mm | 56 | Verified |
| Lab Direct Shear $\phi$ Range (BH-1, BH-2, BH-3) | `32.8 – 35.2` | ° | 80–97 | Verified |
| BH-1 Left Abutment (Z / End Depth / GWT) | `326.6` / `25.0` / `2.5` | m | 59 | Verified |
| BH-2 Pier (Z / End Depth / GWT) | `323.8` / `30.0` / `0.5` | m | 60 | Verified |
| BH-3 Right Abutment (Z / End Depth / GWT) | `332.8` / `25.0` / `9.5` | m | 61 | Verified |
| Shear-Wave Velocity ($V_s$) / Cyclic Lab Tests | `MISSING` | m/s | TBD | Missing |

> **Discrepancies logged:**
> * Particle size: Hydrological Report uses $d_{50} = 15.00\text{ mm}$, $d_{90} = 65.00\text{ mm}$ (p. 29) vs Geotechnical Report $d_m = 24.31\text{ mm}$, $d_{90} = 53\text{ mm}$ (p. 56).
> * BH-3 datum: UTM Z = `332.8 m` vs graphical depth scale top `330.0 m` (2.8 m difference) on p. 61.

## 5. Materials & Seismic Parameters
> Source: `sunkoshi_design_report.pdf` (PDF viewer pp. 106, 258, 356). Verified visually against rendered PDF pages.

| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Concrete Grade / $f_{ck}$ / $f_{cm}$ / $f_{ctm}$ | `M35` / `35` / `45` / `2.8` | — / MPa | 106 | Verified |
| Concrete $E_{cm}$ (Deck Ref. / Pier Design) | `32` / `32.308` | GPa | 106, 356 | Verified |
| Concrete $E_{ceff}$ (long-term) / $\gamma_c$ / $\nu$ | `16` / `25.0` / `0.15` | GPa / kN/m³ / — | 106 | Verified |
| Concrete Strains ($\varepsilon_{c2}$ / $\varepsilon_{cu2}$) | `0.002` / `0.0035` | — | 106 | Verified |
| Steel Grade / $E_s$ / $f_{yd}$ | `Fe 500` / `200000` / `434.78` | — / MPa / MPa | 106 | Verified |
| Seismic Zone V ($Z$) / $I$ / $R$ ($L$/$T$) | `0.36` / `1.20` / `3.00`/`1.00` | — | 258, 356 | Verified |
| Pier $S_a/g$ (Full Scour $L$/$T$ vs No Scour $L$/$T$) | `0.875`/`0.750` vs `1.07`/`0.94` | g | 356 | Verified |
| Pier $A_h$ (Full Scour $L$/$T$ vs No Scour $L$/$T$) | `0.0630`/`0.1620` vs `0.08`/`0.20` | g | 356 | Verified |
| Pier $A_v$ (Full Scour vs No Scour) | `0.042` vs `0.05` | g | 356 | Verified |
| Pier Time Period $T$ ($L$ / $T$) | `1.143` / `1.333` | s | 356 | Verified |
| Pier Height $h$ ($L$ / $T$) / $I_{pier}$ | `14.320` / `16.146` / `2.26289` | m / m⁴ | 356 | Verified |
| Pier $K_{eqv}$ ($L$ / $T$) | `47328` / `42213` | kN/m | 356 | Verified |
| Left Abutment $A_h$ ($L$/$T$) / $T$ ($L$/$T$) | `0.1354`/`0.5400` / `0.532`/`0.085` | g / s | 258 | Verified |
| Left Abutment Soil Dynamic $A_h$ / $A_v$ | `0.1800` / `0.1200` | g | 258 | Verified |

## 6. Foundation Reinforcement & Factored Pile Design Forces
> Source: `sunkoshi_design_report.pdf` — Pier Pile & Pile Cap Design (PDF viewer pp. 397, 406–407). Verified visually against rendered PDF pages.

| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Pile $E$ / Moment of Inertia $I$ | `32308.25` / `0.101788` | MN/m² / m⁴ | 397 | Verified |
| Pile Clear Cover | `75` | mm | 397, 406 | Verified |
| Longitudinal Reinforcement | `40` nos. `25 mm` (`20` bundles of `2`) | — | 406 | Verified |
| Reinforcement Ratio ($\rho$) | `1.7361` | % | 406 | Verified |
| General Spiral Stirrups | `16 mm` @ `150` mm c/c | — | 407 | Verified |
| Special Confinement Spiral (top `3.6 m`) | `16 mm` @ `120` mm c/c | — | 407 | Verified |
| Seismic Factored Forces ($P_u$ / $M_u$ / $SF_u$) | `2442.66` / `1131.89` / `174.63` | kN / kN·m / kN | 406 | Verified |
| Non-Seismic Factored Forces ($P_u$ / $M_u$ / $SF_u$) | `2125.48` / `278.72` / `43.00` | kN / kN·m / kN | 406 | Verified |
| N-M Moment Capacity at $P_u = 2442.66\text{ kN}$ | `4033.46` (min $P_u$ `749.43`: `3684.56`) | kN·m | 406 | Verified |

> **All report discrepancies, typos, and OCR traps are logged in [`docs/04_failure_and_debug_log.md`](04_failure_and_debug_log.md).**
