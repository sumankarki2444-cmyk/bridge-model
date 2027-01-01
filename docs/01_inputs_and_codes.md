# 01 — Verified Inputs & Governing Codes
> Every value cites its exact `ORIGINAL PDF PAGE` number in `sunkoshi_design_report.pdf` and uses SI units (`kN`, `m`, `MPa`, `kN/m³`, `deg`). Unknown or unavailable parameters are marked `MISSING`. All discrepancies, report typos, and OCR traps (`R-01` to `R-14`) are logged in [`docs/04_failure_and_debug_log.md`](04_failure_and_debug_log.md).

## Governing Design Codes
* **IRC:78** — Foundations & Substructure (Scour depth, pile design)
* **IRC:6-2017** — Loads, Seismic Parameters, Seismic + Scour Load Combinations
* **IRC:114-2018** — Seismic Design of Road Bridges (cited on p. 356)
* **Nepal Bridge Standards (NBS)** — Local bridge design requirements

---

## Block A — Hydraulics & Scour
| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| 100-Yr Return Period Flood Discharge ($Q$) | `8912` | m³/s | 19, 23, 28 | Pending_Final_Signoff |
| Design Discharge ($Q_d$, +10% sediment, +10% CC) | `10783` | m³/s | 19, 23, 29 | Pending_Final_Signoff |
| Scour Calculation Discharge ($Q_s$, +17.79%) | `10497` | m³/s | 23, 29 | Pending_Final_Signoff |
| Specific Discharge ($q$) | `60.33` | m³/s/m | 24 | Pending_Final_Signoff |
| High Flood Level w/o Bridge ($HFL_{wob}$) | `332.62` | m | 24, 28, 29 | Pending_Final_Signoff |
| High Flood Level w/ Bridge ($HFL_{wb}$) | `332.73` | m | 24, 29, 302, 325 | Pending_Final_Signoff |
| Lowest Riverbed Level (LBL) | `318.51` | m | 24, 29 | Pending_Final_Signoff |
| Mean Riverbed Level (MBL) | `318.55` | m | 24 | Pending_Final_Signoff |
| Depth of Flow (w/o / w/ bridge) | `14.11` / `14.22` | m | 24, 29 | Pending_Final_Signoff |
| Design Flow Velocity (w/o / w/ bridge) | `5.95` / `6.17` | m/s | 24, 25, 29 | Pending_Final_Signoff |
| Bed Material Size ($d_{50}$ / $d_{90}$, Hydrological) | `15.00` / `65.00` | mm | 24, 29 | Pending_Final_Signoff |
| Lacey's Silt Factor ($f$ / $K_{sf}$) | `6.82` | — | 24, 29 | Pending_Final_Signoff |
| Lacey's Mean Scour Depth below HFL ($d_{sm}$ / $Y_{ms}$) | `10.65` | m | 24 | Pending_Final_Signoff |
| Max Scour Depth — Pier from HFL ($d_{\max}$) | `21.29` | m | 28, 29 | Pending_Final_Signoff |
| Max Scour Depth — Pier from Bed Level | `7.18` *(design: `9.18` w/ +2.0 m FOS)* | m | 29 *(389, 397)* | Pending_Final_Signoff |
| Scour Level — Pier | `311.33` | m | 28, 29 | Pending_Final_Signoff |
| Max Scour Depth — Abutment from HFL ($d_{\max}$) | `13.52` | m | 28, 29 | Pending_Final_Signoff |
| Max Scour Depth — Abutment from Bed Level | `-0.59` | m | 29 | Pending_Final_Signoff |
| Scour Level — Abutment | `319.10` | m | 28, 29 | Pending_Final_Signoff |
| Linear Waterway (Calc / Design Flood / Adopted) | `236.01` / `174.00` / `200.00` | m | 19, 24, 29 | Pending_Final_Signoff |
| Freeboard (Minimum) | `2` | m | 22, 29 | Pending_Final_Signoff |

---

## Block B — Geotechnical & Boreholes (BH-1, BH-2, BH-3)

