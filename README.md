# Market Basket Analysis Using Apriori and FP-Growth

## Project overview
This project analyzes grocery shopping transactions to discover products that are frequently purchased together. It implements Apriori, FP-Growth, association rule mining, rule evaluation, correlation analysis, and constraint-based rule filtering.

## Dataset
`dataset/Groceries_dataset.csv`

The supplied dataset contains:
- `Member_number`: customer/member identifier
- `Date`: purchase date
- `itemDescription`: purchased product

**Transaction assumption:** the dataset has no explicit transaction ID. This project treats each `(Member_number, Date)` combination as one transaction. If a customer shops multiple times on the same day, those purchases are combined.

## Requirements
- Python 3.10+
- Packages listed in `requirements.txt`

## Setup (Windows PowerShell)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run
From the project root:
```powershell
python main.py
```

## Run tests
```powershell
pytest -q
```

## Configurable parameters
Edit the constants near the top of `main.py`:
- `MIN_SUPPORT = 0.01`
- `MIN_CONFIDENCE = 0.30`
- `SELECTED_PRODUCT = "whole milk"`
- `MIN_LIFT = 1.0`

## Evaluation metrics
- **Support:** proportion of all transactions containing the itemset.
- **Confidence:** proportion of transactions containing the antecedent that also contain the consequent.
- **Lift:** confidence divided by the consequent's support. Lift > 1 indicates a positive association relative to independence.

## Correlation analysis
The correlation matrix uses Pearson correlation on binary product-presence variables. For binary variables, this is the phi coefficient. Correlation indicates association, not causation.

## Output files
The `outputs/` directory is populated when `main.py` runs:
- `cleaned_transactions.csv`
- `processed_basket.csv`
- `product_frequency.csv`
- `top_products.png`
- `transaction_size_distribution.png`
- `apriori_frequent_itemsets.csv`
- `fpgrowth_frequent_itemsets.csv`
- `apriori_association_rules.csv`
- `fpgrowth_association_rules.csv`
- `algorithm_comparison.csv`
- `product_correlation_matrix.csv`
- `correlation_heatmap.png`
- `constrained_rules.csv`

## Notes
Apriori and FP-Growth should discover the same frequent itemsets for the same support threshold, although execution times can differ. Small timing differences can vary by machine and run.
