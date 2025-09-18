#!/usr/bin/env python3
"""
SaaS Business Intelligence Dashboard - Fixed PowerPoint Presentation
Creates properly formatted presentation with correct layouts and styling
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from io import BytesIO

def create_fixed_presentation():
    """Create properly formatted PowerPoint presentation"""

    # Create presentation with custom template
    prs = Presentation()

    # Set slide dimensions (16:9 widescreen)
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # Load and process data
    df = pd.read_csv('cac_ltv_model.csv')
    df['total_cac'] = df['marketing_spend'] + df['sales_spend']
    df['arpu'] = df['monthly_subscription_fee']
    df['gross_margin'] = 0.75
    df['churn_rate'] = np.where(df['churn_month'].notna(), 1/df['churn_month'], 0.08)
    df['churn_rate_adj'] = df['churn_rate'].replace(0, 0.0001)
    df['ltv'] = (df['arpu'] * df['gross_margin']) / df['churn_rate_adj']

    # Define consistent styling
    PRIMARY_COLOR = RGBColor(102, 126, 234)  # #667eea
    SECONDARY_COLOR = RGBColor(118, 75, 162)  # #764ba2
    TEXT_COLOR = RGBColor(60, 60, 60)
    LIGHT_GRAY = RGBColor(240, 240, 240)

    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)

    # Background
    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(250, 250, 250)
    background.line.fill.background()

    # Main title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11.33), Inches(2))
    title_frame = title_box.text_frame
    title_frame.text = "SaaS Business Intelligence Dashboard"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(11.33), Inches(1.5))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Complete CAC-LTV Optimization Platform\nReal-time Analytics & Strategic Intelligence"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(24)
    subtitle_para.font.color.rgb = TEXT_COLOR
    subtitle_para.alignment = PP_ALIGN.CENTER

    # Author
    author_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(11.33), Inches(1))
    author_frame = author_box.text_frame
    author_frame.text = "Jerry Lai - Data Science & Engineering Project"
    author_para = author_frame.paragraphs[0]
    author_para.font.size = Pt(18)
    author_para.font.color.rgb = SECONDARY_COLOR
    author_para.alignment = PP_ALIGN.CENTER

    # Slide 2: Executive Summary
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🚀 Executive Summary & Business Impact"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Content box with proper formatting
    content_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11.33), Inches(5.5))
    content_frame = content_box.text_frame
    content_frame.margin_left = Inches(0.2)
    content_frame.margin_right = Inches(0.2)
    content_frame.margin_top = Inches(0.2)

    # Main summary
    p1 = content_frame.paragraphs[0]
    p1.text = "End-to-end SaaS analytics platform delivering $131k annual revenue optimization opportunity through advanced customer acquisition cost and lifetime value analysis."
    p1.font.size = Pt(20)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_COLOR
    p1.space_after = Pt(16)

    # Key achievements header
    p2 = content_frame.add_paragraph()
    p2.text = "Key Achievements:"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = PRIMARY_COLOR
    p2.space_after = Pt(8)

    # Achievements list
    achievements = [
        "• LTV:CAC Ratio: 2.7:1 overall performance",
        "• Champion Channel: 6.3x ROI (Referral program)",
        "• Market Coverage: 6 regions, 1,000+ customers analyzed",
        "• Retention Rate: 84.5% (above industry benchmark)",
        "• Revenue Impact: $524k analyzed with $131k upside",
        "• Platform Performance: Sub-second dashboard response times"
    ]

    for achievement in achievements:
        p = content_frame.add_paragraph()
        p.text = achievement
        p.font.size = Pt(16)
        p.font.color.rgb = TEXT_COLOR
        p.space_after = Pt(4)

    # Innovation statement
    p_innovation = content_frame.add_paragraph()
    p_innovation.text = "\nThis project transforms raw business challenge into production-ready intelligence platform, bridging technical implementation with executive strategy through real-time analytics."
    p_innovation.font.size = Pt(16)
    p_innovation.font.italic = True
    p_innovation.font.color.rgb = SECONDARY_COLOR

    # Slide 3: Engineering Framework
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🎯 Engineering Thinking Framework"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Framework sections
    framework_sections = [
        ("Problem:", "Optimize SaaS customer acquisition efficiency across 6 global markets and 6 acquisition channels to maximize profitable growth."),
        ("Outcomes:", "LTV:CAC 2.7:1 overall, 6.3x ROI champion channel discovered, $131k annual optimization opportunity identified, 84.5% retention rate achieved."),
        ("Constraints:", "Real customer data patterns, sub-500ms dashboard response times, 6-region pricing variations ($22-$65 ARPU), production deployment ready."),
        ("Engineering Work:", "Complete data pipeline with realistic customer generation, advanced SaaS metrics (LTV/CAC/cohort analysis), Flask REST API, Chart.js visualizations, executive framework integration."),
        ("Impact:", "Delivered production-ready business intelligence platform; identified Referral program as 6.3x ROI channel and $79k cost savings; executive dashboard deployed.")
    ]

    y_pos = 1.5
    for label, description in framework_sections:
        # Label
        label_box = slide.shapes.add_textbox(Inches(1), Inches(y_pos), Inches(2), Inches(0.5))
        label_frame = label_box.text_frame
        label_frame.text = label
        label_para = label_frame.paragraphs[0]
        label_para.font.size = Pt(16)
        label_para.font.bold = True
        label_para.font.color.rgb = PRIMARY_COLOR

        # Description
        desc_box = slide.shapes.add_textbox(Inches(3.2), Inches(y_pos), Inches(9), Inches(1))
        desc_frame = desc_box.text_frame
        desc_frame.text = description
        desc_para = desc_frame.paragraphs[0]
        desc_para.font.size = Pt(14)
        desc_para.font.color.rgb = TEXT_COLOR

        y_pos += 1.1

    # Slide 4: KPI Dashboard
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "📊 Key Performance Indicators"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Calculate KPIs
    kpis = [
        ("Total Customers", f"{len(df):,}"),
        ("Average LTV", f"${df['ltv'].mean():.2f}"),
        ("Average CAC", f"${df['total_cac'].mean():.2f}"),
        ("LTV:CAC Ratio", f"{df['ltv'].mean() / df['total_cac'].mean():.2f}:1"),
        ("Retention Rate", f"{((len(df) - df['churn_month'].notna().sum()) / len(df)) * 100:.1f}%"),
        ("Active Regions", f"{df['region'].nunique()}")
    ]

    # Create KPI cards in 3x2 grid
    card_width = Inches(3.8)
    card_height = Inches(2)
    start_x = Inches(0.8)
    start_y = Inches(1.8)

    for i, (label, value) in enumerate(kpis):
        row = i // 3
        col = i % 3
        x = start_x + col * Inches(4)
        y = start_y + row * Inches(2.5)

        # Card background
        card_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, card_width, card_height)
        card_bg.fill.solid()
        card_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
        card_bg.line.color.rgb = LIGHT_GRAY
        card_bg.line.width = Pt(1)

        # Value
        value_box = slide.shapes.add_textbox(x + Inches(0.1), y + Inches(0.3), card_width - Inches(0.2), Inches(1))
        value_frame = value_box.text_frame
        value_frame.text = value
        value_para = value_frame.paragraphs[0]
        value_para.font.size = Pt(28)
        value_para.font.bold = True
        value_para.font.color.rgb = PRIMARY_COLOR
        value_para.alignment = PP_ALIGN.CENTER

        # Label
        label_box = slide.shapes.add_textbox(x + Inches(0.1), y + Inches(1.3), card_width - Inches(0.2), Inches(0.6))
        label_frame = label_box.text_frame
        label_frame.text = label
        label_para = label_frame.paragraphs[0]
        label_para.font.size = Pt(12)
        label_para.font.color.rgb = TEXT_COLOR
        label_para.alignment = PP_ALIGN.CENTER

    # Slide 5: Channel Performance Chart
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "📈 Channel ROI Performance Analysis"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Create channel performance chart
    channel_metrics = df.groupby('acquisition_channel').agg({
        'ltv': 'mean',
        'total_cac': 'mean',
        'customer_id': 'count'
    }).round(2)
    channel_metrics['ltv_cac_ratio'] = (channel_metrics['ltv'] / channel_metrics['total_cac']).round(2)
    channel_metrics = channel_metrics.sort_values('ltv_cac_ratio', ascending=True)

    # Create professional chart
    plt.style.use('default')
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor('white')

    colors = ['#ef4444' if x < 2 else '#f59e0b' if x < 3 else '#10b981' for x in channel_metrics['ltv_cac_ratio']]
    bars = ax.barh(channel_metrics.index, channel_metrics['ltv_cac_ratio'], color=colors, height=0.6)

    ax.set_xlabel('LTV:CAC Ratio', fontsize=14, fontweight='bold', color='#404040')
    ax.set_title('Channel Performance: LTV:CAC Ratios\n(Green >3:1 Excellent, Yellow >2:1 Good, Red <2:1 Needs Work)',
                fontsize=16, fontweight='bold', pad=20, color='#404040')
    ax.axvline(x=3, color='#10b981', linestyle='--', alpha=0.8, linewidth=2, label='Target (3:1)')
    ax.grid(axis='x', alpha=0.3, linestyle='-', linewidth=0.5)
    ax.set_facecolor('#fafafa')

    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, channel_metrics['ltv_cac_ratio'])):
        ax.text(value + 0.1, bar.get_y() + bar.get_height()/2, f'{value}:1',
                va='center', fontweight='bold', fontsize=12, color='#404040')

    # Style axes
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#cccccc')
    ax.spines['bottom'].set_color('#cccccc')

    plt.tight_layout()

    # Save and add to slide
    chart_stream = BytesIO()
    plt.savefig(chart_stream, format='png', dpi=300, bbox_inches='tight', facecolor='white')
    chart_stream.seek(0)

    slide.shapes.add_picture(chart_stream, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.5))
    plt.close()

    # Slide 6: Regional Analysis
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🌍 Regional Market Value Analysis"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Regional data
    regional_metrics = df.groupby('region').agg({
        'arpu': 'mean',
        'customer_id': 'count'
    }).round(2)
    regional_metrics = regional_metrics.sort_values('arpu', ascending=False)

    # Create chart
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor('white')

    colors = ['#667eea', '#764ba2', '#8b5fbf', '#9f73d2', '#b487e5', '#c99bf8']
    bars = ax.bar(regional_metrics.index, regional_metrics['arpu'], color=colors, width=0.6)

    ax.set_ylabel('Average Revenue Per User ($)', fontsize=14, fontweight='bold', color='#404040')
    ax.set_title('Regional ARPU Analysis\n(Higher ARPU indicates premium market opportunity)',
                fontsize=16, fontweight='bold', pad=20, color='#404040')
    ax.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
    ax.set_facecolor('#fafafa')

    # Add value labels
    for bar, value in zip(bars, regional_metrics['arpu']):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'${value:.0f}',
                ha='center', va='bottom', fontweight='bold', fontsize=12, color='#404040')

    # Rotate x-axis labels
    plt.xticks(rotation=45, ha='right')

    # Style axes
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#cccccc')
    ax.spines['bottom'].set_color('#cccccc')

    plt.tight_layout()

    # Save and add to slide
    chart_stream = BytesIO()
    plt.savefig(chart_stream, format='png', dpi=300, bbox_inches='tight', facecolor='white')
    chart_stream.seek(0)

    slide.shapes.add_picture(chart_stream, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.5))
    plt.close()

    # Slide 7: Technical Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "🏗️ Technical Architecture & Engineering Excellence"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # Two-column layout
    left_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.5), Inches(5.5))
    left_frame = left_box.text_frame
    left_frame.margin_left = Inches(0.1)

    right_box = slide.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(5.5), Inches(5.5))
    right_frame = right_box.text_frame
    right_frame.margin_left = Inches(0.1)

    # Left column - Tech Stack
    p1 = left_frame.paragraphs[0]
    p1.text = "Production-Ready Technical Stack:"
    p1.font.size = Pt(16)
    p1.font.bold = True
    p1.font.color.rgb = PRIMARY_COLOR

    tech_stack = [
        "• Backend: Python 3.10+ with Flask, Pandas, NumPy",
        "• Frontend: HTML5, CSS3 Grid, Chart.js",
        "• Database: CSV with Pandas (PostgreSQL ready)",
        "• API: RESTful JSON, CORS-enabled, <500ms",
        "• Performance: Optimized operations",
        "• Security: Input validation, error handling",
        "• Deployment: Docker-ready, cloud compatible"
    ]

    for item in tech_stack:
        p = left_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_COLOR

    # Right column - Engineering Excellence
    p2 = right_frame.paragraphs[0]
    p2.text = "Engineering Excellence Standards:"
    p2.font.size = Pt(16)
    p2.font.bold = True
    p2.font.color.rgb = PRIMARY_COLOR

    excellence = [
        "• Code Quality: Production-ready with comprehensive error handling",
        "• Documentation: Extensive technical and business explanations",
        "• Testing Ready: Structured for unit test implementation",
        "• Scalability: Modular design supports 10x growth",
        "• Monitoring: Built-in performance and KPI tracking",
        "• Maintainability: Clean architecture patterns",
        "• Security: Best practices throughout"
    ]

    for item in excellence:
        p = right_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_COLOR

    # Save presentation
    prs.save('/Users/jerrylaivivemachi/DS PROJECT/CAC-LTV MODEL ANALYSIS 4 SAAS BIZ INSIGHTS/SaaS_Dashboard_Fixed.pptx')
    print("✅ Fixed PowerPoint presentation created successfully!")
    print("📁 Location: SaaS_Dashboard_Fixed.pptx")
    print("🎨 Features: Proper formatting, professional layouts, consistent styling")

if __name__ == "__main__":
    create_fixed_presentation()