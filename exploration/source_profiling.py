import pandas as pd
from pathlib import Path

RAW_PATH = Path("C:/Users/BASEB\Documents/fabric-ecommerce-analytics/data/raw")

files = sorted(RAW_PATH.glob("*.csv"))

for file in files:
    print(file.name)


# ORDERS
df_orders = pd.read_csv(
    RAW_PATH / "olist_orders_dataset.csv"
)

print(df_orders.head())

df_orders.info()
shape = df_orders.shape
print(shape)


# Validate Orders table grain and primary key

print("Total records:", len(df_orders))

print("Distinct order IDs:", df_orders["order_id"].nunique())

print("Null order IDs:", df_orders["order_id"].isna().sum())

print("Duplicate order IDs:", df_orders["order_id"].duplicated().sum())

print("Is order_id unique?", df_orders["order_id"].is_unique)

df_customers = pd.read_csv(
    RAW_PATH / "olist_customers_dataset.csv"
)

print(df_customers.head())
df_customers.info()
print(df_customers.shape)


# Validate foreign key relationship

orphan_orders = df_orders[
    ~df_orders["customer_id"].isin(
        df_customers["customer_id"]
    )
]

print("Orders without matching customers:",
      len(orphan_orders))

# CUSTOMERS
# Validate Customers grain and primary key

print("Total customer records:",
      len(df_customers))

print("Distinct customer IDs:",
      df_customers["customer_id"].nunique())

print("Null customer IDs:",
      df_customers["customer_id"].isna().sum())

print("Duplicate customer IDs:",
      df_customers["customer_id"].duplicated().sum())

print("Is customer_id unique?",
      df_customers["customer_id"].is_unique)

print("Distinct customer unique IDs:",
      df_customers["customer_unique_id"].nunique())


# Validate Orders-Customers cardinality

print("Distinct customer IDs in Orders:",
      df_orders["customer_id"].nunique())

print("Is customer_id unique in Orders?",
      df_orders["customer_id"].is_unique)

print("Is customer_id unique in Customers?",
      df_customers["customer_id"].is_unique)

print("Customers without matching orders:",
      (~df_customers["customer_id"].isin(
          df_orders["customer_id"]
      )).sum())


# Investigate repeat customer behavior

customer_order_counts = (
    df_customers
    .groupby("customer_unique_id")
    .size()
    .reset_index(name="order_count")
)

print(customer_order_counts.head())


# Repeat purchase metrics

total_customers = len(customer_order_counts)

single_purchase_customers = (
    customer_order_counts["order_count"] == 1
).sum()

repeat_customers = (
    customer_order_counts["order_count"] > 1
).sum()

repeat_purchase_rate = (
    repeat_customers / total_customers
) * 100

print("Total unique customers:", total_customers)

print("Single purchase customers:", 
      single_purchase_customers)

print("Repeat customers:", repeat_customers)

print(f"Repeat purchase rate: {repeat_purchase_rate:.2f}%")

print("Maximum orders by one customer:",
      customer_order_counts["order_count"].max())

print(
    customer_order_counts["order_count"]
    .value_counts()
    .sort_index()
)


# Customer aggregation reconciliation

print("Original order count:",
      len(df_orders))

print("Aggregated order count:",
      customer_order_counts["order_count"].sum())

print("Orders reconcile:",
      len(df_orders) ==
      customer_order_counts["order_count"].sum())


# MISSING VALUES
# Order status distribution

print(df_orders["order_status"].value_counts())


# Missing timestamps by order status

timestamp_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

missing_by_status = (
    df_orders
    .groupby("order_status")[timestamp_columns]
    .agg(lambda x: x.isna().sum())
)

print(missing_by_status.to_string())


###########################################################################
# ORDER ITEMS

# Reusable source profiling function

def profile_table(df, table_name, primary_key=None):

    print(f"\n{'=' * 60}")
    print(f"TABLE: {table_name}")
    print(f"{'=' * 60}")

    print("\nTotal records:", len(df))
    print("Total columns:", len(df.columns))
    print("Duplicate rows:", df.duplicated().sum())

    print("\nCOLUMN PROFILE:")

    profile = pd.DataFrame({
        "data_type": df.dtypes,
        "non_null": df.notna().sum(),
        "null_count": df.isna().sum(),
        "null_pct": (df.isna().mean() * 100).round(2),
        "distinct_values": df.nunique()
    })

    print(profile.to_string())

    if primary_key is not None:

        keys = (
            [primary_key]
            if isinstance(primary_key, str)
            else primary_key
        )

        null_keys = df[keys].isna().any(axis=1).sum()
        duplicate_keys = df.duplicated(subset=keys).sum()

        print("\nPRIMARY KEY VALIDATION:")
        print("Candidate key:", keys)
        print("Null keys:", null_keys)
        print("Duplicate keys:", duplicate_keys)
        print("Valid candidate key:",
              null_keys == 0 and duplicate_keys == 0)