### Design Soil Parameters & Lab Findings
| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Bulk Unit Weight ($\gamma$) | `18.0` *(tested)* / `20.0` *(assumed)* | kN/m³ | 47, 56 *(389, 397)* | Pending_Final_Signoff |
| Design Friction Angle ($\phi$) | `33` *(lab: `32.8–35.2`)* | deg | 47, 56 *(80–97)* | Pending_Final_Signoff |
| Design Cohesion ($c$) | `0.0` *(BH-2 30m: `0.4`)* | kPa | 47 *(91)* | Pending_Final_Signoff |
| Geotech Particle Size ($d_m$ / $d_{10}$ / $d_{75}$ / $d_{90}$) | `24.31` / `0.5` / `37` / `53` | mm | 56 | Pending_Final_Signoff |
| Liquefaction Findings (Site Conclusion) | `Non-liquefiable` ($N_{1,60} \ge 30$, clean granular soils) | — | 39 | Verified (Team) |
| Shear-Wave Velocity ($V_s$) / Cyclic Lab Tests | `STANDARD_TBD` *(use standard correlations)* | m/s | TBD | Human Decision |

### Borehole Stratigraphy
| Borehole | Depth Interval (m) | Soil Classification | SPT / DCPT Eq. N | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **BH-1** *(Left Abut., Z=`326.6 m`, GWT=`2.5 m`)* | `0.0 – 11.0` | Boulder with sand gravel | `>50` (DCPT) | 59 | Pending_Final_Signoff |
| **BH-1** | `11.0 – 12.5` | Sand with gravel | `>50` (SPT) | 59 | Pending_Final_Signoff |
| **BH-1** | `12.5 – 25.0` | Boulder with sand gravel | `>50` (DCPT) | 59 | Pending_Final_Signoff |
| **BH-2** *(Pier, Z=`323.8 m`, GWT=`0.5 m`)* | `0.0 – 3.5` | Sand | `13` (1.5 m), `>50` (3.0 m) | 60 | Pending_Final_Signoff |
| **BH-2** | `3.5 – 6.5` | Boulder with sand gravel | `>50` (DCPT) | 60 | Pending_Final_Signoff |
| **BH-2** | `6.5 – 8.0` | Sand | `45` (SPT at 7.5 m) | 60 | Pending_Final_Signoff |
| **BH-2** | `8.0 – 15.5` | Boulder with sand gravel | `>50` (DCPT) | 60 | Pending_Final_Signoff |
| **BH-2** | `15.5 – 20.0` | Sand | `45` (16.5 m), `>50` (18–19.5 m) | 60 | Pending_Final_Signoff |
| **BH-2** | `20.0 – 30.0` | Boulder with sand gravel | `>50` (DCPT/SPT) | 60 | Pending_Final_Signoff |
| **BH-3** *(Right Abut., Z=`332.8 m`*, GWT=`9.5 m`)* | `0.0 – 3.5` | Sand with gravel | `>50` | 61 | Pending_Final_Signoff |
| **BH-3** | `3.5 – 5.0` | Sand with gravel, boulder | `>50` | 61 | Pending_Final_Signoff |
| **BH-3** | `5.0 – 8.0` | Sand | `>50` | 61 | Pending_Final_Signoff |
| **BH-3** | `8.0 – 9.5` | Sand with gravel, boulder | `>50` | 61 | Pending_Final_Signoff |
| **BH-3** | `9.5 – 15.5` | Sand | `>50` | 61 | Pending_Final_Signoff |
| **BH-3** | `15.5 – 20.0` | Sand with gravel, boulder | `>50` | 61 | Pending_Final_Signoff |
| **BH-3** | `20.0 – 25.0` | Sand | `>50` | 61 | Pending_Final_Signoff |

*\*BH-3 graphical depth scale starts at `330.0 m` vs UTM `Z = 332.8 m` (`R-10`).*

---

