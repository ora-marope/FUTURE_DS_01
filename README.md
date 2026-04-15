# FUTURE_DS_01 – Business Sales Performance Analytics

**Intern:** MAROPE ORATILE
**CIN:** FIT/MAR26/DS15648
**Domain:** Data Science & Analytics – Future Interns
**Task:** Task 1 – Business Sales Performance Analytics

---

## 📌 Objective
Analyze Superstore sales data to identify revenue trends, top-selling products, high-value categories, and regional performance — ultimately providing actionable recommendations to improve profitability.

---

## 📊 Key KPIs

| Metric | Value |
|--------|-------|
| Total Sales | $2,261,537 |
| Total Profit | $388,675 |
| Total Orders | 4,922 |
| Avg Order Value | $459.48 |
| Top Region (Profit) | West |
| Top Category (Sales) | Technology |

---

## 🔍 Key Findings

### 1. Furniture Needs a Root Cause Investigation
Furniture recorded the lowest profit margin (~12%) across all categories. Before cutting investment, the business needs to understand *why* — is it high shipping costs, heavy discounting, or low demand? The answer determines whether Furniture is worth fixing or deprioritizing entirely.

### 2. Technology is the Clear Revenue Driver
Technology leads in both sales and profit return. For a business operating in a digital-first environment, this is where energy and budget should be directed. The returns are consistent and scalable — more investment in Technology inventory and marketing is likely to compound gains.

### 3. The West Region is Outperforming — and We Need to Know Why
The West region leads in profit generation. Rather than just celebrating this, the business should investigate what's driving it — is it the customer demographic, regional marketing, or product mix? Replicating those conditions in underperforming regions (like the South) could significantly lift overall profitability.

### 4. Consumer Segment Drives Volume, Corporate Drives Value
Consumers place the most orders but Corporate clients tend to have higher order values. A dual strategy — volume from Consumers, value from Corporate — creates a more resilient revenue base.

---

## 💡 Recommendations

1. **Prioritize Technology** — It delivers the best return. Increase stock depth and marketing spend here based on demand signals.
2. **Audit Furniture's cost structure** — Before writing it off, understand if profitability can be improved through better supplier pricing or reducing excessive discounts.
3. **Benchmark the West region** — Identify what's working there and build a playbook to lift other regions to similar performance.
4. **Balance is key** — No single region or category should carry the business. Decisions should aim to create sustainable performance across all segments, not just chase short-term wins in one area.

---

## 🛠️ Tools Used
- Python (pandas, numpy, matplotlib)
- Dataset: Superstore Sales Dataset (9,800 records, 2014–2017)
- Data enrichment: Profit margins applied per category (Furniture 12%, Technology 18%, Office Supplies 22%)

---

## 📁 Files

| File | Description |
|------|-------------|
| `sales_analysis.py` | Full Python analysis script |
| `train.csv` | Original Superstore dataset |
| `sales_dashboard.png` | 7-chart visual dashboard |
| `README.md` | This report |

---
## 📝 My Personal Reflection

What I learned: I originally thought we should just kill the Furniture category, but after looking at the data, I realized the smarter move is to investigate *why* it's underperforming before making a decision. That changed how I think about data analysis.

---
## ▶️ How to Run
```bash
pip install pandas numpy matplotlib
python sales_analysis.py
```
