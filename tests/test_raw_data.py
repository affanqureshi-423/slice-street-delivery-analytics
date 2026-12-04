"""Simple data-quality tests that run on GitHub (see .github/workflows/ci.yml)."""
import os, glob, pandas as pd
RAW = os.path.join(os.path.dirname(__file__), "..", "raw_data")

def read(name): return pd.read_csv(os.path.join(RAW, name), dtype=str, keep_default_na=False)

def test_expected_files_exist():
    for f in ["stores.csv","menu_items.csv","customers.csv","drivers.csv","promo_codes.csv","complaints.json"]:
        assert os.path.exists(os.path.join(RAW, f)), f

def test_orders_schema():
    for f in glob.glob(os.path.join(RAW, "orders_*.csv")):
        cols = list(pd.read_csv(f, nrows=0).columns)
        assert cols[:3] == ["order_id","order_datetime","store_id"], f
        assert "delivery_fee_gbp" in cols

def test_every_line_item_exists_in_menu():
    menu = set(read("menu_items.csv")["item_id"])
    for f in glob.glob(os.path.join(RAW, "order_lines_*.csv")):
        assert set(read(os.path.basename(f))["item_id"]) <= menu

def test_stores_in_orders_are_known_after_cleaning():
    stores = set(read("stores.csv")["store_id"])
    for f in glob.glob(os.path.join(RAW, "orders_*.csv")):
        assert set(read(os.path.basename(f))["store_id"].str.upper().str.strip()) <= stores

def test_raw_data_contains_the_planted_problems():
    o = read("orders_2026_09.csv")
    assert o["order_id"].duplicated().any()          # duplicates must exist for the pipeline to remove
    assert (o["order_datetime"].str.contains("/")).any()
