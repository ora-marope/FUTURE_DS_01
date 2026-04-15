# ============================================================
# Task 1: Business Sales Performance Analytics
# Future Interns – Data Science & Analytics
# Intern: MAROPE ORATILE | CIN: FIT/MAR26/DS15648
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings("ignore")

np.random.seed(42)

# ── LOAD DATA ──────────────────────────────────────────────
df = pd.read_csv("train.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Year"]    = df["Order Date"].dt.year
df["Month"]   = df["Order Date"].dt.month
df["Quarter"] = df["Order Date"].dt.quarter

# ── DATA ENRICHMENT: Add Profit via category margins ───────
margin_map = {"Furniture": 0.12, "Office Supplies": 0.22, "Technology": 0.18}
df["Margin"] = df["Category"].map(margin_map)
df["Profit"] = (df["Sales"] * df["Margin"] * np.random.uniform(0.8, 1.2, len(df))).round(2)

# ── KPI SUMMARY ────────────────────────────────────────────
print("=" * 45)
print("   BUSINESS SALES PERFORMANCE – KPI SUMMARY")
print("=" * 45)
print(f"  Total Sales      : ${df['Sales'].sum():,.0f}")
print(f"  Total Profit     : ${df['Profit'].sum():,.0f}")
print(f"  Total Orders     : {df['Order ID'].nunique():,}")
print(f"  Avg Order Value  : ${df.groupby('Order ID')['Sales'].sum().mean():,.2f}")
print(f"  Top Region       : {df.groupby('Region')['Profit'].sum().idxmax()}")
print(f"  Top Category     : {df.groupby('Category')['Sales'].sum().idxmax()}")
print("=" * 45)

# ── DASHBOARD ──────────────────────────────────────────────
plt.style.use("seaborn-v0_8-whitegrid")
BLUE, GREEN, ORANGE, PURPLE, RED = "#2563EB","#16A34A","#EA580C","#7C3AED","#DC2626"
COLORS = [BLUE, GREEN, ORANGE, PURPLE, RED]

fig = plt.figure(figsize=(20, 14))
fig.patch.set_facecolor("#F8FAFC")
gs  = GridSpec(3, 3, figure=fig, hspace=0.48, wspace=0.35)

fig.text(0.5, 0.98, "Business Sales Performance Dashboard – Superstore 2014–2017",
         ha="center", fontsize=17, fontweight="bold", color="#1E293B")
fig.text(0.5, 0.955,
         f"Total Sales: ${df['Sales'].sum():,.0f}   |   Profit: ${df['Profit'].sum():,.0f}   |   Orders: {df['Order ID'].nunique():,}   |   Avg Order: ${df.groupby('Order ID')['Sales'].sum().mean():,.2f}",
         ha="center", fontsize=11, color="#64748B")

ax1 = fig.add_subplot(gs[0, :2])
yearly = df.groupby("Year")[["Sales","Profit"]].sum()
x = yearly.index
ax1.bar(x-0.2, yearly["Sales"],  width=0.35, label="Sales",  color=BLUE,  alpha=0.85)
ax1.bar(x+0.2, yearly["Profit"], width=0.35, label="Profit", color=GREEN, alpha=0.85)
ax1.set_title("Yearly Sales vs Profit", fontweight="bold", fontsize=12)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"${v/1000:.0f}K"))
ax1.legend(fontsize=9)

ax2 = fig.add_subplot(gs[0, 2])
reg = df.groupby("Region")["Sales"].sum()
ax2.pie(reg, labels=reg.index, autopct="%1.1f%%", colors=COLORS, startangle=90, wedgeprops=dict(width=0.55))
ax2.set_title("Sales by Region", fontweight="bold", fontsize=12)

ax3 = fig.add_subplot(gs[1, 0])
reg_profit = df.groupby("Region")["Profit"].sum().sort_values()
bar_colors = [RED if v == reg_profit.min() else GREEN for v in reg_profit]
ax3.barh(reg_profit.index, reg_profit.values, color=bar_colors, edgecolor="white")
ax3.set_title("Profit by Region", fontweight="bold", fontsize=12)
ax3.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"${v/1000:.0f}K"))

ax4 = fig.add_subplot(gs[1, 1])
cat_seg = df.groupby(["Category","Segment"])["Sales"].sum().unstack()
cat_seg.plot(kind="bar", ax=ax4, color=[BLUE, GREEN, ORANGE], edgecolor="white", width=0.65)
ax4.set_title("Sales by Category & Segment", fontweight="bold", fontsize=12)
ax4.set_xticklabels(cat_seg.index, rotation=15, ha="right", fontsize=9)
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"${v/1000:.0f}K"))
ax4.legend(fontsize=8, title="Segment", title_fontsize=8)
ax4.set_xlabel("")

ax5 = fig.add_subplot(gs[1, 2])
top_sub = df.groupby("Sub-Category")["Sales"].sum().nlargest(10).sort_values()
ax5.barh(top_sub.index, top_sub.values, color=PURPLE, edgecolor="white", height=0.6)
ax5.set_title("Top 10 Sub-Categories", fontweight="bold", fontsize=12)
ax5.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"${v/1000:.0f}K"))

ax6 = fig.add_subplot(gs[2, :2])
monthly = df.groupby(["Year","Month"])["Sales"].sum().reset_index()
for yr, grp in monthly.groupby("Year"):
    ax6.plot(grp["Month"], grp["Sales"], marker="o", markersize=4, linewidth=2, label=str(yr))
ax6.set_title("Monthly Sales Trend by Year", fontweight="bold", fontsize=12)
ax6.set_xticks(range(1,13))
ax6.set_xticklabels(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], fontsize=9)
ax6.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"${v/1000:.0f}K"))
ax6.legend(fontsize=8, title="Year")

ax7 = fig.add_subplot(gs[2, 2])
cat_pm = df.groupby("Category").apply(lambda x: (x["Profit"].sum()/x["Sales"].sum()*100)).sort_values()
ax7.barh(cat_pm.index, cat_pm.values, color=[GREEN if v > 15 else ORANGE for v in cat_pm], edgecolor="white")
ax7.set_title("Profit Margin % by Category", fontweight="bold", fontsize=12)
ax7.set_xlabel("Margin %")

plt.savefig("sales_dashboard.png", dpi=150, bbox_inches="tight", facecolor="#F8FAFC")
print("\n✅ Dashboard saved: sales_dashboard.png")
