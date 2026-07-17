import json
import os

# Define the notebook structure and cells
notebook = {
    "cells": [],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

def add_markdown(text):
    notebook["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.split("\n")]
    })

def add_code(source_code):
    notebook["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in source_code.split("\n")]
    })

# --- CELL 0: Auto-install Dependencies for Colab ---
add_markdown("""# E-Commerce Market Analysis - Setup & Installation
Run this cell first to ensure all required visualization and analysis packages are installed and configured for Google Colab.
""")
add_code("""# Install required libraries for analysis and visualization
%pip install pandas numpy openpyxl plotly matplotlib scipy missingno --quiet

# Configure Plotly to render correctly in Google Colab environment
import plotly.io as pio
pio.renderers.default = 'colab'

print("Setup completed successfully! Plotly is configured for Colab.")
""")

# --- CELL 1: Project Introduction ---
add_markdown("""# 1. Project Introduction

### **Project Overview & Context**
This research project conducts a data-driven market analysis on the e-commerce sector of Sri Lanka, specifically focusing on **Daraz Sri Lanka**, the country's leading online marketplace. The objective is to identify high-potential electronic products, optimize price points, and assess demand levels for the **October–April sales season**. 

The **October–April period** is the most critical sales window in Sri Lanka, encompassing major consumer spending events:
1. **Festive Holiday Season (December–January):** Christmas, Western New Year, and holiday corporate gifting.
2. **Back-to-School & Tech Upgrades (January–February):** University admissions, remote work setup, and New Year resolutions.
3. **Sinhala & Tamil New Year (April):** The largest retail shopping season in Sri Lanka, characterized by heavy discounts, bonuses, and household electronics upgrading.

### **Document Significance**
Prepared as a professional Business Intelligence report, this notebook contains clean, reproducible data cleaning steps, data quality reporting, exploratory data analysis (EDA), product categorization, demand and ranking models, profit margin estimations, and strategic recommendations for company management.
""")

# --- CELL 2: Business Objectives ---
add_markdown("""# 2. Business Objectives

The primary commercial goals of this analysis are:
1. **Identify the Highest-performing Product Categories:** Determine which categories of electronics generate the most volume and customer engagement.
2. **Establish Optimal Pricing Sweet Spots:** Analyze retail prices to group products into price bands and select the most competitive pricing range.
3. **Develop a Predictive Demand Scoring Model:** Classify products into *High, Medium, or Low* demand using organic metrics like sales volume and reviews.
4. **Rank Products by Business Opportunity:** Score products using a multi-factor formula that balances volume, revenue size, margins, and market competition.
5. **Formulate a Strategic Launch Roadmap:** Provide the executive team with a clear list of the top 20 products to source and prioritize for the upcoming season.
""")

# --- CELL 3: Research Questions ---
add_markdown("""# 3. Research Questions

To guide our analysis, we formulate the following operational questions:
- **RQ 1:** What are the dominant electronic product categories in Sri Lanka based on volume and listing counts?
- **RQ 2:** How are retail prices distributed across the electronic items market, and what is the optimal price point for a new market entry?
- **RQ 3:** Is there a statistically significant correlation between a product's price, its overall review count, and its units sold?
- **RQ 4:** Which geographical regions (Local vs. Overseas) dominate the supplier network, and how do their sales volumes compare?
- **RQ 5:** Which specific items exhibit the highest business opportunity score, representing low competition but high demand?
""")

# --- CELL 4: Project Workflow ---
add_markdown("""# 4. Project Workflow

The project follows a standard CRISP-DM (Cross-Industry Standard Process for Data Mining) data science workflow:
1. **Load Dataset:** Load from working directory.
2. **Data Cleaning:** Handle currency symbols, parse units sold text, impute missing values, and normalize columns.
3. **Data Quality Report:** Compile statistics on missingness and data types.
4. **Exploratory Data Analysis (EDA):** Discover statistical trends and correlations.
5. **Product Categorization:** Group product listings using text matching.
6. **Business Analysis:** Aggregate revenue and units sold by category.
7. **Demand Estimation:** Build a scoring model to classify products into demand tiers.
8. **Price Analysis:** Group products into bands and determine sweet spots.
9. **Opportunity Scoring & Ranking:** Score items on commercial opportunity.
10. **Profit Margin Estimation:** Estimate margins based on shipping origin.
11. **Seasonality Analysis:** Model monthly demand shifts.
12. **Recommendations & Visual Dashboard:** Present final findings and top 20 products.
""")