## Block C — Materials & Seismic (IRC:6-2017 / IRC:114-2018 / NBS)
| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Concrete Grade (Pier / Pile Cap / Piles / Deck) | `M35` ($f_{ck} = 35$) | MPa | 106, 389, 397, 400 | Pending_Final_Signoff |
| Concrete $E_{cm}$ (Deck Ref. / Pier & Pile Design) | `32` / `32.308` | GPa | 106, 356, 397 | Pending_Final_Signoff |
| Steel Grade (Reinforcement) | `Fe 500` ($f_y = 500$, $E_s = 200000$) | MPa | 106, 389, 397, 400 | Pending_Final_Signoff |
| Concrete Unit Weight / Poisson's Ratio | `25.0` *(orig: `2.5 T/m³`)* / `0.15` | kN/m³ / — | 106, 397 | Pending_Final_Signoff |
| Seismic Zone & Zone Factor ($Z$) | Zone V (`0.36`) | — | 258, 356 | Pending_Final_Signoff |
| Importance Factor ($I$, normal bridge) | `1.20` | — | 258, 356 | Pending_Final_Signoff |
| Response Reduction Factor ($R$, $L$ / $T$) | `3.00` / `1.00` | — | 258, 356 | Pending_Final_Signoff |
| Seismic Soil Type | `Type I` | — | 258, 356 | Pending_Final_Signoff |
| Damping Ratio ($\zeta$) | `5` *(human-modified; overrides 15%)* | % | N/A | Human_Modified |
| Pier $S_a/g$ (Full Scour $L$/$T$ vs No Scour $L$/$T$) | `0.875`/`0.750` vs `1.07`/`0.94` | g | 356 | Pending_Final_Signoff |
| Pier $A_h$ (Full Scour $L$/$T$ vs No Scour $L$/$T$) | `0.0630`/`0.1620` vs `0.08`/`0.20` | g | 356 | Pending_Final_Signoff |
| Pier $A_v$ (Full Scour vs No Scour) | `0.042` vs `0.05` | g | 356 | Pending_Final_Signoff |
| Pier Fundamental Time Period ($T$, $L$ / $T$) | `1.143` / `1.333` | s | 356 | Pending_Final_Signoff |

---

## Block D — Foundation & Pier Geometry
| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Bridge Span Configuration | `32.5 + 108 + 52.7` (`200.0` total) | m | 397 | Pending_Final_Signoff |
| Pier Height ($h$, $L$ / $T$) | `14.320` / `16.146` | m | 356 | Pending_Final_Signoff |
| Pier Stem Base Cross-Section | `2.800 × 2.800` | m | 397, 407 | Pending_Final_Signoff |
| Pier $I_{pier}$ / Equivalent Stiffness $K_{eqv}$ ($L$/$T$) | `2.26289` / `47328`/`42213` | m⁴ / kN/m | 356 | Pending_Final_Signoff |
| Pile Cap Dimensions ($L \times B \times H$) | `12.30 × 12.30 × 1.80` | m | 397, 406 | Pending_Final_Signoff |
| Pile Diameter ($D$) | `1.20` | m | 356, 397, 406 | Pending_Final_Signoff |
| Pile Length (from cap top / below cap bottom) | `21.8` / `20.00` | m | 356, 397 | Pending_Final_Signoff |
| Number of Piles & Layout / Spacing | `16` (`4 × 4`) @ `3.6` m c/c (`3D`) | — / m | 356, 397, 407 | Pending_Final_Signoff |
| Longitudinal Reinforcement | `40` nos. `25 mm` (`20` bundles of `2`, $\rho = 1.7361\%$) | — | 406 | Pending_Final_Signoff |
| Transverse Reinforcement (Spiral Stirrups) | `16 mm` @ `150` c/c (`120` c/c in top `3.6 m`) | mm | 407 | Pending_Final_Signoff |
| Clear Cover (Piles & Cap) | `75` | mm | 397, 406 | Pending_Final_Signoff |

---

