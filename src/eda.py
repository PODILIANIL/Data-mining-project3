from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def run_eda(df, basket, output_dir="outputs"):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    frequency = (
        df["itemDescription"].value_counts()
        .rename_axis("product")
        .reset_index(name="purchase_count")
    )
    frequency.to_csv(output_dir / "product_frequency.csv", index=False)

    transaction_sizes = basket.sum(axis=1).rename("items_per_transaction")
    transaction_sizes.describe().to_csv(output_dir / "transaction_size_summary.csv")

    # Top 15 products
    top = frequency.head(15).sort_values("purchase_count")
    plt.figure(figsize=(10, 7))
    plt.barh(top["product"], top["purchase_count"])
    plt.xlabel("Number of purchases")
    plt.ylabel("Product")
    plt.title("Top 15 Most Purchased Products")
    plt.tight_layout()
    plt.savefig(output_dir / "top_products.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    transaction_sizes.value_counts().sort_index().plot(kind="bar")
    plt.xlabel("Number of different products in a transaction")
    plt.ylabel("Number of transactions")
    plt.title("Transaction Size Distribution")
    plt.tight_layout()
    plt.savefig(output_dir / "transaction_size_distribution.png", dpi=150)
    plt.close()

    return frequency, transaction_sizes
