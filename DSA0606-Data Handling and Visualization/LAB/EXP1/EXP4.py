import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('EV_Charging_Sessions.csv')
df['Session_Date'] = pd.to_datetime(df['Session_Date'])
df['Month'] = df['Session_Date'].dt.strftime('%Y-%m (%b)')

highlight = df.pivot_table(index='Station_City', columns='Charger_Type', values='Energy_kWh', aggfunc='sum', fill_value=0)
monthly = df.groupby('Month')['Energy_kWh'].sum()

print("Experiment 4: Interactive Dashboard Data Summary (Tableau Equivalent)")
print()
print("Sheet 1 - Energy Highlight Table (kWh):")
print(highlight)
print()
print("Sheet 2 - Monthly Energy Trend (kWh):")
print(monthly.round(2))
print()
print("Dashboard summary plot saved as: EXP4 PLOT.png")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
im = ax1.imshow(highlight.values, cmap='YlGnBu', aspect='auto')
ax1.set_xticks(range(len(highlight.columns)))
ax1.set_xticklabels(highlight.columns)
ax1.set_yticks(range(len(highlight.index)))
ax1.set_yticklabels(highlight.index)
for i in range(len(highlight.index)):
    for j in range(len(highlight.columns)):
        ax1.text(j, i, f"{highlight.values[i, j]:.1f}", ha='center', va='center', color='black', fontweight='bold')
ax1.set_title('Sheet 1: Energy Highlight Table (kWh)')

ax2.plot(monthly.index, monthly.values, marker='o', linewidth=2, color='#1f77b4')
for x_i, y_i in zip(monthly.index, monthly.values):
    ax2.text(x_i, y_i + 1.0, f"{y_i:.1f}", ha='center', fontweight='bold')
ax2.set_ylim(0, max(monthly.values) + 12)
ax2.set_title('Sheet 2: Monthly Energy Trend (kWh)')
ax2.set_ylabel('Total Energy (kWh)')
ax2.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('EXP4 PLOT.png', dpi=150)
