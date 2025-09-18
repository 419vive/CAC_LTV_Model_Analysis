import pandas as pd
import numpy as np

# Load and calculate actual metrics
df = pd.read_csv('cac_ltv_model.csv')
df['total_cac'] = df['marketing_spend'] + df['sales_spend']
df['arpu'] = df['monthly_subscription_fee']
df['gross_margin'] = 0.75
df['churn_rate'] = np.where(df['churn_month'].notna(), 1/df['churn_month'], 0.08)
df['churn_rate_adj'] = df['churn_rate'].replace(0, 0.0001)
df['ltv'] = (df['arpu'] * df['gross_margin']) / df['churn_rate_adj']

print('ACTUAL METRICS FROM DATA:')
print(f'Total Customers: {len(df)}')
print(f'Average LTV: ${df["ltv"].mean():.2f}')
print(f'Average CAC: ${df["total_cac"].mean():.2f}')
print(f'LTV:CAC Ratio: {df["ltv"].mean() / df["total_cac"].mean():.2f}:1')

# Retention calculation
retention_rate = ((len(df) - df['churn_month'].notna().sum()) / len(df)) * 100
print(f'Retention Rate: {retention_rate:.1f}%')

# Channel analysis
channel_metrics = df.groupby('acquisition_channel').agg({
    'ltv': 'mean',
    'total_cac': 'mean'
}).round(2)
channel_metrics['ltv_cac_ratio'] = (channel_metrics['ltv'] / channel_metrics['total_cac']).round(2)
print('\nCHANNEL RATIOS:')
for channel, ratio in channel_metrics['ltv_cac_ratio'].sort_values(ascending=False).items():
    print(f'{channel}: {ratio}:1')

# Regional ARPU
regional_metrics = df.groupby('region')['arpu'].mean().sort_values(ascending=False)
print('\nREGIONAL ARPU:')
for region, arpu in regional_metrics.items():
    print(f'{region}: ${arpu:.2f}')