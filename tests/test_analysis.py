import pandas as pd
from src.data_preprocessing import load_and_clean_data, create_basket
from src.analysis import filter_rules_by_product


def test_cleaning_removes_duplicate_rows(tmp_path):
    data = pd.DataFrame({
        "Member_number": [1, 1, 1],
        "Date": ["01-01-2024", "01-01-2024", "02-01-2024"],
        "itemDescription": ["milk", "milk", "bread"],
    })
    path = tmp_path / "sample.csv"
    data.to_csv(path, index=False)

    cleaned = load_and_clean_data(path)
    assert len(cleaned) == 2


def test_basket_creation():
    data = pd.DataFrame({
        "Member_number": [1, 1, 2],
        "Date": pd.to_datetime(["2024-01-01", "2024-01-01", "2024-01-02"]),
        "itemDescription": ["milk", "bread", "milk"],
    })
    basket, transactions = create_basket(data)
    assert basket.shape == (2, 2)
    assert bool(basket.loc[(1, pd.Timestamp("2024-01-01")), "milk"])
    assert len(transactions) == 2


def test_constraint_filter():
    rules = pd.DataFrame({
        "antecedents": [frozenset({"whole milk"}), frozenset({"bread"})],
        "consequents": [frozenset({"yogurt"}), frozenset({"whole milk"})],
        "lift": [1.4, 0.8],
        "confidence": [0.5, 0.6],
    })
    result = filter_rules_by_product(rules, "whole milk", min_lift=1.0)
    assert len(result) == 1
