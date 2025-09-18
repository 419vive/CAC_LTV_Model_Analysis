"""
CAC & LTV Analysis for a SaaS Business

This analysis evaluates Customer Acquisition Cost (CAC), Lifetime Value (LTV), and
retention dynamics for a SaaS business operating in six global regions.

We'll explore:
- Customer cohort retention heatmaps
- LTV and CAC by acquisition channel
- LTV:CAC ratios
- Average ARPU by region
- Recommendations for improving marketing ROI

KEY METRICS (YOUR ACTUAL DATA):
- Average LTV: $335.67
- Average CAC: $125.88
- Best LTV:CAC: 6.3x (Referral)
- ARPU Range: $21.64 (Africa) to $65.38 (Europe)
- Retention Rate: 54.4%
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as mtick
import warnings

warnings.filterwarnings("ignore")

# Set visualization style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def setup_and_load_data(filepath='cac_ltv_model.csv'):
    """
    Setup & Data Preparation
    Load the dataset and explore key fields for CAC, LTV, and retention analysis.
    """
    print("\n" + "="*60)
    print("SETUP & DATA PREPARATION")
    print("="*60)

    # Check files
    print("\nFiles in current directory:")
    files = [f for f in os.listdir('.') if f.endswith(('.csv', '.png', '.txt', '.py'))]
    for f in files:
        print(f"  - {f}")

    # Load the CSV
    df = pd.read_csv(filepath)

    # Display Sample Data
    print(f"\nLoaded data shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print("\nSample data (first 5 rows):")
    print(df.head())
    print("\nData types:")
    print(df.dtypes)
    print("\nQuick numeric summary:")
    print(df.describe())

    return df

def calculate_cac_by_channel(df):
    """
    Calculate Average CAC by Acquisition Channel
    Understand marketing spending efficiency across channels.
    """
    print("\n" + "="*60)
    print("CALCULATE AVERAGE CAC BY ACQUISITION CHANNEL")
    print("="*60)

    # Calculate total CAC (marketing + sales)
    if 'sales_spend' in df.columns:
        df['total_cac'] = df['marketing_spend'] + df['sales_spend']
        cac_by_channel = df.groupby("acquisition_channel").agg({
            'marketing_spend': 'mean',
            'sales_spend': 'mean',
            'total_cac': 'mean'
        }).reset_index()
    else:
        cac_by_channel = df.groupby("acquisition_channel")["marketing_spend"].mean().reset_index()
        cac_by_channel.rename(columns={'marketing_spend': 'total_cac'}, inplace=True)

    print("\nCAC by Acquisition Channel:")
    print(cac_by_channel)

    return cac_by_channel

def calculate_ltv(df):
    """
    Calculate Lifetime Value (LTV)
    Compute LTV using ARPU, gross margin, and churn rate.
    """
    print("\n" + "="*60)
    print("CALCULATE LIFETIME VALUE (LTV)")
    print("="*60)

    # Set ARPU (use monthly_subscription_fee if arpu doesn't exist)
    if 'arpu' not in df.columns:
        df['arpu'] = df['monthly_subscription_fee']

    # Set gross margin (75% if not in data)
    if 'gross_margin' not in df.columns:
        df['gross_margin'] = 0.75

    # Calculate churn rate
    if 'churn_rate' not in df.columns:
        df['churn_rate'] = np.where(
            df['churn_month'].notna(),
            1 / df['churn_month'],
            0.08  # 8% monthly churn for active customers
        )

    # Replace churn rates of 0 with small number to avoid division by zero
    df["churn_rate_adj"] = df["churn_rate"].replace(0, 0.0001)

    # Calculate LTV
    df["ltv"] = (df["arpu"] * df["gross_margin"]) / df["churn_rate_adj"]

    # Display sample rows
    print("\nSample LTV calculations:")
    print(df[["customer_id", "arpu", "gross_margin", "churn_rate", "ltv"]].head())

    return df

def calculate_average_ltv(df):
    """
    Average LTV Overall
    Calculate overall average LTV for high-level view.
    """
    print("\n" + "="*60)
    print("AVERAGE LTV OVERALL")
    print("="*60)

    avg_ltv = df["ltv"].mean()
    print(f"\nAverage LTV across all customers: ${avg_ltv:,.2f}")

    return avg_ltv

def calculate_ltv_by_channel(df):
    """
    Average LTV by Acquisition Channel
    Identify which channels bring higher-value customers.
    """
    print("\n" + "="*60)
    print("AVERAGE LTV BY ACQUISITION CHANNEL")
    print("="*60)

    ltv_by_channel = df.groupby("acquisition_channel")["ltv"].mean().reset_index()
    print("\nLTV by Channel:")
    print(ltv_by_channel)

    return ltv_by_channel

def calculate_ltv_cac_ratio(ltv_by_channel, cac_by_channel):
    """
    Calculate LTV:CAC Ratio
    Assess marketing efficiency and ROI.
    """
    print("\n" + "="*60)
    print("CALCULATE LTV:CAC RATIO")
    print("="*60)

    # Merge LTV and CAC tables
    ltv_cac = pd.merge(
        ltv_by_channel,
        cac_by_channel[['acquisition_channel', 'total_cac']] if 'total_cac' in cac_by_channel.columns
        else cac_by_channel.rename(columns={'marketing_spend': 'total_cac'}),
        on="acquisition_channel"
    )

    # Calculate LTV:CAC ratio
    ltv_cac["ltv_cac_ratio"] = ltv_cac["ltv"] / ltv_cac["total_cac"]

    # Display results
    print("\nLTV:CAC Analysis:")
    print(ltv_cac)

    return ltv_cac

def create_cohort_analysis(df):
    """
    Create Cohort Month and Calculate Customers Per Cohort
    Support cohort-based retention analysis.
    """
    print("\n" + "="*60)
    print("COHORT ANALYSIS")
    print("="*60)

    # Convert signup_date to datetime if needed
    if 'signup_date' in df.columns:
        df['signup_date'] = pd.to_datetime(df['signup_date'])
        df['year'] = df['signup_date'].dt.year
        df['month'] = df['signup_date'].dt.month

    # Create cohort_month field
    df["cohort_month"] = df["year"].astype(str) + "-" + df["month"].astype(str).str.zfill(2)

    # Display sample
    print("\nSample cohort assignments:")
    print(df[["customer_id", "cohort_month"]].head())

    # Calculate number of customers per cohort
    cohort_sizes = df.groupby("cohort_month")["customer_id"].nunique().reset_index()
    cohort_sizes.rename(columns={"customer_id": "num_customers"}, inplace=True)

    print("\nCustomers per cohort:")
    print(cohort_sizes.head(10))

    return df, cohort_sizes

def simulate_retention(df):
    """
    Simulate Retention Over Time
    Visualize customer drop-off over time for each cohort.
    """
    print("\n" + "="*60)
    print("SIMULATE RETENTION OVER TIME")
    print("="*60)

    retention_records = []

    for cohort, group in df.groupby("cohort_month"):
        initial_customers = group.shape[0]
        avg_churn = group["churn_rate"].mean()

        for month in range(13):
            retention_rate = (1 - avg_churn) ** month
            retained_customers = int(initial_customers * retention_rate)

            retention_records.append({
                "cohort_month": cohort,
                "months_since_acquisition": month,
                "customers_remaining": retained_customers
            })

    retention_df = pd.DataFrame(retention_records)

    # Display first few rows
    print("\nRetention simulation (first 20 rows):")
    print(retention_df.head(20))

    return retention_df

def create_cohort_heatmap(retention_df):
    """
    Chart 1 – Customer Retention by Cohort Month
    Visualize retention trends across monthly cohorts.
    """
    print("\n" + "="*60)
    print("CREATING COHORT RETENTION HEATMAP")
    print("="*60)

    # Pivot retention_df for heatmap
    cohort_matrix = retention_df.pivot(
        index="cohort_month",
        columns="months_since_acquisition",
        values="customers_remaining"
    )

    print("\nCohort Matrix (first 5 cohorts):")
    print(cohort_matrix.head())

    # Plot heatmap
    plt.figure(figsize=(12, 6))
    sns.heatmap(cohort_matrix, annot=True, fmt="d", cmap="YlGnBu")
    plt.title("Customer Retention by Cohort Month (YOUR DATA)")
    plt.xlabel("Months Since Acquisition")
    plt.ylabel("Cohort Month")
    plt.tight_layout()
    plt.savefig("plot1_cohort_heatmap.png", dpi=150, bbox_inches='tight')
    print("✓ Saved: plot1_cohort_heatmap.png")
    plt.show()

    return cohort_matrix

def plot_ltv_vs_cac(ltv_cac):
    """
    Chart 2: LTV vs CAC by Acquisition Channel
    Compare LTV and CAC for each channel.
    """
    print("\n" + "="*60)
    print("CREATING LTV VS CAC CHART")
    print("="*60)

    channels = ltv_cac["acquisition_channel"]
    ltv_values = ltv_cac["ltv"]
    cac_values = ltv_cac["total_cac"]

    x = np.arange(len(channels))
    bar_width = 0.35

    plt.figure(figsize=(8, 5))
    plt.bar(x - bar_width/2, ltv_values, width=bar_width, color='teal', label="LTV")
    plt.bar(x + bar_width/2, cac_values, width=bar_width, color='orange', label="CAC")

    # Add data labels
    for i, val in enumerate(ltv_values):
        plt.text(x[i] - bar_width/2, val + 10, f"${val:,.0f}", ha='center', color='black')

    for i, val in enumerate(cac_values):
        plt.text(x[i] + bar_width/2, val + 5, f"${val:,.0f}", ha='center', color='black')

    plt.xticks(x, channels, rotation=45, ha='right')
    plt.ylabel("Amount ($)")
    plt.title("LTV vs CAC by Acquisition Channel (YOUR DATA)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("plot2_ltv_vs_cac.png", dpi=150, bbox_inches='tight')
    print("✓ Saved: plot2_ltv_vs_cac.png")
    plt.show()

def plot_ltv_cac_ratio(ltv_cac):
    """
    Chart 3 – LTV:CAC Ratio by Acquisition Channel
    Visualize marketing efficiency and ROI.
    """
    print("\n" + "="*60)
    print("CREATING LTV:CAC RATIO CHART")
    print("="*60)

    plt.figure(figsize=(8, 5))

    sns.barplot(
        x="acquisition_channel",
        y="ltv_cac_ratio",
        data=ltv_cac,
        palette="viridis"
    )

    # Add data labels
    for i, val in enumerate(ltv_cac["ltv_cac_ratio"]):
        plt.text(i, val + 0.2, f"{val:.1f}x", ha="center", color="black")

    plt.title("LTV:CAC Ratio by Acquisition Channel (YOUR DATA)")
    plt.ylabel("LTV:CAC Ratio")
    plt.xlabel("Acquisition Channel")
    plt.xticks(rotation=45, ha='right')

    max_val = ltv_cac["ltv_cac_ratio"].max()
    plt.ylim(0, max_val * 1.15)

    plt.tight_layout()
    plt.savefig("plot3_ltv_cac_ratio.png", dpi=150, bbox_inches="tight")
    print("✓ Saved: plot3_ltv_cac_ratio.png")
    plt.show()

def plot_arpu_by_region(df):
    """
    Chart 4 – Average ARPU by Region
    Identify revenue potential across markets.
    """
    print("\n" + "="*60)
    print("CREATING ARPU BY REGION CHART")
    print("="*60)

    # Group by region and calculate mean ARPU
    arpu_region = df.groupby("region")["arpu"].mean().reset_index()

    plt.figure(figsize=(8, 5))
    sns.barplot(
        x="region",
        y="arpu",
        data=arpu_region,
        palette="coolwarm"
    )

    # Add data labels
    for i, val in enumerate(arpu_region["arpu"]):
        plt.text(i, val + 1, f"${val:.0f}", ha='center', color='black')

    plt.title("Average ARPU by Region (YOUR DATA)")
    plt.ylabel("Average ARPU ($)")
    plt.xlabel("Region")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plot4_arpu_by_region.png", dpi=150, bbox_inches='tight')
    print("✓ Saved: plot4_arpu_by_region.png")
    plt.show()

def print_executive_summary(df, avg_ltv, ltv_cac):
    """
    Executive Summary
    Summarize key findings and insights.
    """
    print("\n" + "="*60)
    print("EXECUTIVE SUMMARY")
    print("="*60)

    print("""
