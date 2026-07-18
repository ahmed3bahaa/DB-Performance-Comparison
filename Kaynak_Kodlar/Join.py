import csv
import time

import pandas as pd
from pymongo import MongoClient
from sqlalchemy import create_engine, text

from config import MONGO_COLLECTION, MONGO_DB, MONGO_URI, MYSQL_URI, RESULTS_CSV, ensure_results_dir


def log_to_csv(test_name, test_detail, db_name, response_time):
    ensure_results_dir()
    throughput = round(1 / response_time, 2) if response_time > 0 else 0

    with open(RESULTS_CSV, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([test_name, test_detail, db_name, round(response_time, 4), throughput])


def run_join_test():
    print("Join Test Starting...")

    mysql_engine = create_engine(MYSQL_URI)
    mongo_client = MongoClient(MONGO_URI)
    mongo_db = mongo_client[MONGO_DB]

    print("\nCreating second table/collection named 'category_tax_rates'...")

    tax_data = pd.DataFrame(
        {
            "product_category": ["Electronics", "Clothing", "Home & Garden", "Sports", "Toys"],
            "tax_rate": [0.18, 0.08, 0.10, 0.15, 0.20],
        }
    )

    tax_data.to_sql("category_tax_rates", con=mysql_engine, if_exists="replace", index=False)

    mongo_tax_collection = mongo_db["category_tax_rates"]
    mongo_tax_collection.drop()
    mongo_tax_collection.insert_many(tax_data.to_dict(orient="records"))

    print("\nJOIN query is running...")
    mysql_join_query = """
        SELECT t.transaction_id, t.product_category, t.total_sales, r.tax_rate,
               (t.total_sales * (1 + r.tax_rate)) as final_price
        FROM sales_transactions t
        INNER JOIN category_tax_rates r ON t.product_category = r.product_category
        LIMIT 1000;
    """

    start_time = time.perf_counter()
    with mysql_engine.connect() as conn:
        conn.execute(text(mysql_join_query))
    mysql_join_time = time.perf_counter() - start_time

    print(f"MySQL INNER JOIN time: {mysql_join_time:.4f} sec")
    log_to_csv("Join Query (Indeksli)", "Inner Join vs Lookup", "MySQL", mysql_join_time)

    mongo_collection = mongo_db[MONGO_COLLECTION]
    mongo_join_pipeline = [
        {
            "$lookup": {
                "from": "category_tax_rates",
                "localField": "product_category",
                "foreignField": "product_category",
                "as": "tax_info",
            }
        },
        {"$unwind": "$tax_info"},
        {"$limit": 1000},
    ]

    start_time = time.perf_counter()
    list(mongo_collection.aggregate(mongo_join_pipeline))
    mongo_join_time = time.perf_counter() - start_time

    print(f"MongoDB $lookup time: {mongo_join_time:.4f} sec")
    log_to_csv("Join Query (Indeksli)", "Inner Join vs Lookup", "MongoDB", mongo_join_time)


if __name__ == "__main__":
    run_join_test()
