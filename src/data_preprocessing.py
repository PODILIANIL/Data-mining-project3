from pathlib import Path
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder

REQUIRED_COLUMNS = {"Member_number", "Date", "itemDescription"}


def load_and_clean_data(file_path):
    """Load the grocery file, validate columns, and remove invalid/duplicate rows."""
    df = pd.read_csv(file_path)

    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")

    df = df.dropna(subset=["Member_number", "Date", "itemDescription"]).copy()
    df["itemDescription"] = df["itemDescription"].astype(str).str.strip().str.lower()
    df = df[df["itemDescription"] != ""]
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
    df = df.dropna(subset=["Date"])
    df = df.drop_duplicates(subset=["Member_number", "Date", "itemDescription"])
    return df


def create_basket(df):
    """
    Treat each (Member_number, Date) pair as one transaction.
    This is the transaction definition available in the supplied dataset.
    """
    grouped = (
        df.groupby(["Member_number", "Date"])["itemDescription"]
        .apply(lambda items: sorted(set(items)))
    )
    transactions = grouped.tolist()

    encoder = TransactionEncoder()
    encoded = encoder.fit(transactions).transform(transactions)
    basket = pd.DataFrame(encoded, columns=encoder.columns_, index=grouped.index)
    return basket.astype(bool), transactions


def preprocess_file(input_path, output_dir="outputs"):
    df = load_and_clean_data(input_path)
    basket, transactions = create_basket(df)

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_dir / "cleaned_transactions.csv", index=False)
    basket.astype(int).to_csv(output_dir / "processed_basket.csv")
    return df, basket, transactions


if __name__ == "__main__":
    df, basket, _ = preprocess_file("dataset/Groceries_dataset.csv")
    print(f"Cleaned rows: {len(df):,}")
    print(f"Transactions: {len(basket):,}")
    print(f"Products: {basket.shape[1]:,}")
    print("Saved cleaned_transactions.csv and processed_basket.csv in outputs/")
