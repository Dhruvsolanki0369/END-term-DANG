import pandas as pd
import numpy as np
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

print(gym)
df = pd.DataFrame(gym)
df['plan'] = df['plan'].str.strip().str.title()
print("\nAFTER CLEANING PLAN:")
print(df)
missing = df['visits'].isna()
filled_members = df.loc[missing, ['member', 'plan']].copy()
plan_median = df.groupby('plan')['visits'].transform('median')
df['visits'] = df['visits'].fillna(plan_median)
filled_members['filled_visits'] = plan_median[missing]
print("\nMEMBERS WITH FILLED VISITS:")
print(filled_members)
print("\nAFTER FILLING MISSING VISITS:")
print(df)
df['join_date'] = pd.to_datetime(df['join_date'])
df['join_month'] = df['join_date'].dt.month_name()
reference_date = pd.Timestamp('2026-12-01')
df['days_member'] = (
    reference_date - df['join_date']
).dt.days
print("\nAFTER DATE CONVERSION:")
print(df)
df['fee_per_visit'] = (
    df['fee'] / df['visits'].replace(0, np.nan)
).round(2)
print("\nFEE PER VISIT:")
print(df)
plan_summary = (
    df.groupby('plan')
    .agg(
        members=('member', 'count'),
        avg_visits=('visits', 'mean'),
        total_fee=('fee', 'sum')
    )
    .sort_values(
        by='total_fee',
        ascending=False
    )
)
print("\nPLAN SUMMARY:")
print(plan_summary)
pivot_table = pd.pivot_table(
    df,
    index='join_month',
    columns='plan',
    values='member',
    aggfunc='count',
    fill_value=0
)
print("\nPIVOT TABLE:")
print(pivot_table)
print("\nFINAL CLEANED DATAFRAME:")
print(df)

