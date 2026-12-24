import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('EV_Charging_Sessions.csv')
df['Cost_per_kWh'] = df['Cost_Rs'] / df['Energy_kWh']

city_avg = (
    df.groupby('Station_City')['Cost_per_kWh']
    .mean()
    .sort_values(ascending=False)
)

print("Experiment 3: Cost per kWh & Cleveland Dot Plot")
print()
print("Average Cost per kWh by Station City (Rs/kWh):")
print(city_avg.round(2))
print()
print("Session-level Cost per kWh:")
print(df[['Session_ID', 'Station_City', 'Charger_Type', 'Cost_per_kWh']].round(2).to_string(index=False))
print()
print("Chart saved as: EXP3 PLOT.png")

plt.figure(figsize=(8, 4.5))
y_pos = range(len(city_avg))
plt.hlines(y=y_pos, xmin=14.0, xmax=city_avg.values, color='gray', linestyle='--', linewidth=1.5)
plt.scatter(city_avg.values, y_pos, color='#d62728', s=120, zorder=3)

for y, val in zip(y_pos, city_avg.values):
    plt.text(val + 0.04, y, f'Rs.{val:.2f}/kWh', va='center', fontsize=10, fontweight='bold')

plt.yticks(y_pos, city_avg.index)
plt.gca().invert_yaxis()
plt.xlim(14.0, 16.5)
plt.xlabel('Average Cost per kWh (Rs)')
plt.title('Cleveland Dot Plot: Average Cost per kWh by Station City')
plt.grid(axis='x', linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('EXP3 PLOT.png', dpi=150)
