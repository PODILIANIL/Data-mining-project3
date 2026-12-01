from pathlib import Path
from time import perf_counter
import pandas as pd
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules


def run_apriori(basket, min_support=0.01):
    start = perf_counter()
    itemsets = apriori(
        basket, min_support=min_support, use_colnames=True, low_memory=True
    )
    elapsed = perf_counter() - start
    return itemsets, elapsed


def run_fpgrowth(basket, min_support=0.01):
    start = perf_counter()
    itemsets = fpgrowth(
        basket, min_support=min_support, use_colnames=True
    )
    elapsed = perf_counter() - start
    return itemsets, elapsed


def generate_rules(itemsets, min_confidence=0.30):
    if itemsets.empty:
        return pd.DataFrame()
    rules = association_rules(
        itemsets, metric="confidence", min_threshold=min_confidence
    )
    if not rules.empty:
        rules = rules.sort_values(
            ["lift", "confidence", "support"], ascending=False
        ).reset_index(drop=True)
    return rules


def format_itemsets(itemsets):
    result = itemsets.copy()
    if "itemsets" in result:
        result["itemsets"] = result["itemsets"].apply(
            lambda values: ", ".join(sorted(values))
        )
    return result


def format_rules(rules):
    if rules.empty:
        return rules.copy()
    result = rules.copy()
    for column in ["antecedents", "consequents"]:
        result[column] = result[column].apply(
            lambda values: ", ".join(sorted(values))
        )
    return result


def save_mining_results(apriori_sets, fp_sets, apriori_rules, fp_rules,
                        apriori_time, fp_time, output_dir="outputs"):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    format_itemsets(apriori_sets).to_csv(
        output_dir / "apriori_frequent_itemsets.csv", index=False
    )
    format_itemsets(fp_sets).to_csv(
        output_dir / "fpgrowth_frequent_itemsets.csv", index=False
    )
    format_rules(apriori_rules).to_csv(
        output_dir / "apriori_association_rules.csv", index=False
    )
    format_rules(fp_rules).to_csv(
        output_dir / "fpgrowth_association_rules.csv", index=False
    )

    comparison = pd.DataFrame([
        {
            "algorithm": "Apriori",
            "frequent_itemsets": len(apriori_sets),
            "association_rules": len(apriori_rules),
            "execution_time_seconds": apriori_time,
        },
        {
            "algorithm": "FP-Growth",
            "frequent_itemsets": len(fp_sets),
            "association_rules": len(fp_rules),
            "execution_time_seconds": fp_time,
        },
    ])
    comparison.to_csv(output_dir / "algorithm_comparison.csv", index=False)
    return comparison