## Block E — Superstructure & Foundation Loads
| Parameter | Value | Units | PDF Page | Status |
| :--- | :--- | :--- | :--- | :--- |
| Deck Dead Load ($G$, Seismic Wt $L$ / $T, V$) | `8979.17` / `10076.4` | kN | 356, 357, 364 | Pending_Final_Signoff |
| `SIDL-F` (Fixed, Seismic Wt $L$ / $T, V$) | `1398.88` / `1886.45` | kN | 356, 357, 364 | Pending_Final_Signoff |
| `SIDL-V` (Variable, Seismic Wt $L$ / $T, V$) | `651.23` / `982.89` | kN | 356, 357, 364 | Pending_Final_Signoff |
| Pier Cap Weight (Rect + Trap) | `2234.38 + 1335.94` | kN | 357, 364 | Pending_Final_Signoff |
| Pier Stem Weight (Seismic / Total Shaft) | `871.29` / `1742.6` | kN | 357, 364 | Pending_Final_Signoff |
| Buoyancy Load at Pier Base | `-112.9` | kN | 364 | Pending_Final_Signoff |
| Tributary `DL + appropriate LL` at Pier Top ($L$ / $T$) | `15470.9` / `18761.6` | kN | 356 | Pending_Final_Signoff |
| Braking Force at Pier Base | `241.2` | kN | 364 | Pending_Final_Signoff |
| Seismic Base Shear & Moment (Long. Summary) | `974.13` / `14160.3` | kN / kN·m | 357 | Pending_Final_Signoff |
| Factored Pile Seismic Forces ($P_u$ / $M_u$ / $SF_u$) | `2442.66` / `1131.89` / `174.63` | kN / kN·m / kN | 406 | Pending_Final_Signoff |
| Factored Pile Non-Seismic Forces ($P_u$ / $M_u$ / $SF_u$) | `2125.48` / `278.72` / `43.00` | kN / kN·m / kN | 406 | Pending_Final_Signoff |
| Governing SLS Load Combinations | `1.0(G+SIDL-F)+1.2SIDL-V+Q` (Rare/Freq); `+1.0Q` (Quasi) | — | 364 | Pending_Final_Signoff |
| ULS Max Axial Load — Basic Comb. ($P_{\max(LL)}$) | `30608.7` *(tentative; check if error)* | kN | TBD | Needs_Check_If_Error |

---

## Missing / Unresolved / Human-Modified Decisions Log
- [x] **Liquefaction Conclusion (Confirmed):** Per **PDF viewer p. 39**, clean granular soils with $N_{1,60} \ge 30$ are classified as **non-liquefiable**.
- [x] **Shear-Wave Velocity ($V_s$) & Cyclic Lab Tests:** Not in report; nothing left to hunt down. Team decided to use **standard empirical / SPT-based correlations** (no numeric value assigned yet).
- [x] **Damping Ratio ($\zeta$) — *Human-Modified*:** Team explicitly overrode to **`5%`** (instead of `15%`). **Must be noted in thesis methodology as a human engineering modification, not extracted verbatim from the design report.**
- [x] **Pier Scour Depth (`7.18 m` vs `9.18 m`, `R-05`):** Team confirmed the extra **`2.0 m`** (`9.18 = 7.18 + 2.0 m`) in the pier pile spreadsheet is an assumed **factor-of-safety margin**.
- [x] **Soil Unit Weight (`18.0` vs `20.0 kN/m³`, `R-09`):** Team confirmed **`20.0 kN/m³`** is the **assumed** unit weight in the pile design spreadsheet (Geotechnical Report gives `18.0 kN/m³`).
- [ ] **ULS Max Axial Load (`30608.7 kN`, Basic Comb. $P_{\max(LL)}$) — *Tentative / Possible Error Source*:** Team is not fully certain on the full ULS side-to-side / worst-case table (`R-16`). Flagged so we can **backtrack here first** if OpenSeesPy equilibrium or demand/capacity checks show errors.
- [ ] **Lacey's Intermediate $Y_{ms}$:** OCR/report prints `10.65 m` on p. 24 vs formula `~10.87 m` (`R-06`) — confirm visually on p. 24 if citing in appendix.
