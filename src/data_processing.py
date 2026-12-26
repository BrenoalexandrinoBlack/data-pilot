from pathlib import Path
import pandas as pd

REQUIRED = {"order_id","order_date","customer_id","product","category","city","quantity","unit_price","status"}

def load_and_clean_sales(file_path):
    path = Path(file_path)
    if not path.exists(): raise FileNotFoundError(f"Arquivo não encontrado: {path}")
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing: raise ValueError(f"Colunas ausentes: {', '.join(sorted(missing))}")
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["status"] = df["status"].astype(str).str.strip().str.lower()
    df["status"] = df["status"].replace({"concluído":"completed","concluido":"completed","cancelado":"cancelled","pendente":"pending"})
    for col in ["quantity","unit_price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["order_id","order_date","quantity","unit_price"])
    df = df.drop_duplicates(subset=["order_id"], keep="last")
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df