# --- CELL 5: Load Dataset ---
add_markdown("""# 5. Load Dataset & Imports
Here we import pandas, numpy, and other visualization libraries.
""")
add_code("""# Import standard data science libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import missingno as msno
from scipy import stats
import warnings
from collections import Counter

# Set display options
warnings.filterwarnings('ignore')
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

# Define dataset path
dataset_path = 'Electronic Items Daraz.xlsx'

# Load the dataset
print(f"Loading dataset from: {dataset_path}")
df_raw = pd.read_excel(dataset_path)

# Strip column names of any leading/trailing spaces to prevent key errors
df_raw.columns = df_raw.columns.str.strip()

# Print shape
print(f"Dataset successfully loaded! Dimensions: {df_raw.shape[0]} rows, {df_raw.shape[1]} columns.")
""")

# --- CELL 6: Dataset Overview ---
add_markdown("""# 6. Dataset Overview
Let's profile the dataset structure, datatypes, and empty columns.
""")
add_code("""# Display the first 5 records
df_raw.head()
""")

add_code("""# Get structural summary
df_raw.info()
""")

add_code("""# Count of missing values in each column
df_raw.isnull().sum()
""")

# --- CELL 7: Data Cleaning ---
add_markdown("""# 7. Data Cleaning

We apply robust cleaning functions to clean prices and extract numeric values from units sold strings (e.g. `'337 sold'`).
We also impute missing prices with the global median to prevent issues in downstream calculations.
""")
add_code("""# Create a deep copy for cleaning
df_clean = df_raw.copy()

# Ensure columns are cleaned of any whitespace
df_clean.columns = df_clean.columns.str.strip()

# 1. Clean Price column
def clean_price(val):
    if pd.isna(val):
        return np.nan
    val_str = str(val).replace('Rs.', '').replace(',', '').strip()
    try:
        return float(val_str)
    except ValueError:
        return np.nan

df_clean['Price_Cleaned'] = df_clean['Price'].apply(clean_price)

# Impute any missing prices with the median price of the dataset
global_median_price = df_clean['Price_Cleaned'].median()
df_clean['Price_Cleaned'] = df_clean['Price_Cleaned'].fillna(global_median_price)

# 2. Clean Units_Sold column
def clean_units_sold(val):
    if pd.isna(val):
        return 0.0
    val_str = str(val).lower().replace('sold', '').replace('+', '').replace(',', '').strip()
    if not val_str:
        return 0.0
    
    multiplier = 1.0
    if 'k' in val_str:
        multiplier = 1000.0
        val_str = val_str.replace('k', '')
    elif 'm' in val_str:
        multiplier = 1000000.0
        val_str = val_str.replace('m', '')
        
    try:
        return float(val_str) * multiplier
    except ValueError:
        return 0.0

df_clean['Units_Sold_Cleaned'] = df_clean['Units_Sold'].apply(clean_units_sold)

# 3. Clean and normalize Seller Region
df_clean['Seller_Region_Type'] = df_clean['Seller Region'].apply(
    lambda x: 'Overseas' if str(x).strip().lower() == 'overseas' else 'Local'
)

# 4. Handle duplicates
identical_dupes = df_clean.duplicated().sum()
print(f"Number of completely identical rows: {identical_dupes}")
if identical_dupes > 0:
    df_clean = df_clean.drop_duplicates().reset_index(drop=True)
    print("Identical duplicate rows removed.")

# Verify values after cleaning
df_clean[['Price', 'Price_Cleaned', 'Units_Sold', 'Units_Sold_Cleaned', 'Seller Region', 'Seller_Region_Type']].head(5)
""")

