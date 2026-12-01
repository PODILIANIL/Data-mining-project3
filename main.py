from pathlib import Path
import pandas as pd

from src.data_preprocessing import preprocess_file
from src.eda import run_eda
from src.mining import (
    run_apriori, run_fpgrowth, generate_rules, save_mining_results
)
from src.analysis import (
    correlation_analysis, filter_rules_by_product, save_constraint_rules
)

DATA_PATH = "dataset/Groceries_dataset.csv"
OUTPUT_DIR = "outputs"

# Change these thresholds to experiment with the results.
MIN_SUPPORT = 0.01
MIN_CONFIDENCE = 0.30
SELECTED_PRODUCT = "whole milk"
MIN_LIFT = 1.0


def main():
    Path(OUTPUT_DIR).mkdir(exist_ok=True)

    print("\n1. Loading and preprocessing data...")
    df, basket, transactions = preprocess_file(DATA_PATH, OUTPUT_DIR)
    print(f"Clean rows: {len(df):,}")
    print(f"Transactions: {len(basket):,}")
    print(f"Products: {basket.shape[1]:,}")

    print("\n2. Exploratory data analysis...")
    frequency, transaction_sizes = run_eda(df, basket, OUTPUT_DIR)
    print("\nTop 10 products:")
    print(frequency.head(10).to_string(index=False))

    print("\n3. Running Apriori...")
    apriori_sets, apriori_time = run_apriori(basket, MIN_SUPPORT)
    apriori_rules = generate_rules(apriori_sets, MIN_CONFIDENCE)
    print(f"Apriori itemsets: {len(apriori_sets)}")
    print(f"Apriori rules: {len(apriori_rules)}")
    print(f"Apriori time: {apriori_time:.4f} seconds")

    print("\n4. Running FP-Growth...")
    fp_sets, fp_time = run_fpgrowth(basket, MIN_SUPPORT)
    fp_rules = generate_rules(fp_sets, MIN_CONFIDENCE)
    print(f"FP-Growth itemsets: {len(fp_sets)}")
    print(f"FP-Growth rules: {len(fp_rules)}")
    print(f"FP-Growth time: {fp_time:.4f} seconds")

    print("\n5. Comparing algorithms...")
    comparison = save_mining_results(
        apriori_sets, fp_sets, apriori_rules, fp_rules,
        apriori_time, fp_time, OUTPUT_DIR
    )
    print(comparison.to_string(index=False))

    print("\n6. Correlation analysis...")
    corr = correlation_analysis(basket, fp_sets, OUTPUT_DIR)
    print(f"Correlation matrix shape: {corr.shape}")

    print("\n7. Constraint-based rule filtering...")
    constrained = filter_rules_by_product(
        fp_rules,
        selected_product=SELECTED_PRODUCT,
        direction="either",
        min_lift=MIN_LIFT
    )
    save_constraint_rules(constrained, f"{OUTPUT_DIR}/constrained_rules.csv")
    print(f"Rules involving '{SELECTED_PRODUCT}': {len(constrained)}")

    if not constrained.empty:
        display_columns = [
            "antecedents", "consequents", "support",
            "confidence", "lift"
        ]
        print(constrained[display_columns].head(10).to_string(index=False))

    print("\nProject completed. Check the outputs/ folder.")


if __name__ == "__main__":
    main()
