from __future__ import annotations

import csv
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = ROOT / "data" / "suppliers_mock.csv"
OUTPUTS_DIR = ROOT / "outputs"
ENRICHED_CSV_PATH = OUTPUTS_DIR / "suppliers_scored.csv"
SUMMARY_MD_PATH = OUTPUTS_DIR / "analysis_summary.md"


ERP_SCORES = {"None": 0, "Other": 1, "Oracle": 2, "SAP": 3}
PLM_SCORES = {"No": 0, "Yes": 2}
AUTOMATION_SCORES = {"Low": 1, "Medium": 2, "High": 3}
DATA_TRACKING_SCORES = {"Manual": 0, "Semi-Digital": 1, "Fully Digital": 2}
YES_NO_SCORES = {"No": 0, "Yes": 1}


@dataclass(frozen=True)
class Supplier:
    Supplier_ID: str
    Supplier_Name: str
    Country: str
    ERP_System: str
    PLM_Usage: str
    Automation_Level: str
    Data_Tracking: str
    IoT_Adoption: str
    RFID_Usage: str
    Production_Capacity: int
    Workforce_Size: int


def maturity_score(s: Supplier) -> int:
    return (
        ERP_SCORES[s.ERP_System]
        + PLM_SCORES[s.PLM_Usage]
        + AUTOMATION_SCORES[s.Automation_Level]
        + DATA_TRACKING_SCORES[s.Data_Tracking]
        + YES_NO_SCORES[s.IoT_Adoption]
        + YES_NO_SCORES[s.RFID_Usage]
    )


def maturity_category(score: int) -> str:
    if 0 <= score <= 4:
        return "Low"
    if 5 <= score <= 8:
        return "Medium"
    return "High"


def pearson_corr(xs: list[float], ys: list[float]) -> float:
    if len(xs) != len(ys) or len(xs) < 2:
        return float("nan")
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    denx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    deny = math.sqrt(sum((y - my) ** 2 for y in ys))
    if denx == 0 or deny == 0:
        return float("nan")
    return num / (denx * deny)


def load_suppliers(path: Path) -> list[Supplier]:
    suppliers: list[Supplier] = []
    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            suppliers.append(
                Supplier(
                    Supplier_ID=row["Supplier_ID"].strip(),
                    Supplier_Name=row["Supplier_Name"].strip(),
                    Country=row["Country"].strip(),
                    ERP_System=row["ERP_System"].strip(),
                    PLM_Usage=row["PLM_Usage"].strip(),
                    Automation_Level=row["Automation_Level"].strip(),
                    Data_Tracking=row["Data_Tracking"].strip(),
                    IoT_Adoption=row["IoT_Adoption"].strip(),
                    RFID_Usage=row["RFID_Usage"].strip(),
                    Production_Capacity=int(row["Production_Capacity"]),
                    Workforce_Size=int(row["Workforce_Size"]),
                )
            )
    return suppliers


def write_enriched_csv(suppliers: list[Supplier]) -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "Supplier_ID",
        "Supplier_Name",
        "Country",
        "ERP_System",
        "PLM_Usage",
        "Automation_Level",
        "Data_Tracking",
        "IoT_Adoption",
        "RFID_Usage",
        "Production_Capacity",
        "Workforce_Size",
        "Digital_Maturity_Score",
        "Maturity_Category",
    ]
    with ENRICHED_CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for s in suppliers:
            score = maturity_score(s)
            writer.writerow(
                {
                    **s.__dict__,
                    "Digital_Maturity_Score": score,
                    "Maturity_Category": maturity_category(score),
                }
            )


def format_pct(n: int, d: int) -> str:
    if d == 0:
        return "0.0%"
    return f"{(n / d) * 100:.1f}%"


def write_summary_md(suppliers: list[Supplier]) -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    n = len(suppliers)

    erp_any = sum(1 for s in suppliers if s.ERP_System != "None")
    erp_dist = Counter(s.ERP_System for s in suppliers)

    plm_yes = sum(1 for s in suppliers if s.PLM_Usage == "Yes")

    scores = [maturity_score(s) for s in suppliers]
    avg_score = mean(scores) if scores else 0.0

    cats = Counter(maturity_category(sc) for sc in scores)

    auto_numeric = [AUTOMATION_SCORES[s.Automation_Level] for s in suppliers]
    corr_auto_score = pearson_corr([float(x) for x in auto_numeric], [float(y) for y in scores])

    auto_vs_tracking: dict[str, Counter[str]] = defaultdict(Counter)
    for s in suppliers:
        auto_vs_tracking[s.Automation_Level][s.Data_Tracking] += 1

    lines: list[str] = []
    lines.append("## Digital Maturity Assessment — Analysis Summary")
    lines.append("")
    lines.append("### KPI snapshot")
    lines.append(f"- **Suppliers assessed**: {n}")
    lines.append(f"- **% using any ERP (SAP/Oracle/Other)**: {format_pct(erp_any, n)}")
    lines.append(f"- **% PLM adoption (Yes)**: {format_pct(plm_yes, n)}")
    lines.append(f"- **Average digital maturity score (out of 12)**: {avg_score:.2f}")
    lines.append("")
    lines.append("### ERP distribution")
    for key in ["SAP", "Oracle", "Other", "None"]:
        lines.append(f"- **{key}**: {erp_dist.get(key, 0)} ({format_pct(erp_dist.get(key, 0), n)})")
    lines.append("")
    lines.append("### Maturity category distribution")
    for key in ["Low", "Medium", "High"]:
        lines.append(f"- **{key}**: {cats.get(key, 0)} ({format_pct(cats.get(key, 0), n)})")
    lines.append("")
    lines.append("### Relationship check")
    if math.isnan(corr_auto_score):
        lines.append("- **Correlation (Automation vs Digital Maturity Score)**: n/a")
    else:
        lines.append(f"- **Correlation (Automation vs Digital Maturity Score)**: {corr_auto_score:.2f}")
    lines.append("")
    lines.append("### Automation vs Data Tracking (counts)")
    for auto_level in ["Low", "Medium", "High"]:
        c = auto_vs_tracking.get(auto_level, Counter())
        lines.append(
            f"- **{auto_level}**: Manual={c.get('Manual', 0)}, Semi-Digital={c.get('Semi-Digital', 0)}, Fully Digital={c.get('Fully Digital', 0)}"
        )
    lines.append("")
    SUMMARY_MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    suppliers = load_suppliers(DATASET_PATH)
    write_enriched_csv(suppliers)
    write_summary_md(suppliers)
    print(f"Wrote: {ENRICHED_CSV_PATH}")
    print(f"Wrote: {SUMMARY_MD_PATH}")


if __name__ == "__main__":
    main()