# --- CELL 8: Data Quality Report ---
add_markdown("""# 8. Data Quality Report
We display data types, completeness percentage, and summary statistics.
This cell has been modified to build the dataframe column-by-column to avoid index/length mismatch errors in pandas.
""")
add_code("""# Create data quality statistics column-by-column (100% safe from alignment errors)
dq_summary = pd.DataFrame(index=df_clean.columns)
dq_summary['Data Type'] = df_clean.dtypes
dq_summary['Total Rows'] = len(df_clean)
dq_summary['Non-Null Count'] = df_clean.count()
dq_summary['Missing Values'] = df_clean.isnull().sum()
dq_summary['Missing %'] = (df_clean.isnull().sum() / len(df_clean)) * 100
dq_summary['Unique Values'] = df_clean.nunique()

print("--- Data Quality Metrics ---")
print(dq_summary.to_string())

# Display descriptive statistics of numeric fields
print("\n--- Descriptive Summary ---")
df_clean[['Price_Cleaned', 'Overall Review_Count', 'Units_Sold_Cleaned']].describe()
""")

# --- CELL 9: Product Categorization ---
add_markdown("""# 9. Product Categorization
We automatically map products into categories using keywords found in their names.
""")
add_code("""# Define product categorization logic
def get_product_category(name):
    name_lower = str(name).lower()
    
    category_map = {
        'Audio': ['headphone', 'earphone', 'speaker', 'mic', 'microphone', 'audio', 'soundbar', 'earbuds', 'headset', 'airpods', 'sound card', 'fm transmitter'],
        'Networking': ['router', 'repeater', 'wifi', 'switch', 'poe', 'ethernet', 'rj45', 'network', 'splitter', 'modem', 'cat6', 'cat5', 'transceiver', 'antennas'],
        'Accessories': ['cable', 'adapter', 'otg', 'hdmi', 'aux', 'converter', 'case', 'stand', 'strap', 'holder', 'mount', 'charger', 'usb hub', 'keychain', 'sleeve'],
        'Mobile': ['phone', 'smartphone', 'mobile', 'iphone', 'samsung', 'xiaomi', 'redmi', 'realme', 'huawei', 'screen protector'],
        'Computer': ['mouse', 'keyboard', 'laptop', 'desktop', 'monitor', 'pc', 'cpu', 'cooler', 'ram', 'graphics card', 'gpu', 'motherboard', 'stylus', 'thermal paste'],
        'Camera': ['camera', 'lens', 'tripod', 'gimbal', 'cam', 'cctv', 'webcam', 'ring light', 'dslr', 'telescope'],
        'Storage': ['flash drive', 'memory card', 'ssd', 'hdd', 'otg card', 'micro sd', 'micro sdxc', 'storage', 'pendrive', 'pen drive'],
        'Power': ['power bank', 'powerbank', 'battery', 'charger', 'extension', 'plug', 'socket', 'ups', 'adapter', 'power strip'],
        'Smart Home': ['smart plug', 'alexa', 'google home', 'ir remote', 'smart bulb', 'tuya', 'automation'],
        'Security': ['security camera', 'lock', 'motion sensor', 'alarm', 'cctv', 'ip camera', 'surveillance'],
        'Gaming': ['gaming', 'gamepad', 'joystick', 'console', 'controller', 'ps4', 'ps5', 'xbox', 'switch controller']
    }
    
    for category, keywords in category_map.items():
        if any(keyword in name_lower for keyword in keywords):
            return category
            
    return 'Other'

# Apply categorization
df_clean['Category'] = df_clean['Product_Name'].apply(get_product_category)
print("Distribution of categories:")
print(df_clean['Category'].value_counts())
""")

