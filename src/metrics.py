import pandas as pd

def completed_orders(df):
    return df[df["status"] == "completed"].copy()

def get_overview(df):
    done = completed_orders(df)
    revenue = float(done["revenue"].sum())
    orders = int(done["order_id"].nunique())
    return {"revenue":revenue,"orders":orders,
            "average_ticket":revenue/orders if orders else 0.0,
            "unique_customers":int(done["customer_id"].nunique())}

def get_monthly_revenue(df):
    done = completed_orders(df)
    return done.groupby("month",as_index=False)["revenue"].sum().sort_values("month")

def get_revenue_by_category(df):
    return completed_orders(df).groupby("category",as_index=False)["revenue"].sum().sort_values("revenue",ascending=False)

def get_revenue_by_city(df):
    return completed_orders(df).groupby("city",as_index=False)["revenue"].sum().sort_values("revenue",ascending=False)

def get_top_products(df, limit=5):
    return completed_orders(df).groupby("product",as_index=False)["revenue"].sum().sort_values("revenue",ascending=False).head(limit)

def get_cancellation_rate(df):
    total = df["order_id"].nunique()
    cancelled = df.loc[df["status"]=="cancelled","order_id"].nunique()
    return (cancelled/total*100) if total else 0.0
