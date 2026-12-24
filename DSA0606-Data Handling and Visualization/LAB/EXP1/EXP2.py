import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('EV_Charging_Sessions.csv')
stats = df.groupby('Charger_Type')['Duration_min'].agg(['count', 'median', 'min', 'max', 'std'])

print("Experiment 2: Violin Plot with Strip Plot Overlay")
print()
print("Summary Statistics of Duration_min by Charger_Type:")
print(stats.round(2))
print()
print("Chart saved as: EXP2 PLOT.png")

plt.figure(figsize=(8, 6))
sns.violinplot(data=df, x='Charger_Type', y='Duration_min',
               hue='Charger_Type', palette='pastel', inner='quartile', legend=False)
sns.stripplot(data=df, x='Charger_Type', y='Duration_min',
              color='black', size=8, jitter=True, alpha=0.8)

plt.title('Charging Duration by Charger Type (Violin + Strip Plot)')
plt.xlabel('Charger Type')
plt.ylabel('Duration (minutes)')
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('EXP2 PLOT.png', dpi=150)
