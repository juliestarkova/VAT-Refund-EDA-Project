# 📊 Strategic Audit & Optimization of VAT Refund Services
### End-to-End Data Intelligence: Python Pipeline | SQL Modeling | Power BI Analytics

## 🎯 Project Overview & Business Context
In the fuel card distribution sector, VAT refund processing is a critical value-added service that drives client retention. However, the original process suffered from fragmented reporting, regional data inconsistencies, and a lack of visibility into administrative efficiency.

**The Challenges:**
* **Fragmented Data Sources:** Information was scattered across annual spreadsheets with inconsistent naming conventions.
* **Currency Complexity:** Difficulty in consolidating cross-border records (HUF, PLN) into a unified EUR reporting base.
* **Operational "Waste":** A high volume of documents were being processed but never submitted due to minimum tax thresholds, leading to "sunk" labor costs.

## 🚀 Key Business Impact
* **Efficiency Gains:** Identified over **417.5 man-hours** of redundant administrative effort.
* **Operational Optimization:** Quantified "Waste" patterns, identifying a specific client cluster responsible for over **1,400 ineligible documents** annually.
* **Geographical Intelligence:** Mapped the revenue footprint in the Czech market to identify regional growth hubs.

---

## 🏗️ Technical Architecture

### 1. Robust Data Pipeline (Python)
Instead of simple cleaning, I engineered a modular ETL pipeline to ensure data integrity and security:
* **Reconciliation Logic:** Scripts identified and harmonized inconsistent Sales Representative and Client names across different systems.
* **Automated Anonymization:** Implemented a **Mapping Table strategy** to separate sensitive raw data from the analytical model (GDPR-compliant).
* **ARES API Integration:** Automated the retrieval of ZIP codes and entity data from the Czech Economic Entities Registry (ARES) for precise spatial analysis.

### 2. Analytical Engine (SQL)
Developed a robust layer of SQL Views to serve as the **"Single Source of Truth"**:
* **FX Normalization:** Dynamic conversion of historical amounts into EUR using custom lookup tables.
* **KPI Engineering:** Defined critical metrics such as **Ineligibility Rate (Waste %)** and **Processing Lead Time** (authority responsiveness).

---

## 📈 Deep Insights & Visual Analysis

> *Main dashboards showcasing financial KPIs, regional distribution, and success rates.*

![Main dashboard](03_power_bi/screenshots/vat_admin.png)

![Waste](03_power_bi/screenshots/waste.png)

![Map](03_power_bi/screenshots/map.png)
### 🔍 Strategic Findings:
* **Administrative Drain:** The analysis quantified that **417.5 man-hours** were spent on non-recoverable documents. This represents a massive opportunity for cost-saving through client education.
* **Authority Benchmarking:** Identified **Austria** as the most consistent authority (avg. **36 days** processing time), while **Spain** showed the most significant progress in reducing bureaucratic delays.
* **Revenue Anomalies:** Explained cases where success rates exceeded 100% due to positive **FX gains**, shifting management's perspective on currency volatility.

---

## 💡 Strategic Recommendations (Action Plan)

Based on the data-driven insights, I proposed the following actions:
1.  **Eliminate "Dead" Processing:** Implement a threshold filter for clients from countries like Switzerland or Greece. **Potential savings: Hundreds of hours annually.**
2.  **Targeted Client Conversion:** Focus on the top 3 inefficient clients (**F_0196, F_0255, F_0106**) to improve document quality at the source.
3.  **Expansion Strategy:** Utilize the density map to target the **Karlovy Vary region** and regions bordering Austria, where operational efficiency is highest.

---

## 📂 Repository Structure
* **`01_python_pipeline/`**: Modular scripts for ETL, ARES enrichment, and anonymization.
* **`02_sql_logic/`**: SQL definitions and standardized "Database Ready" datasets.
* **`03_power_bi/`**: The final `.pbix` report and the data sources it consumes.
* **`docs/`**: Full project write-up (PDF) and technical documentation.

---

## ⚠️ Data Privacy Note
To protect commercial sensitivity and personal data, **raw datasets are not included** in this repository. All Python scripts and SQL queries are fully provided to demonstrate the methodology, coding logic, and analytical approach used in the project.