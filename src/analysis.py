from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def correlation_analysis(basket, frequent_itemsets, output_dir="outputs", top_n=20):
    """
    Calculate Pearson correlation between binary product-presence columns.
    For binary variables this is the phi correlation coefficient.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if frequent_itemsets.empty:
        selected = basket.sum().sort_values(ascending=False).head(top_n).index.tolist()
    else:
        products = set()
        for itemset in frequent_itemsets["itemsets"]:
            products.update(itemset)
        selected = [p for p in basket.columns if p in products]
        selected = basket[selected].sum().sort_values(ascending=False).head(top_n).index.tolist()

    corr = basket[selected].astype(int).corr() if selected else pd.DataFrame()
    corr.to_csv(output_dir / "product_correlation_matrix.csv")

    if not corr.empty:
        plt.figure(figsize=(12, 9))
        sns.heatmap(corr, cmap="coolwarm", center=0, annot=False)
        plt.title("Correlation Between Frequently Purchased Products")
        plt.tight_layout()
        plt.savefig(output_dir / "correlation_heatmap.png", dpi=150)
        plt.close()
    return corr


def filter_rules_by_product(rules, selected_product="whole milk",
                            direction="either", min_lift=1.0):
    """Filter rules that contain the selected product on the chosen side."""
    if rules.empty:
        return rules.copy()

    selected_product = selected_product.strip().lower()

    def contains(values):
        return selected_product in values

    if direction == "antecedent":
        mask = rules["antecedents"].apply(contains)
    elif direction == "consequent":
        mask = rules["consequents"].apply(contains)
    else:
        mask = (
            rules["antecedents"].apply(contains)
            | rules["consequents"].apply(contains)
        )

    return rules[mask & (rules["lift"] >= min_lift)].copy().sort_values(
        ["lift", "confidence"], ascending=False
    )


def save_constraint_rules(rules, output_path="outputs/constrained_rules.csv"):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result = rules.copy()
    for column in ["antecedents", "consequents"]:
        if column in result:
            result[column] = result[column].apply(
                lambda values: ", ".join(sorted(values))
            )
    result.to_csv(output_path, index=False)