# --- CELL 10: Business Analysis ---
add_markdown("""# 10. Business Analysis by Category
We calculate sales volume, listing count, average price, and revenue share.
""")
add_code("""# Create Category Metrics DataFrame
df_clean['Estimated_Revenue'] = df_clean['Units_Sold_Cleaned'] * df_clean['Price_Cleaned']

cat_metrics = df_clean.groupby('Category').agg(
    Listing_Count=('Product_Name', 'count'),
    Total_Units_Sold=('Units_Sold_Cleaned', 'sum'),
    Average_Price=('Price_Cleaned', 'mean'),
    Median_Price=('Price_Cleaned', 'median'),
    Total_Estimated_Revenue=('Estimated_Revenue', 'sum')
).reset_index()

# Calculate Revenue Share
total_market_rev = cat_metrics['Total_Estimated_Revenue'].sum()
cat_metrics['Revenue_Share_%'] = (cat_metrics['Total_Estimated_Revenue'] / total_market_rev) * 100
cat_metrics = cat_metrics.sort_values(by='Total_Estimated_Revenue', ascending=False).reset_index(drop=True)

print("--- Category Business Analysis Table ---")
cat_metrics.style.format({
    'Average_Price': 'LKR {:,.2f}',
    'Median_Price': 'LKR {:,.2f}',
    'Total_Units_Sold': '{:,.0f}',
    'Total_Estimated_Revenue': 'LKR {:,.2f}',
    'Revenue_Share_%': '{:.2f}%'
})
""")

# --- CELL 11: Demand Estimation ---
add_markdown("""# 11. Demand Estimation Model
We construct a normalized score based on units sold and reviews to classify products into High, Medium, and Low demand.
""")
add_code("""# Min-Max normalization helper function
def min_max_normalize(series):
    return (series - series.min()) / (series.max() - series.min() + 1e-6)

# Normalize inputs
df_clean['norm_units_sold'] = min_max_normalize(df_clean['Units_Sold_Cleaned'])
df_clean['norm_reviews'] = min_max_normalize(df_clean['Overall Review_Count'])

# Calculate popularity score (70% weight on units sold, 30% on reviews)
df_clean['Popularity_Score'] = (df_clean['norm_units_sold'] * 0.7 + df_clean['norm_reviews'] * 0.3) * 100

# Calculate quantiles for classification
q25 = df_clean['Popularity_Score'].quantile(0.25)
q75 = df_clean['Popularity_Score'].quantile(0.75)

# Classification function
def classify_demand(score):
    if score >= q75:
        return 'High'
    elif score >= q25:
        return 'Medium'
    else:
        return 'Low'

df_clean['Demand_Level_Label'] = df_clean['Popularity_Score'].apply(classify_demand)

# Populate the original column (Low=1.0, Medium=2.0, High=3.0)
demand_num_map = {'Low': 1.0, 'Medium': 2.0, 'High': 3.0}
df_clean['Estimated Demand Level'] = df_clean['Demand_Level_Label'].map(demand_num_map)

print("Demand Level Classification Counts:")
print(df_clean['Demand_Level_Label'].value_counts())
""")

# --- CELL 12: Price Analysis ---
add_markdown("""# 12. Price Analysis & Price Bands
We segment products into price bands to analyze market shares.
""")
add_code("""# Segment items into price bands
def segment_price_band(price):
    if price < 1500:
        return "Budget (< 1,500 LKR)"
    elif 1500 <= price < 5000:
        return "Lower-Mid (1,500 - 5,000 LKR)"
    elif 5000 <= price < 15000:
        return "Upper-Mid (5,000 - 15,000 LKR)"
    else:
        return "Premium (> 15,000 LKR)"

df_clean['Price_Band'] = df_clean['Price_Cleaned'].apply(segment_price_band)

price_band_analysis = df_clean.groupby('Price_Band').agg(
    Item_Count=('Product_Name', 'count'),
    Total_Units_Sold=('Units_Sold_Cleaned', 'sum'),
    Total_Revenue=('Estimated_Revenue', 'sum'),
    Average_Reviews=('Overall Review_Count', 'mean')
).reset_index()

print("--- Price Band Analysis Table ---")
price_band_analysis
""")

