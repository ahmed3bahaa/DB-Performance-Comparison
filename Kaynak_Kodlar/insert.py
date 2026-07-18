import csv
import time

import pandas as pd
from pymongo import MongoClient
from sqlalchemy import create_engine

from config import (
    MONGO_COLLECTION,
    MONGO_DB,
    MONGO_URI,
    MYSQL_URI,
    RESULTS_CSV,
    ensure_results_dir,
)


def log_to_csv(test_name, batch_size, db_name, response_time, throughput):
    ensure_results_dir()
    file_exists = RESULTS_CSV.is_file()

    with open(RESULTS_CSV, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(
                [
                    "Test Turu",
                    "Satir Sayisi / Detay",
                    "Veritabani",
                    "Response Time (Sn)",
                    "Throughput (Islem/Sn)",
                ]
            )
        writer.writerow([test_name, batch_size, db_name, round(response_time, 4), round(throughput, 0)])


def run_insert_tests(data_file):
    print("\n--- ADIM 1: Insert (Yazma) Testleri Basliyor ---")
    df = pd.read_csv(data_file)
    test_sizes = [10000, 100000, 1000000]

    mysql_engine = create_engine(MYSQL_URI)
    mongo_client = MongoClient(MONGO_URI)
    mongo_collection = mongo_client[MONGO_DB][MONGO_COLLECTION]

    for size in test_sizes:
        print(f"\n[Test Boyutu: {size} Satir]")
        df_subset = df.head(size)

        start_time = time.perf_counter()
        df_subset.to_sql("sales_transactions", con=mysql_engine, if_exists="append", index=False, chunksize=5000)
        mysql_time = time.perf_counter() - start_time
        mysql_throughput = size / mysql_time if mysql_time > 0 else 0
        print(f" MySQL -> Sure: {mysql_time:.2f} sn | Hiz: {mysql_throughput:.0f} satir/sn")
        log_to_csv("Insert", size, "MySQL", mysql_time, mysql_throughput)

        records_for_mongo = df_subset.to_dict(orient="records")
        mongo_collection.drop()
        start_time = time.perf_counter()
        mongo_collection.insert_many(records_for_mongo)
        mongo_time = time.perf_counter() - start_time
        mongo_throughput = size / mongo_time if mongo_time > 0 else 0
        print(f" MongoDB -> Sure: {mongo_time:.2f} sn | Hiz: {mongo_throughput:.0f} satir/sn")
        log_to_csv("Insert", size, "MongoDB", mongo_time, mongo_throughput)


if __name__ == "__main__":
    from config import DATA_DIR

    run_insert_tests(DATA_DIR / "cleaned_master_1m.csv")
