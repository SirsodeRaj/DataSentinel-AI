
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)

BASE_DIR = Path(__file__).resolve().parent

REFERENCE_DIR = BASE_DIR / "data" / "reference"
RAW_DIR = BASE_DIR / "data" / "raw"

REFERENCE_DIR.mkdir(parents=True, exist_ok=True)
RAW_DIR.mkdir(parents=True, exist_ok=True)


def generate_dataset(n=5000, prefix="REF"):

    quantity = rng.integers(1, 6, n)

    unit_price = np.round(
        rng.uniform(100, 5000, n), 2
    )

    data = {
        "transaction_id": [
            f"{prefix}_{i:06d}" for i in range(n)
        ],

        "customer_id": [
            f"CUST_{i:05d}"
            for i in rng.integers(1, 2000, n)
        ],

        "customer_age": rng.integers(18, 65, n),

        "product_category": rng.choice(
            ["Electronics", "Fashion", "Grocery",
             "Books", "Home"],
            n
        ),

        "quantity": quantity,

        "unit_price": unit_price,

        "total_amount": np.round(
            quantity * unit_price, 2
        ),

        "payment_method": rng.choice(
            ["UPI", "Credit Card", "Debit Card", "Cash"],
            n
        ),

        "transaction_date": (
            pd.Timestamp("2026-01-01")
            + pd.to_timedelta(
                rng.integers(0, 90, n), unit="D"
            )
        ),

        "city": rng.choice(
            ["Pune", "Mumbai", "Nagpur",
             "Bangalore", "Delhi"],
            n
        )
    }

    return pd.DataFrame(data)


# Generate normal reference dataset

reference_df = generate_dataset(
    5000, prefix="REF"
)


# Generate incoming dataset

current_df = generate_dataset(
    5000, prefix="CUR"
)

current_df["customer_age"] = (
    current_df["customer_age"].astype(float)
)


# Introduce data drift

current_df["customer_age"] += 8


# Introduce missing values

missing_indices = rng.choice(
    current_df.index, 200, replace=False
)

current_df.loc[
    missing_indices, "customer_age"
] = np.nan


# Introduce invalid negative prices

invalid_indices = rng.choice(
    current_df.index, 100, replace=False
)

current_df.loc[
    invalid_indices, "unit_price"
] = -500


# Introduce inconsistent totals

mismatch_indices = rng.choice(
    current_df.index, 80, replace=False
)

current_df.loc[
    mismatch_indices, "total_amount"
] += 1000


# Introduce unusual transaction amounts

outlier_indices = rng.choice(
    current_df.index, 50, replace=False
)

current_df.loc[
    outlier_indices, "total_amount"
] = 1000000


# Introduce invalid categories

category_indices = rng.choice(
    current_df.index, 60, replace=False
)

current_df.loc[
    category_indices, "payment_method"
] = "Unknown"


# Introduce duplicate records

duplicate_rows = current_df.sample(
    150, random_state=42
)

current_df = pd.concat(
    [current_df, duplicate_rows],
    ignore_index=True
)


# Save datasets

reference_df.to_csv(
    REFERENCE_DIR / "reference_data.csv",
    index=False
)

current_df.to_csv(
    RAW_DIR / "current_data.csv",
    index=False
)

print("Datasets generated successfully!")

print("Reference dataset:", reference_df.shape)

print("Current dataset:", current_df.shape)