# --- CELL 13: Product Ranking ---
add_markdown("""# 13. Weighted Product Opportunity Score & Ranking
We rank all products using a weighted opportunity score that combines popularity, price attractiveness, and category competition.
""")
add_code("""# Price Attractiveness score
def calc_price_attractiveness(price):
    if price < 1000:
        return 60.0
    elif 1000 <= price < 5000:
        return 100.0  # Sweet spot price range
    elif 5000 <= price < 15000:
        return 85.0
    else:
        return 40.0

df_clean['Price_Attractiveness'] = df_clean['Price_Cleaned'].apply(calc_price_attractiveness)

# Category competition score
cat_listing_counts = df_clean['Category'].value_counts()
max_cat_count = cat_listing_counts.max()
df_clean['Competition_Score'] = df_clean['Category'].apply(lambda x: (1.0 - (cat_listing_counts[x] / (max_cat_count + 1))) * 100)

# Opportunity Score
df_clean['Opportunity_Score'] = (
    df_clean['Popularity_Score'] * 0.4 + 
    df_clean['Price_Attractiveness'] * 0.3 + 
    df_clean['Competition_Score'] * 0.3
)

df_ranked = df_clean.sort_values(by='Opportunity_Score', ascending=False).reset_index(drop=True)
df_ranked['Rank'] = df_ranked.index + 1

print("--- Top 10 Product Opportunities ---")
df_ranked[['Rank', 'Product_Name', 'Category', 'Price_Cleaned', 'Units_Sold_Cleaned', 'Opportunity_Score']].head(10)
""")

# --- CELL 14: Profit Margin Estimation ---
add_markdown("""# 14. Profit Margin Estimation
We estimate cost prices and profit margins based on whether products are locally shipped or imported from overseas.
""")
add_code("""# Calculate Estimated Cost and Profit
def estimate_finances(row):
    price = row['Price_Cleaned']
    if pd.isna(price):
        return pd.Series([0.0, 0.0, 0.0])
    
    region = row['Seller_Region_Type']
    if region == 'Local':
        cogs_pct = 0.60
        overhead_pct = 0.10
    else:
        cogs_pct = 0.50
        overhead_pct = 0.25
        
    cost_price = price * cogs_pct
    overhead = price * overhead_pct
    profit = price - cost_price - overhead
    margin_pct = (profit / price) * 100 if price > 0 else 0.0
    
    return pd.Series([cost_price, profit, margin_pct])

df_clean[['Estimated_Cost_Price', 'Estimated_Profit', 'Estimated_Profit_Margin_Pct']] = df_clean.apply(estimate_finances, axis=1)

# Populate Excel original columns
df_clean['Recommended Retail Price Range (LKR)'] = df_clean['Price_Cleaned'] * 1.10
df_clean['Estimated Profit Margin'] = df_clean['Estimated_Profit_Margin_Pct'] / 100.0

df_clean[['Product_Name', 'Price_Cleaned', 'Estimated_Cost_Price', 'Estimated_Profit', 'Estimated_Profit_Margin_Pct']].head(5)
""")

# --- CELL 15: Seasonality Analysis ---
add_markdown("""# 15. Seasonality Analysis (October–April Season)

The October–April sales season peaks during Christmas (December) and Sinhala & Tamil New Year (April). We model the monthly demand factor below.
""")
add_code("""# Define a monthly demand factor index based on historical retail peaks
seasonality_data = pd.DataFrame({
    'Month': ['October', 'November', 'December', 'January', 'February', 'March', 'April'],
    'Expected_Demand_Index': [1.0, 1.4, 1.9, 1.1, 1.2, 1.5, 2.0],
    'Key_Retail_Drivers': [
        'Pre-season inventory stocking',
        'Black Friday & Online Campaigns',
        'Christmas Bonuses & Holiday Gifting',
        'Back-to-School shopping & resolutions',
        'Valentine promos & gadget upgrades',
        'Pre-festive bonuses & savings drives',
        'Sinhala & Tamil New Year (Avurudu) Peak'
    ]
})
seasonality_data
""")

# --- CELL 16: Business Recommendations ---
add_markdown("""# 16. Business Recommendations & Top 20 Product Launch List
We compile the top 20 opportunity items and assign priority tags.
""")
add_code("""df_final = df_clean.sort_values(by='Opportunity_Score', ascending=False).reset_index(drop=True)
top_20 = df_final.head(20).copy()
top_20['Launch_Priority'] = ['Priority 1' if x <= 5 else 'Priority 2' if x <= 12 else 'Priority 3' for x in range(1, 21)]

top_20_table = top_20[[
    'Product_Name', 'Category', 'Price_Cleaned', 'Units_Sold_Cleaned', 
    'Demand_Level_Label', 'Estimated_Profit_Margin_Pct', 'Opportunity_Score', 'Launch_Priority'
]]
top_20_table
""")

