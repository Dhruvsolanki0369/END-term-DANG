
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

gym = pd.DataFrame({
    'member': ['Riya', 'Aman', 'Kunal', 'Sana', 'Dev', 'Isha', 'Neel', 'Tara'],

    'plan': [' Gold', 'silver', 'GOLD', 'Silver ', 'platinum', 'gold', 'Silver', 'Platinum'],

    'fee': [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],

    'visits': [22, 10, np.nan, 15, 28, np.nan, 8, 25],

    'join_date': [
        '2026-07-05', '2026-07-18', '2026-08-02', '2026-08-20',
        '2026-09-01', '2026-09-15', '2026-10-03', '2026-10-21'
    ],

    'age': [24, 31, 28, 22, 35, 27, 40, 30]
})


print("ORIGINAL DATA:")
print(gym)

gym['plan'] = gym['plan'].str.strip().str.title()
gym['visits'] = gym['visits'].fillna(
    gym.groupby('plan')['visits'].transform('median')
)


print("\nCLEANED DATA:")
print(gym)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

fee_data = gym.groupby('plan')['fee'].sum()

axes[0, 0].bar(
    fee_data.index,
    fee_data.values,
    color='skyblue',
    edgecolor='black'
)

axes[0, 0].set_title('Total Fee per Plan')
axes[0, 0].set_xlabel('Plan')
axes[0, 0].set_ylabel('Total Fee')
axes[0, 0].grid(axis='y', alpha=0.3)


sns.histplot(
    data=gym,
    x='age',
    bins=5,
    color='orange',
    edgecolor='black',
    ax=axes[0, 1]
)

axes[0, 1].set_title('Age Distribution')
axes[0, 1].set_xlabel('Age')
axes[0, 1].set_ylabel('Frequency')

sns.scatterplot(
    data=gym,
    x='age',
    y='visits',
    hue='plan',
    s=100,
    ax=axes[1, 0]
)

axes[1, 0].set_title('Age vs Visits by Plan')
axes[1, 0].set_xlabel('Age')
axes[1, 0].set_ylabel('Visits')


sns.boxplot(
    data=gym,
    x='plan',
    y='visits',
    hue='plan',
    legend=False,
    palette='Set2',
    ax=axes[1, 1]
)

axes[1, 1].set_title('Visits per Plan')
axes[1, 1].set_xlabel('Plan')
axes[1, 1].set_ylabel('Visits')

plt.suptitle(
    'GYM MEMBERSHIP VISUALISATION REPORT',
    fontsize=16,
    fontweight='bold'
)

plt.tight_layout()

plt.savefig('gym_report.png', dpi=300, bbox_inches='tight')

plt.show()

total_fee = gym.groupby('plan')['fee'].sum()

avg_visits = gym.groupby('plan')['visits'].mean()


print("\nTOTAL FEE PER PLAN:")
print(total_fee)

print("\nAVERAGE VISITS PER PLAN:")
print(avg_visits)



highest_fee_plan = total_fee.idxmax()
highest_fee = total_fee.max()


highest_visit_plan = avg_visits.idxmax()
highest_visits = avg_visits.max()


print("\nFINAL ANSWERS:")

print(
    "Highest Total Fee:",
    highest_fee_plan,
    "=",
    highest_fee
)

print(
    "Highest Average Visits:",
    highest_visit_plan,
    "=",
    highest_visits
)
