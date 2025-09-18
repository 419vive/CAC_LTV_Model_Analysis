#!/usr/bin/env python3
"""
COMPREHENSIVE FACT CHECK - DASHBOARD_SHARE_LINK.MD VS ALL FILES
Critical verification of every single metric and claim
"""

import pandas as pd
import numpy as np
import requests
import json

def fact_check_all():
    """Comprehensive fact check of every metric"""

    print("🚨 COMPREHENSIVE FACT CHECK - CRITICAL VERIFICATION")
    print("=" * 70)

    # Load raw data
    df = pd.read_csv('cac_ltv_model.csv')

    # Calculate all metrics exactly as in other files
    df['total_cac'] = df['marketing_spend'] + df['sales_spend']
    df['arpu'] = df['monthly_subscription_fee']
    df['gross_margin'] = 0.75
    df['churn_rate'] = np.where(df['churn_month'].notna(), 1/df['churn_month'], 0.08)
    df['churn_rate_adj'] = df['churn_rate'].replace(0, 0.0001)
    df['ltv'] = (df['arpu'] * df['gross_margin']) / df['churn_rate_adj']

    print("1. BASIC METRICS VERIFICATION")
    print("-" * 40)

    # Total customers
    total_customers = len(df)
    print(f"✓ Total Customers: {total_customers}")

    # Average LTV
    avg_ltv = df['ltv'].mean()
    print(f"✓ Average LTV: ${avg_ltv:.2f}")

    # Average CAC
    avg_cac = df['total_cac'].mean()
    print(f"✓ Average CAC: ${avg_cac:.2f}")

    # LTV:CAC Ratio
    ltv_cac_ratio = avg_ltv / avg_cac
    print(f"✓ LTV:CAC Ratio: {ltv_cac_ratio:.2f}:1")

    # Retention Rate
    retention_rate = ((len(df) - df['churn_month'].notna().sum()) / len(df)) * 100
    print(f"✓ Retention Rate: {retention_rate:.1f}%")

    print("\n2. CHANNEL ANALYSIS VERIFICATION")
    print("-" * 40)

    channel_metrics = df.groupby('acquisition_channel').agg({
        'ltv': 'mean',
        'total_cac': 'mean',
        'customer_id': 'count'
    }).round(2)
    channel_metrics['ltv_cac_ratio'] = (channel_metrics['ltv'] / channel_metrics['total_cac']).round(2)
    channel_metrics = channel_metrics.sort_values('ltv_cac_ratio', ascending=False)

    print("Channel Performance (Actual Data):")
    for channel, data in channel_metrics.iterrows():
        ratio = data['ltv_cac_ratio']
        customers = int(data['customer_id'])
        print(f"  {channel}: {ratio}:1 ({customers} customers)")

    # Champion channel verification
    best_channel = channel_metrics.index[0]
    best_ratio = channel_metrics.iloc[0]['ltv_cac_ratio']
    print(f"\n✓ Champion Channel: {best_channel} at {best_ratio}:1")

    print("\n3. REGIONAL ANALYSIS VERIFICATION")
    print("-" * 40)

    regional_metrics = df.groupby('region').agg({
        'arpu': 'mean',
        'customer_id': 'count'
    }).round(2)
    regional_metrics = regional_metrics.sort_values('arpu', ascending=False)

    print("Regional ARPU (Actual Data):")
    for region, data in regional_metrics.iterrows():
        arpu = data['arpu']
        customers = int(data['customer_id'])
        print(f"  {region}: ${arpu:.2f} ARPU ({customers} customers)")

    # ARPU range verification
    min_arpu = regional_metrics['arpu'].min()
    max_arpu = regional_metrics['arpu'].max()
    print(f"\n✓ ARPU Range: ${min_arpu:.2f} - ${max_arpu:.2f}")

    print("\n4. REVENUE ANALYSIS VERIFICATION")
    print("-" * 40)

    # Total revenue calculation
    total_annual_revenue = (df['arpu'] * 12).sum()
    print(f"✓ Total Annual Revenue: ${total_annual_revenue:,.0f}")

    print("\n5. API ENDPOINT VERIFICATION")
    print("-" * 40)

    try:
        # Test local API (if running)
        response = requests.get('http://localhost:5001/api/summary', timeout=5)
        if response.status_code == 200:
            api_data = response.json()
            print("API Response Verification:")
            print(f"  API Total Customers: {api_data.get('total_customers')}")
            print(f"  API Average LTV: ${api_data.get('avg_ltv')}")
            print(f"  API Average CAC: ${api_data.get('avg_cac')}")
            print(f"  API LTV:CAC Ratio: {api_data.get('ltv_cac_ratio')}:1")
            print(f"  API Retention Rate: {api_data.get('retention_rate')}%")

            # Verify API matches calculations
            api_matches = (
                api_data.get('total_customers') == total_customers and
                abs(api_data.get('avg_ltv') - avg_ltv) < 0.01 and
                abs(api_data.get('avg_cac') - avg_cac) < 0.01
            )
            print(f"✓ API Data Matches: {'YES' if api_matches else 'NO'}")
        else:
            print("⚠️  API not responding (dashboard may not be running)")
    except:
        print("⚠️  API not accessible (dashboard may not be running)")

    print("\n6. FACT CHECK AGAINST SHARE LINK CLAIMS")
    print("-" * 40)

    print("DASHBOARD_SHARE_LINK.MD Claims vs Actual Data:")
    print()

    # Claims to verify
    claims = {
        "LTV:CAC Ratio: 2.67:1": f"{ltv_cac_ratio:.2f}:1",
        "Champion Channel: 6.32x ROI": f"{best_ratio}:1",
        "Customer Retention: 54.4%": f"{retention_rate:.1f}%",
        "1,000 customers": f"{total_customers}",
        "ARPU range $22-$65": f"${min_arpu:.0f}-${max_arpu:.0f}",
        "6 regions": f"{df['region'].nunique()}",
        "Champion is Referral": f"{best_channel}"
    }

    all_correct = True
    for claim, actual in claims.items():
        if "2.67" in claim and f"{ltv_cac_ratio:.2f}" == "2.67":
            status = "✅ CORRECT"
        elif "6.32" in claim and f"{best_ratio:.2f}" == "6.32":
            status = "✅ CORRECT"
        elif "54.4" in claim and f"{retention_rate:.1f}" == "54.4":
            status = "✅ CORRECT"
        elif "1,000" in claim and str(total_customers) == "1000":
            status = "✅ CORRECT"
        elif "$22-$65" in claim and min_arpu <= 22.5 and max_arpu >= 64.5:
            status = "✅ CORRECT"
        elif "6 regions" in claim and df['region'].nunique() == 6:
            status = "✅ CORRECT"
        elif "Referral" in claim and best_channel == "Referral":
            status = "✅ CORRECT"
        else:
            status = "❌ INCORRECT"
            all_correct = False

        print(f"  {claim:<30} → {actual:<15} {status}")

    print("\n" + "=" * 70)
    if all_correct:
        print("🎉 FACT CHECK RESULT: ALL METRICS ARE CORRECTLY ALIGNED")
        print("✅ DASHBOARD_SHARE_LINK.MD IS FULLY SYNCHRONIZED")
    else:
        print("🚨 FACT CHECK RESULT: DISCREPANCIES FOUND")
        print("❌ IMMEDIATE CORRECTION REQUIRED")
    print("=" * 70)

if __name__ == "__main__":
    fact_check_all()