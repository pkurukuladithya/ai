from pathlib import Path
import pandas as pd
from .visualization.charts import (
    save_price_histogram, save_correlation_matrix, save_top_categories,
    save_top_products, save_opportunity_distribution, save_profit_distribution, save_demand_pie
)
from .utils.logger import get_logger
from .models.predict import predict_from_dataframe
from PIL import Image

logger = get_logger('report-generator')


def generate_report(project_root: Path) -> None:
    cfg_path = project_root / 'config' / 'config.yaml'
    cfg = None
    try:
        from .utils.config import load_config
        cfg = load_config(cfg_path)
    except Exception:
        cfg = {}

    processed = project_root / cfg.get('dataset', {}).get('processed_dir', 'data/processed') / 'processed.xlsx'
    if not processed.exists():
        logger.error('Processed dataset not found; run preprocessing first')
        return
    df = pd.read_excel(processed)

    # Ensure business columns are present: Opportunity_Score, Estimated_Profit_Margin_Pct
    from .features.feature_engineering import compute_opportunity_score
    from .data.cleaner import estimate_finances
    if 'Opportunity_Score' not in df.columns:
        df = compute_opportunity_score(df)
    if 'Estimated_Profit_Margin_Pct' not in df.columns:
        df = estimate_finances(df)

    out_dir = project_root / 'reports'
    out_dir.mkdir(parents=True, exist_ok=True)

    # Save CSV
    df.to_csv(out_dir / 'processed_dataset.csv', index=False)

    # Save Excel with summary & top20 sheets
    with pd.ExcelWriter(out_dir / 'market_report.xlsx') as writer:
        df.to_excel(writer, sheet_name='processed', index=False)
        # top 20
        top20 = df.sort_values('Opportunity_Score', ascending=False).head(20)
        top20.to_excel(writer, sheet_name='top_20', index=False)
        # summary stats
        numeric = df.select_dtypes(include='number')
        numeric.describe().to_excel(writer, sheet_name='summary_stats')

    # Generate visualizations
    figs_dir = project_root / 'figures'
    figs_dir.mkdir(parents=True, exist_ok=True)
    save_price_histogram(df, figs_dir / 'price_histogram.png')
    save_correlation_matrix(df, figs_dir / 'correlation_matrix.png')
    save_top_categories(df, figs_dir / 'top_categories.png')
    save_top_products(df, figs_dir / 'top_products.png')
    save_opportunity_distribution(df, figs_dir / 'opportunity_distribution.png')
    save_profit_distribution(df, figs_dir / 'profit_distribution.png')
    save_demand_pie(df, figs_dir / 'demand_pie.png')

    # Create a simple PDF report composed of the images
    images = []
    for img_name in ['price_histogram.png','correlation_matrix.png','top_categories.png','top_products.png','opportunity_distribution.png','profit_distribution.png','demand_pie.png']:
        p = figs_dir / img_name
        if p.exists():
            images.append(Image.open(p).convert('RGB'))
    if images:
        pdf_path = out_dir / 'market_report.pdf'
        images[0].save(pdf_path, save_all=True, append_images=images[1:])
        logger.info('PDF report generated: %s', pdf_path)

    logger.info('Report generation complete. Outputs in %s', out_dir)
