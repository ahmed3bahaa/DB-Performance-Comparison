import numpy as np
import pandas as pd


DATE_COLUMNS = [
    "transaction_date",
    "last_purchase_date",
    "product_manufacture_date",
    "product_expiry_date",
    "promotion_start_date",
    "promotion_end_date",
]


def temizle(input_file, output_file):
    """Clean the raw retail dataset and write a normalized CSV for benchmarks."""
    print("Data uploading...")
    output_file = pd.io.common.stringify_path(output_file)

    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Input dataset not found: {input_file}")
        return False

    df.columns = (
        df.columns.str.lower()
        .str.strip()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )

    print("Changing date columns into datetime format...")
    for col in DATE_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    df.replace(["N/A", "NA", "Unknown", "-", " ", ""], np.nan, inplace=True)

    for col in df.select_dtypes(include=["object"]).columns:
        if df[col].nunique() < 20:
            df[col] = df[col].astype("category")

    from pathlib import Path

    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)
    print("Process completed!")
    return True


if __name__ == "__main__":
    from config import DATA_DIR

    temizle(
        input_file=DATA_DIR / "retail_data.csv",
        output_file=DATA_DIR / "cleaned_master_1m.csv",
    )
