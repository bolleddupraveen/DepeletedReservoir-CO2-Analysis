# Carbon Capture & Storage (CCS) Feasibility in Depleted Reservoirs

This project evaluates the **technical and economic feasibility** of storing CO₂ in a depleted oil reservoir.  
It integrates **reservoir engineering (capacity estimation, Monte Carlo uncertainty)** with **economic analysis (CAPEX, OPEX, cost per tonne, carbon price scenarios)**.  


## Project Files

# Data & Analysis
- **`CCS economics.xlsx`**  
  Contains storage capacity and economics calculations (deterministic + Monte Carlo percentiles).  
  Includes break-even carbon price and cost-per-tonne calculations.  

- **`vr273q_ccs_sensitivity_tornado.xlsx`**  
  Sensitivity analysis workbook.  
  Varies porosity, thickness, Sw, efficiency, and CO₂ density ±30%.  
  Includes tornado chart data.  

###  Python Script
- `CCS Economics.py` 
  Standalone Python script to compute:  
  - Deterministic storage capacity  
  - Monte Carlo simulation (P10/P50/P90)  
  - Histogram of outcomes  
  - Economic cost-per-tonne  
  - Outputs results to console and saves histogram PNG
  - 
Usage:
bash
Copy code
python CCS\ Economics.py

**Presentation**
CCS_Feasibility_Presentation.pptx
Project presentation slides covering:

Objective

Theory / Background

Workflow

Storage estimation formulas & results

Economics

Sensitivity analysis (tornado chart)

Carbon price scenarios

Results & conclusion

**Figures**
vr273q_co2_histogram.png
Monte Carlo histogram of CO₂ storage distribution (VR273_Q case study).
Shows P10, P50, P90 values with frequency distribution.

**Methodology**
Storage Estimation
Formulas used:

PV = Area × Thickness × Porosity

PV_eff = PV × (1 – Sw)

PV_CO₂ = PV_eff × Efficiency

M_CO₂ = PV_CO₂ × Density

tCO₂ = M_CO₂ ÷ 1000

**Economics**
Total OPEX = Annual OPEX × Project Life

Total Project Cost = CAPEX + Total OPEX

Cost per tonne = Total Project Cost ÷ tCO₂

Monte Carlo Summary
Samples: area, thickness, porosity, Sw, efficiency, density.

Distribution percentiles reported: P10, P50, P90.

Cost per tonne derived for each percentile.

**Results**
Deterministic storage ≈ 0.47 MtCO₂

Monte Carlo results:

P10 ≈ 0.15 MtCO₂

P50 ≈ 0.40 MtCO₂

P90 ≈ 0.67 MtCO₂

Break-even carbon price ≈ $145/tCO₂

Sensitivity Insights
Cost per tonne is most sensitive to:

Porosity

Efficiency

CO₂ Density

Sw and thickness have lesser impacts.

References
Medwin Publishers (VR273_Q Reservoir case study).

IEAGHG (2017) CCS in depleted oil & gas fields.

Economides (2012), Craft & Hawkins (1991).

Tools used: Python, Excel, PowerPoint.

**How to Run**
Clone the repo.

Install dependencies (numpy, matplotlib).

Run Python script for capacity & Monte Carlo results.

Explore Excel files for economics & sensitivity.

Review the PPT for summarized results and visuals.