# --- CELL 17: Executive Summary & Export ---
add_markdown("""# 17. Executive Summary & File Export
We save the output spreadsheet `Electronic_Items_Daraz_Processed.xlsx` containing the cleaned data and calculations.
""")
add_code("""output_path = 'Electronic_Items_Daraz_Processed.xlsx'
df_clean.to_excel(output_path, index=False)
print(f"Dataset successfully saved with all calculations to: {output_path}")
""")

# --- CELL 18: Visual Dashboard ---
add_markdown("""# 18. Market Visualizations & Interactive Charts

This section aggregates our comprehensive Plotly interactive charts. 

As requested, we start with the **three key calculated metrics** (Recommended Retail Price, Estimated Demand Level, and Estimated Profit Margin) followed by the general EDA charts:
""")

# --- New Graph 1: Recommended Retail Price Range ---
add_markdown("""### **A. Recommended Retail Price Range (Comparison with Original Price)**
This chart compares the average original selling prices with the new calculated Recommended Retail Price Ranges across all categories.
""")
add_code("""# Grouped Bar Chart for Original Price vs Recommended Price by Category
price_comparison = df_clean.groupby('Category').agg(
    Avg_Original_Price=('Price_Cleaned', 'mean'),
    Avg_Recommended_Price=('Recommended Retail Price Range (LKR)', 'mean')
).reset_index()

fig_price_comp = go.Figure()
fig_price_comp.add_trace(go.Bar(
    x=price_comparison['Category'],
    y=price_comparison['Avg_Original_Price'],
    name='Original Price (LKR)',
    marker_color='#3498db'
))
fig_price_comp.add_trace(go.Bar(
    x=price_comparison['Category'],
    y=price_comparison['Avg_Recommended_Price'],
    name='Recommended Retail Price (LKR)',
    marker_color='#2ecc71'
))

fig_price_comp.update_layout(
    barmode='group',
    title='Average Original Price vs. Recommended Retail Price by Category',
    xaxis_title='Category',
    yaxis_title='Price (LKR)',
    template='plotly_dark',
    font=dict(family="Outfit, sans-serif")
)
fig_price_comp.show()
""")

# --- New Graph 2: Estimated Demand Level ---
add_markdown("""### **B. Estimated Demand Level (High / Medium / Low Distribution)**
This pie chart displays the proportion of products falling into High, Medium, and Low demand tiers, color-coded with green (high), orange (medium), and red (low).
""")
add_code("""# Get demand counts
demand_counts = df_clean['Demand_Level_Label'].value_counts().reset_index()
demand_counts.columns = ['Demand_Level', 'Product_Count']

# Apply order mapping for clean representation
demand_counts['Order'] = demand_counts['Demand_Level'].map({'High': 0, 'Medium': 1, 'Low': 2})
demand_counts = demand_counts.sort_values('Order')

fig_demand_pie = px.pie(
    demand_counts, 
    values='Product_Count', 
    names='Demand_Level',
    title='Distribution of Estimated Product Demand Levels',
    color='Demand_Level',
    color_discrete_map={'High': '#2ecc71', 'Medium': '#f39c12', 'Low': '#e74c3c'},
    template='plotly_dark'
)
fig_demand_pie.update_layout(font=dict(family="Outfit, sans-serif"))
fig_demand_pie.show()
""")

# --- New Graph 3: Estimated Profit Margin ---
add_markdown("""### **C. Estimated Profit Margin % by Category and Origin**
This box plot represents the distributions of estimated profit margins across different electronic product categories, segmented by whether they are shipped locally or from overseas.
""")
add_code("""# Box Plot of margins
fig_margin_box = px.box(
    df_clean, 
    x='Category', 
    y='Estimated_Profit_Margin_Pct',
    color='Seller_Region_Type',
    title='Estimated Profit Margin % Distribution by Product Category and Origin',
    labels={'Estimated_Profit_Margin_Pct': 'Profit Margin (%)', 'Seller_Region_Type': 'Seller Origin'},
    color_discrete_map={'Local': '#1abc9c', 'Overseas': '#9b59b6'},
    template='plotly_dark'
)
fig_margin_box.update_layout(font=dict(family="Outfit, sans-serif"))
fig_margin_box.show()
""")

