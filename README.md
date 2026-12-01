# Market Basket Analysis Using Apriori and FP-Growth

## Project overview
This project analyzes grocery shopping transactions to discover products that are frequently purchased together. It implements Apriori, FP-Growth, association rule mining, rule evaluation, correlation analysis, and constraint-based rule filtering.

## Dataset
Place the supplied `Groceries_dataset.csv` file in `dataset/Groceries_dataset.csv`.

The dataset columns are:
- `Member_number`: customer/member identifier
- `Date`: purchase date
- `itemDescription`: purchased product

**Transaction assumption:** the dataset has no explicit transaction ID. This project treats each `(Member_number, Date)` combination as one transaction. Purchases made by the same customer on the same day are combined.

## Setup (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run
```powershell
python main.py
```

## Tests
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
- **Lift:** confidence divided by consequent support. Lift above 1 indicates a positive association relative to independence.

## Correlation analysis
The correlation matrix uses Pearson correlation on binary product-presence variables. For binary variables, this is the phi coefficient. Correlation indicates association, not causation.

## Generated outputs
The `outputs/` directory is populated when `main.py` runs. It includes cleaned transactions, the one-hot basket, product frequency tables, plots, frequent itemsets, association rules, algorithm comparison, a correlation matrix/heatmap, and constrained rules.

## Notes
Apriori and FP-Growth should discover the same frequent itemsets at the same support threshold, though execution times may differ by machine and run.