# Test reusable profiling function

profile_table(
    df_orders,
    "Orders",
    primary_key="order_id"
)

profile_table(
    df_customers,
    "Customers",
    primary_key="customer_id"
)


# Load and profile Order Items

df_order_items = pd.read_csv(
    RAW_PATH / "olist_order_items_dataset.csv"
)

profile_table(
    df_order_items,
    "Order Items",
    primary_key=["order_id", "order_item_id"]
)

print(df_order_items.head(10).to_string())


# Validate Orders and Order Items referential integrity

orphan_order_items = df_order_items[
    ~df_order_items["order_id"].isin(df_orders["order_id"])
]

orders_without_items = df_orders[
    ~df_orders["order_id"].isin(df_order_items["order_id"])
]

print("Order items without matching orders:",
      len(orphan_order_items))

print("Orders without matching items:",
      len(orders_without_items))
print("\n")
print("\n")
print("\n")


# Investigate orders without items

print(
    orders_without_items["order_status"]
    .value_counts()
)


# Analyze order-to-item cardinality

items_per_order = (
    df_order_items
    .groupby("order_id")
    .size()
    .reset_index(name="item_count")
)

print(items_per_order.head())

print("Average items per order with items:",
      items_per_order["item_count"].mean())

print("Maximum items per order:",
      items_per_order["item_count"].max())

print("\nItem count distribution:")

print(
    items_per_order["item_count"]
    .value_counts()
    .sort_index()
)
print("\n")
print("\n")
print("\n")

######################################Payments################################

# Load and profile Order Payments

df_payments = pd.read_csv(
    RAW_PATH / "olist_order_payments_dataset.csv"
)

profile_table(
    df_payments,
    "Order Payments",
    primary_key=["order_id", "payment_sequential"]
)

print(df_payments.head(10).to_string())

# Validate Orders and Payments referential integrity

orphan_payments = df_payments[
    ~df_payments["order_id"].isin(df_orders["order_id"])
]

orders_without_payments = df_orders[
    ~df_orders["order_id"].isin(df_payments["order_id"])
]

print("Payments without matching orders:",
      len(orphan_payments))

print("Orders without matching payments:",
      len(orders_without_payments))
print("\n")
print("\n")
print("\n")

# Investigate payment behavior

payments_per_order = (
    df_payments
    .groupby("order_id")
    .size()
    .reset_index(name="payment_count")
)

print("Average payment records per order:",
      payments_per_order["payment_count"].mean())

print("Maximum payment records per order:",
      payments_per_order["payment_count"].max())

print("\nPayment count distribution:")
print(
    payments_per_order["payment_count"]
    .value_counts()
    .sort_index()
)

print("\nPayment methods:")
print(df_payments["payment_type"].value_counts())

print("\nOrder without payment:")
print(orders_without_payments.to_string())
print("\n")
print("\n")
print("\n")

#########################FINANCIAL RECONCILIATION############################

# Aggregate order item financials

order_item_totals = (
    df_order_items
    .groupby("order_id", as_index=False)
    .agg(
        item_count=("order_item_id", "count"),
        merchandise_total=("price", "sum"),
        freight_total=("freight_value", "sum")
    )
)

order_item_totals["order_total"] = (
    order_item_totals["merchandise_total"]
    + order_item_totals["freight_total"]
)

print(order_item_totals.head())
print(order_item_totals.shape)


# Aggregate payment financials

order_payment_totals = (
    df_payments
    .groupby("order_id", as_index=False)
    .agg(
        payment_count=("payment_sequential", "count"),
        payment_total=("payment_value", "sum")
    )
)

print(order_payment_totals.head())
print(order_payment_totals.shape)
print("\n")
print("\n")
print("\n")

# Financial reconciliation, using LEFT outer 

financial_reconciliation = (
    df_orders[["order_id", "order_status"]]
    .merge(
        order_item_totals,
        on="order_id",
        how="left",
        validate="one_to_one"
    )
    .merge(
        order_payment_totals,
        on="order_id",
        how="left",
        validate="one_to_one"
    )
)

financial_reconciliation["difference"] = (
    financial_reconciliation["order_total"]
    - financial_reconciliation["payment_total"]
).round(2)

print(financial_reconciliation.head().to_string())

print("\nTotal reconciliation records:",
      len(financial_reconciliation))

print("Orders with matching financials:",
      (financial_reconciliation["difference"] == 0).sum())

print("Orders with mismatched financials:",
      (
          financial_reconciliation["difference"].notna()
          & (financial_reconciliation["difference"] != 0)
      ).sum())

print("Orders with incomplete financial data:",
      financial_reconciliation["difference"].isna().sum())
print("\n")
print("\n")
print("\n")


# Investigate financial discrepancies

mismatched_orders = financial_reconciliation[
    financial_reconciliation["difference"].notna()
    & (financial_reconciliation["difference"] != 0)
].copy()