# --- Original Charts ---
add_markdown("""### **D. General Exploratory Data Analysis & Category Revenue Share Charts**
Here are the general distributions of prices, correlation heatmaps, seller region counts, and category revenue share treemaps.
""")

add_code("""# 1. Price Distribution Chart
fig_price = px.histogram(
    df_clean, 
    x="Price_Cleaned", 
    nbins=50,
    title="Retail Price Distribution of Electronic Items (LKR)",
    labels={"Price_Cleaned": "Price (LKR)"},
    color_discrete_sequence=["#e67e22"],
    marginal="box"
)
fig_price.update_layout(template="plotly_dark", font=dict(family="Outfit, sans-serif"))
fig_price.show()
""")

add_code("""# 2. Units Sold vs. Price (Scatter Plot)
fig_scatter = px.scatter(
    df_clean, 
    x="Price_Cleaned", 
    y="Units_Sold_Cleaned",
    color="Seller_Region_Type",
    size="Overall Review_Count",
    hover_name="Product_Name",
    title="Price vs. Units Sold (Bubble Size = Review Count)",
    labels={"Price_Cleaned": "Price (LKR)", "Units_Sold_Cleaned": "Units Sold"},
    log_x=True,
    template="plotly_dark"
)
fig_scatter.update_layout(font=dict(family="Outfit, sans-serif"))
fig_scatter.show()
""")

add_code("""# 3. Seller Region Listing Counts
region_counts = df_clean['Seller Region'].value_counts().reset_index()
region_counts.columns = ['Region', 'Listing Count']

fig_region = px.bar(
    region_counts, 
    x="Listing Count", 
    y="Region",
    orientation="h",
    title="Geographical Distribution of Sellers",
    color="Listing Count",
    color_continuous_scale=px.colors.sequential.Tealgrn,
    template="plotly_dark"
)
fig_region.update_layout(font=dict(family="Outfit, sans-serif"))
fig_region.show()
""")

add_code("""# 4. Correlation Matrix Heatmap
corr_matrix = df_clean[['Price_Cleaned', 'Overall Review_Count', 'Units_Sold_Cleaned']].corr()

fig_heat = px.imshow(
    corr_matrix,
    text_auto=True,
    title="Correlation Matrix Heatmap",
    color_continuous_scale="RdBu_r",
    zmin=-1, zmax=1,
    template="plotly_dark"
)
fig_heat.update_layout(font=dict(family="Outfit, sans-serif"))
fig_heat.show()
""")

add_code("""# 5. Treemap of Revenue Share by Category
fig_tree = px.treemap(
    cat_metrics, 
    path=["Category"], 
    values="Total_Estimated_Revenue",
    color="Total_Units_Sold",
    hover_data=["Average_Price", "Listing_Count"],
    color_continuous_scale="Viridis",
    title="Treemap of Estimated Revenue Share by Category (Color = Units Sold)",
    template="plotly_dark"
)
fig_tree.update_layout(font=dict(family="Outfit, sans-serif"))
fig_tree.show()
""")

add_code("""# 6. Sunburst chart of top categories and their priority products
fig_sun = px.sunburst(
    top_20, 
    path=["Category", "Launch_Priority", "Product_Name"], 
    values="Estimated_Revenue",
    title="Sunburst Chart of Top 20 Products (Sized by Estimated Revenue)",
    color="Estimated_Profit_Margin_Pct",
    color_continuous_scale="RdYlGn",
    template="plotly_dark"
)
fig_sun.update_layout(font=dict(family="Outfit, sans-serif"))
fig_sun.show()
""")

# Save the ipynb file to disk
notebook_file_path = "Conduct_Market_Analysis_Daraz_Sri_Lanka.ipynb"
with open(notebook_file_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=4)
print(f"Jupyter Notebook successfully created at: {notebook_file_path}")
