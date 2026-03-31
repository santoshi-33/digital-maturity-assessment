# Digital Maturity Assessment of Apparel Manufacturing Suppliers

This portfolio project simulates a real PP&TD-style supplier capability mapping exercise: creating a realistic Tier 1 supplier dataset, scoring digital maturity, and translating findings into a dashboard, supplier survey, insights, and recommendations.

## What’s included

- **Mock supplier dataset (25 suppliers)**: `data/suppliers_mock.csv`
- **Scoring + analysis script** (outputs scored dataset + KPI summary): `src/digital_maturity_analysis.py`
- **Scored dataset** (includes score + category): `outputs/suppliers_scored.csv`
- **KPI summary**: `outputs/analysis_summary.md`
- **Dashboard build guide**: `docs/dashboard_build_guide.md`
- **Supplier survey questions**: `docs/supplier_survey_questions.md`
- **Insights + recommendations**: `docs/insights_recommendations.md`
- **Slide-ready outline (6–8 slides)**: `slides/slide_outline.md`

## Scoring model (max 12 points)

- **ERP System**: None=0, Other=1, Oracle=2, SAP=3  
- **PLM Usage**: No=0, Yes=2  
- **Automation Level**: Low=1, Medium=2, High=3  
- **Data Tracking**: Manual=0, Semi-Digital=1, Fully Digital=2  
- **IoT Adoption**: No=0, Yes=1  
- **RFID Usage**: No=0, Yes=1  

**Maturity category**
- **0–4**: Low
- **5–8**: Medium
- **9–12**: High

## How to run the analysis

From the project root:

```bash
python "src/digital_maturity_analysis.py"
```

Outputs:
- `outputs/suppliers_scored.csv`
- `outputs/analysis_summary.md`

