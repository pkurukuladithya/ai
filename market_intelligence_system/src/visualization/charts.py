from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path


def save_price_histogram(df: pd.DataFrame, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8,5))
    sns.histplot(df['Price_Cleaned'].dropna(), bins=50, color='#e67e22')
    plt.title('Price Distribution')
    plt.xlabel('Price (LKR)')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_correlation_matrix(df: pd.DataFrame, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    corr = df[['Price_Cleaned','Overall Review_Count','Units_Sold_Cleaned']].corr()
    plt.figure(figsize=(6,5))
    sns.heatmap(corr, annot=True, cmap='RdBu_r', vmin=-1, vmax=1)
    plt.title('Correlation Matrix')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_top_categories(df: pd.DataFrame, out_path: Path, top_n: int = 10) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cat = df.groupby('Category').agg(Total_Revenue=('Estimated_Revenue','sum')).reset_index()
    cat = cat.sort_values('Total_Revenue', ascending=False).head(top_n)
    plt.figure(figsize=(8,5))
    sns.barplot(x='Total_Revenue', y='Category', data=cat, palette='viridis')
    plt.title('Top Categories by Estimated Revenue')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_top_products(df: pd.DataFrame, out_path: Path, top_n: int = 20) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    prod = df.sort_values('Opportunity_Score', ascending=False).head(top_n)
    plt.figure(figsize=(10,8))
    sns.barplot(x='Opportunity_Score', y='Product_Name', data=prod, palette='mako')
    plt.title('Top Products by Opportunity Score')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_opportunity_distribution(df: pd.DataFrame, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8,5))
    sns.histplot(df['Opportunity_Score'].dropna(), bins=40, color='#2ecc71')
    plt.title('Opportunity Score Distribution')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_profit_distribution(df: pd.DataFrame, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8,5))
    sns.boxplot(x='Category', y='Estimated_Profit_Margin_Pct', data=df)
    plt.title('Profit Margin % by Category')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_demand_pie(df: pd.DataFrame, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    counts = df['Demand_Level_Label'].value_counts()
    plt.figure(figsize=(6,6))
    plt.pie(counts.values, labels=counts.index, autopct='%1.1f%%', colors=['#2ecc71','#f39c12','#e74c3c'])
    plt.title('Demand Level Distribution')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