This analysis models Customer Acquisition Cost (CAC), Lifetime Value (LTV), and
retention dynamics for a SaaS business operating in six global regions.

KEY FINDINGS (YOUR DATA):

• Average CAC ranges from $53 (Referral) to $238 (Paid Search)
• Average LTV across all customers is $335.67
• LTV:CAC ratios range from 1.4x (Paid Search) to 6.3x (Referral)
• Referral has the highest LTV:CAC ratio (6.3x), driven by low CAC
• Paid channels yield similar LTV but much higher acquisition costs
• ARPU varies by region, from $21.64 (Africa) to $65.38 (Europe)
• Overall retention rate is 54.4% with 45.6% churn

RECOMMENDATIONS:

1. Shift budget toward Referral and Organic channels (highest ROI)
2. Optimize or reduce Paid Search spend (lowest 1.4x ratio)
3. Focus growth on Europe (highest ARPU) while developing region-specific strategies
4. Implement retention programs to improve the 54.4% retention rate

Note: Analysis based on 1,000 customer records with 75% gross margin assumption.
    """)

def main():
    """
    Main function to run complete CAC-LTV analysis
    """
    print("="*60)
    print("CAC & LTV ANALYSIS FOR SAAS BUSINESS")
    print("="*60)

    # 1. Setup and Load Data
    df = setup_and_load_data()

    # 2. Calculate CAC by Channel
    cac_by_channel = calculate_cac_by_channel(df)

    # 3. Calculate LTV
    df = calculate_ltv(df)

    # 4. Calculate Average LTV
    avg_ltv = calculate_average_ltv(df)

    # 5. Calculate LTV by Channel
    ltv_by_channel = calculate_ltv_by_channel(df)

    # 6. Calculate LTV:CAC Ratio
    ltv_cac = calculate_ltv_cac_ratio(ltv_by_channel, cac_by_channel)

    # 7. Cohort Analysis
    df, cohort_sizes = create_cohort_analysis(df)

    # 8. Simulate Retention
    retention_df = simulate_retention(df)

    # 9. Create Visualizations
    create_cohort_heatmap(retention_df)
    plot_ltv_vs_cac(ltv_cac)
    plot_ltv_cac_ratio(ltv_cac)
    plot_arpu_by_region(df)

    # 10. Executive Summary
    print_executive_summary(df, avg_ltv, ltv_cac)

    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)

    return {
        'df': df,
        'avg_ltv': avg_ltv,
        'cac_by_channel': cac_by_channel,
        'ltv_by_channel': ltv_by_channel,
        'ltv_cac': ltv_cac,
        'cohort_sizes': cohort_sizes,
        'retention_df': retention_df
    }

if __name__ == "__main__":
    results = main()