print(mismatched_orders.head(10).to_string())

print("\nFinancial discrepancy statistics:")
print(mismatched_orders["difference"].describe())

print("\nMismatched orders by status:")
print(mismatched_orders["order_status"].value_counts())

# Quantify financial discrepancies

print("Payments below order total:",
      (mismatched_orders["difference"] > 0).sum())

print("Payments above order total:",
      (mismatched_orders["difference"] < 0).sum())

print("Net financial discrepancy:",
      round(mismatched_orders["difference"].sum(), 2))

print("Total absolute financial discrepancy:",
      round(mismatched_orders["difference"].abs().sum(), 2))

print("Largest absolute discrepancy:",
      mismatched_orders["difference"].abs().max())
print("\n")
print("\n")
print("\n")

# Classify financial discrepancy magnitude

mismatched_orders["absolute_difference"] = (
    mismatched_orders["difference"].abs()
)

mismatched_orders["discrepancy_band"] = pd.cut(
    mismatched_orders["absolute_difference"],
    bins=[0, 0.05, 1, 10, float("inf")],
    labels=[
        "0.01 - 0.05",
        "0.06 - 1.00",
        "1.01 - 10.00",
        "Above 10.00"
    ]
)

discrepancy_summary = (
    mismatched_orders
    .groupby("discrepancy_band", observed=False)
    .agg(
        order_count=("order_id", "count"),
        total_absolute_difference=(
            "absolute_difference", "sum"
        )
    )
)

print(discrepancy_summary.round(2))
print("\n")
print("\n")
print("\n")

# PRODUCTS & SELLERS TABLE PROFILING
# Load and profile Products and Sellers

df_products = pd.read_csv(
    RAW_PATH / "olist_products_dataset.csv"
)

df_sellers = pd.read_csv(
    RAW_PATH / "olist_sellers_dataset.csv"
)

profile_table(
    df_products,
    "Products",
    primary_key="product_id"
)

profile_table(
    df_sellers,
    "Sellers",
    primary_key="seller_id"
)


# Validate Products and Sellers referential integrity

orphan_product_items = df_order_items[
    ~df_order_items["product_id"].isin(
        df_products["product_id"]
    )
]

orphan_seller_items = df_order_items[
    ~df_order_items["seller_id"].isin(
        df_sellers["seller_id"]
    )
]

print("Order items without matching products:",
      len(orphan_product_items))

print("Order items without matching sellers:",
      len(orphan_seller_items))
print("\n")
print("\n")
print("\n")

# LAST SOURCE TABLES - Reviews, Geolocation, Product Category Translation

df_reviews = pd.read_csv(
    RAW_PATH / "olist_order_reviews_dataset.csv"
)

df_geolocation = pd.read_csv(
    RAW_PATH / "olist_geolocation_dataset.csv",
    dtype={"geolocation_zip_code_prefix": str}
)

df_category_translation = pd.read_csv(
    RAW_PATH / "product_category_name_translation.csv"
)

# Profile remaining source tables

profile_table(
    df_reviews,
    "Reviews",
    primary_key="review_id"
)

profile_table(
    df_geolocation,
    "Geolocation",
    primary_key="geolocation_zip_code_prefix"
)

profile_table(
    df_category_translation,
    "Category Translation",
    primary_key="product_category_name"
)


# Validate remaining source relationships

orphan_reviews = df_reviews[
    ~df_reviews["order_id"].isin(
        df_orders["order_id"]
    )
]

orders_without_reviews = df_orders[
    ~df_orders["order_id"].isin(
        df_reviews["order_id"]
    )
]

untranslated_products = df_products[
    df_products["product_category_name"].notna()
    & ~df_products["product_category_name"].isin(
        df_category_translation["product_category_name"]
    )
]

print("Reviews without matching orders:",
      len(orphan_reviews))

print("Orders without reviews:",
      len(orders_without_reviews))

print("Products with untranslated categories:",
      len(untranslated_products))

print("\nUntranslated categories:")

print(
    untranslated_products["product_category_name"]
    .value_counts()
)
print("\n")
print("\n")
print("\n")

# Validate Reviews composite key - CANNOT use review_id as primary key, must use composite key for table. Check & validate below

profile_table(
    df_reviews,
    "Reviews",
    primary_key=["review_id", "order_id"]
)

# Validate geographic coverage

geo_zips = (
    df_geolocation["geolocation_zip_code_prefix"]
    .str.zfill(5)
)

customer_zips = (
    df_customers["customer_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

seller_zips = (
    df_sellers["seller_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

print("Customers without matching ZIP prefixes:",
      (~customer_zips.isin(geo_zips)).sum())

print("Sellers without matching ZIP prefixes:",
      (~seller_zips.isin(geo_zips)).sum())

# Our validated composite key is: (review_id, order_id)

