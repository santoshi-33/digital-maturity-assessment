## Dashboard design (Power BI / Tableau / Excel)

### Data to use

Use `outputs/suppliers_scored.csv` (already contains `Digital_Maturity_Score` and `Maturity_Category`).

Recommended data types:
- `Supplier_ID`: Text
- `Supplier_Name`: Text
- `Country`: Text
- `ERP_System`: Text
- `PLM_Usage`, `IoT_Adoption`, `RFID_Usage`: Text (Yes/No)
- `Automation_Level`, `Data_Tracking`: Text
- `Production_Capacity`, `Workforce_Size`, `Digital_Maturity_Score`: Whole number

### KPI cards (3)

#### KPI 1 — Avg Digital Maturity Score
- **Visual**: Card
- **Field**: Average of `Digital_Maturity_Score`
- **Format**: 2 decimals, subtitle “out of 12”

#### KPI 2 — % ERP Adoption
Define ERP adoption as **ERP_System ≠ "None"**.

Power BI approach:
- Create a measure:
  - `ERP Adoption % = DIVIDE(CALCULATE(COUNTROWS(Suppliers), Suppliers[ERP_System] <> "None"), COUNTROWS(Suppliers))`
- **Visual**: Card
- **Field**: `ERP Adoption %` formatted as %

Tableau/Excel approach:
- Create a calculated field/column `ERP_Adopted` = 1 if ERP_System not None else 0.
- KPI = average of `ERP_Adopted`.

#### KPI 3 — % PLM Adoption
- Create a measure/field:
  - PLM adoption = % where `PLM_Usage` = Yes
- **Visual**: Card

---

### Charts (4)

#### Chart 1 — Bar chart: Suppliers by Maturity Category
Goal: show distribution of Low / Medium / High.

- **Visual**: Clustered column chart (or bar chart)
- **Axis**: `Maturity_Category`
- **Values**: Count of `Supplier_ID`
- **Sort**: Custom order Low → Medium → High
- **Optional**: data labels on

#### Chart 2 — Pie chart (or donut): ERP system distribution
Goal: show SAP vs Oracle vs Other vs None.

- **Visual**: Pie/Donut
- **Legend**: `ERP_System`
- **Values**: Count of `Supplier_ID`
- **Optional**: show percent + count in tooltip

#### Chart 3 — Stacked bar: Automation vs Data Tracking
Goal: show whether higher automation aligns with digital tracking.

- **Visual**: Stacked column chart
- **Axis**: `Automation_Level` (Low/Medium/High)
- **Legend (stack)**: `Data_Tracking` (Manual/Semi-Digital/Fully Digital)
- **Values**: Count of `Supplier_ID`
- **Optional**: 100% stacked version to compare proportions cleanly

#### Chart 4 — Country-wise comparison
Goal: compare maturity by country (and reveal clusters/risk geographies).

Option A (recommended): Average score by country
- **Visual**: Bar chart
- **Axis**: `Country`
- **Values**: Average of `Digital_Maturity_Score`
- **Sort**: descending by average score
- **Optional**: add tooltips (ERP %, PLM %, supplier count)

Option B: Map (if allowed)
- **Visual**: Filled map
- **Location**: `Country`
- **Color**: Average `Digital_Maturity_Score`
- **Size**: Count of `Supplier_ID`

---

### Filters (slicers)

Add slicers to make the dashboard feel “real operational”:
- `Country`
- `ERP_System`
- `Maturity_Category`
- `Automation_Level`
- `PLM_Usage`

---

### Layout suggestion (one-page executive view)

Top row: KPI cards (Avg score | % ERP | % PLM)  
Middle row: Suppliers by maturity category (bar) | ERP distribution (donut)  
Bottom row: Automation vs Data tracking (stacked) | Country-wise average score (bar/map)

