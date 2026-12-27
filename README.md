# Cafe Sales Analysis

An exploratory analysis of cafe order data using Python, pandas and Matplotlib. It cleans the raw records, measures sales performance and suggests actions for the cafe owner.

## Project Structure

| File | Description |
|---|---|
| `cafe_sales.csv` | Raw order data |
| `cafe_sales_analysis.ipynb` | Analysis as a Jupyter notebook |
| `cafe_sales_analysis.py` | Analysis as a standalone script |

## Dataset

The raw file has 520 rows, including 20 duplicates, leaving **500 orders** dated January to November 2026.

| Column | Description |
|---|---|
| `order_id` | Order identifier |
| `order_date` | Date of the order |
| `item_name` | Item sold |
| `category` | Coffee, Tea, Snacks or Dessert |
| `quantity` | Units ordered |
| `unit_price` | Price per unit (Rs.) |
| `city` | Surat, Ahmedabad, Vadodara or Rajkot |
| `payment_mode` | UPI, Card or Cash |
| `rating` | Customer rating, 1 to 5 |

## Getting Started

Requires Python 3.

```bash
pip install pandas matplotlib jupyter
```

Keep the CSV in the same folder as the code, then run either:

```bash
jupyter notebook cafe_sales_analysis.ipynb
```

```bash
python cafe_sales_analysis.py
```

## Methodology

1. **Exploration:** preview rows, shape, data types and summary statistics.
2. **Cleaning:**
   - Standardise spacing and capitalisation in text fields.
   - Remove duplicate rows.
   - Fill missing quantities with the median.
   - Label missing city and payment mode as `Unknown`.
   - Leave missing ratings blank.
   - Add `total_amount` and `month` columns.
3. **Analysis:** revenue by item, category, city and month, plus payment modes and ratings.
4. **Visualisation:** bar, line, pie and histogram charts.
5. **Insights:** summarise findings and suggestions.

## Key Results

| Metric | Value |
|---|---|
| Total revenue | Rs. 171,000 |
| Total orders | 500 |
| Average order value | Rs. 342 |
| Top item by revenue | Paneer Wrap (Rs. 26,980) |
| Top item by units sold | Green Tea (164) |
| Top category | Snacks (Rs. 56,180) |
| Top city | Surat (Rs. 46,840) |
| Best month | January (Rs. 20,230) |
| Weakest month | September (Rs. 12,460) |
| Most used payment mode | UPI (49.6% of orders) |
| Highest rated item | Cold Coffee (3.74) |
| Lowest rated item | Espresso (3.05) |

## Visualisations

The code saves these charts to the project folder.

![Top 5 items by revenue](bar_top_items.png)

![Monthly sales](line_monthly_sales.png)

![Payment modes](pie_payment_modes.png)

![Distribution of ratings](hist_ratings.png)

## Recommendations

- Offer a Paneer Wrap and Cold Coffee combo to raise the average order value.
- Review the recipe and serving quality of Espresso, and collect customer feedback.
- Run promotions in slower months such as September.

## Limitations

- The data covers only 11 months of one year, so seasonal patterns cannot be confirmed.
- Revenue is not profit, as item costs are not included.
- Missing quantities are estimated using the median.
