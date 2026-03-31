## Key insights (consulting-style)

These insights are derived from the scored dataset (`outputs/suppliers_scored.csv`) and the KPI summary (`outputs/analysis_summary.md`).

### 1) ERP is common, but not standardized—creating integration and governance friction
- **80%** of suppliers use *some* ERP, but ERP is split across **SAP (28%)**, **Oracle (28%)**, **Other (24%)**, and **None (20%)**.
- This mix increases onboarding effort (interfaces, master data alignment) and makes performance benchmarking harder across the supplier base.

### 2) PLM adoption is moderate, leaving product-development collaboration uneven
- **60%** PLM adoption indicates many suppliers still rely on email/spreadsheets for spec changes, BOM handling, and sample iterations.
- This raises risk of versioning issues (spec mismatch) and longer lead times—especially under high SKU turnover.

### 3) A clear “digital maturity divide” exists, with a sizeable low-maturity tail
- Maturity categories: **Low 36%**, **Medium 20%**, **High 44%**.
- Low-maturity suppliers cluster around **no ERP**, **manual tracking**, and **low automation**, limiting transparency for order execution and issue resolution.

### 4) Automation and digital maturity move together—digitization is a leading indicator for scalable automation
- Correlation between **Automation level** and **Digital Maturity Score** is **0.87** in this sample.
- Practically: suppliers with strong digital tracking and systems integration are better positioned to justify and sustain automation investments (maintenance, data, scheduling, QA feedback loops).

### 5) The biggest operational risk is limited real-time visibility (WIP, output, bottlenecks) at low-maturity suppliers
- Manual or semi-digital tracking reduces the ability to detect delays early, control WIP, and manage quality in-line.
- This increases reliance on “heroic expediting” (manual follow-up), raising cost-to-serve and creating late-stage surprises.

---

## Recommendations for H&M PP&TD (actionable)

### 1) Establish a supplier digital baseline program (training + minimum standards)
- Define **Tier 1 digital minimums** (e.g., digital line-level output reporting, standardized production status updates, basic master data practices).
- Provide a focused enablement package: templates, playbooks, training sessions, and a simple maturity self-assessment.

### 2) Drive ERP alignment through a pragmatic interoperability strategy (not one-size-fits-all replacement)
- Standardize **data contracts** (order status, WIP, output, quality events) and master data definitions.
- Offer reference integrations (CSV-to-API, middleware patterns) for common ERP types, prioritizing high-volume suppliers.

### 3) Build a supplier digital transformation roadmap with staged investments
- Phase 1: visibility (digitize tracking, dashboards, basic data governance)  
- Phase 2: integration (ERP–MES–warehouse links, standardized reporting)  
- Phase 3: optimization (advanced planning, predictive quality/maintenance)

### 4) Incentivize automation where business case is strongest (and measurable)
- Tie incentives to measurable KPIs: output stability, defect reduction, lead time, adherence to plan.
- Use “pilot cohorts” with suppliers that already have **semi/fully digital tracking**, increasing probability of sustained results.

### 5) Implement a data integration and governance lane under PP&TD
- Create a lightweight governance model: data owners, definitions, validation checks.
- Start with a **single supplier performance dataset** (standard metrics + cadence) to reduce ambiguity and improve comparability across regions.

