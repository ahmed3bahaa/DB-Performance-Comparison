import time
import csv
import os
from datetime import datetime
from sqlalchemy import create_engine, text
from pymongo import MongoClient

MYSQL_URI = "mysql+pymysql://root:ahmed123@localhost/Sales_Transactions_Performans"
MONGO_URI = "mongodb://localhost:27017/" 

def log_to_csv(test_name, test_detail, db_name, response_time):
    throughput = round(1 / response_time, 2) if response_time > 0 else 0
    file_exists = os.path.isfile('Sonuclar_Ve_Loglar\performans_loglari.csv')
    with open('Sonuclar_Ve_Loglar\performans_loglari.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['Test Turu', 'Satir Sayisi / Detay', 'Veritabani', 'Response Time (Sn)', 'Throughput (Islem/Sn)'])
        writer.writerow([test_name, test_detail, db_name, round(response_time, 4), throughput])

def create_indexes(mysql_engine, mongo_collection):
    print("\n[BİLGİ] Veritabanlarına İndeksler Ekleniyor (Performans Artışı İçin)...")
    
    # MySQL Indexes
    with mysql_engine.connect() as conn:
        try:
            conn.execute(text("CREATE INDEX idx_trans_id ON sales_transactions(transaction_id);"))
            conn.execute(text("CREATE INDEX idx_trans_date ON sales_transactions(transaction_date);"))
            conn.commit()
        except:
            print(" (MySQL indeksleri zaten mevcut veya hata oluştu)")

    # MongoDB Indexes
    mongo_collection.create_index([("transaction_id", 1)])
    mongo_collection.create_index([("transaction_date", 1)])

def runtests(with_indexes=True):
    durum = "İndeksli" if with_indexes else "İndekssiz"
    print(f"\n CRUD -> ({durum}) ")
    
    mysql_engine = create_engine(MYSQL_URI)
    mongo_client = MongoClient(MONGO_URI)
    mongo_collection = mongo_client["performance_analysis_mongodb"]["performance_results"]

    if with_indexes:
        create_indexes(mysql_engine, mongo_collection)

    target_id = 500000
    start_date = '2022-01-01'
    end_date = '2022-12-31'# taken from the dataset 

    # Single Select
    start_time = time.perf_counter()
    with mysql_engine.connect() as conn:
        conn.execute(text(f"SELECT * FROM sales_transactions WHERE transaction_id = {target_id}"))
    log_to_csv(f"Select Single ({durum})", "ID=500000", "MySQL", time.perf_counter() - start_time)

    start_time = time.perf_counter()
    mongo_collection.find_one({"transaction_id": target_id})
    log_to_csv(f"Select Single ({durum})", "ID=500000", "MongoDB", time.perf_counter() - start_time)

    # 2. Range Query
    start_time = time.perf_counter()
    with mysql_engine.connect() as conn:
        conn.execute(text(f"SELECT * FROM sales_transactions WHERE transaction_date >= '{start_date}' AND transaction_date <= '{end_date}'"))
    log_to_csv(f"Select Range ({durum})", "2022 Yili", "MySQL", time.perf_counter() - start_time)

    start_time = time.perf_counter()
    mongo_collection.find({"transaction_date": {"$gte": datetime.strptime(start_date, "%Y-%m-%d"), "$lte": datetime.strptime(end_date, "%Y-%m-%d")}})
    log_to_csv(f"Select Range ({durum})", "2022 Yili", "MongoDB", time.perf_counter() - start_time)

    # 3.Aggregation
    mysql_query = "SELECT product_category, SUM(total_sales) as rev FROM sales_transactions GROUP BY product_category ORDER BY rev DESC LIMIT 5;"
    start_time = time.perf_counter()
    with mysql_engine.connect() as conn:
        conn.execute(text(mysql_query))
    log_to_csv(f"Complex Query ({durum})", "Kategori Satis", "MySQL", time.perf_counter() - start_time)

    mongo_pipeline = [{"$group": {"_id": "$product_category", "rev": {"$sum": "$total_sales"}}}, {"$sort": {"rev": -1}}, {"$limit": 5}]
    start_time = time.perf_counter()
    list(mongo_collection.aggregate(mongo_pipeline))
    log_to_csv(f"Complex Query ({durum})", "Kategori Satis", "MongoDB", time.perf_counter() - start_time)

    # 4. Update
    start_time = time.perf_counter()
    with mysql_engine.connect() as conn:
        conn.execute(text("UPDATE sales_transactions SET discount_applied = 0.20 WHERE store_location = 'New York';"))
        conn.commit()
    log_to_csv(f"Update ({durum})", "New York", "MySQL", time.perf_counter() - start_time)

    start_time = time.perf_counter()
    mongo_collection.update_many({"store_location": "New York"}, {"$set": {"discount_applied": 0.20}})
    log_to_csv(f"Update ({durum})", "New York", "MongoDB", time.perf_counter() - start_time)

    # 5. Delete
    start_time = time.perf_counter()
    with mysql_engine.connect() as conn:
        conn.execute(text("DELETE FROM sales_transactions WHERE churned = 'Yes';"))
        conn.commit()
    log_to_csv(f"Delete ({durum})", "Churn Olanlar", "MySQL", time.perf_counter() - start_time)

    start_time = time.perf_counter()
    mongo_collection.delete_many({"churned": "Yes"})
    log_to_csv(f"Delete ({durum})", "Churn Olanlar", "MongoDB", time.perf_counter() - start_time)
    print(f"[{durum}] CRUD İşlemleri tamamlandı ve loglandı.")

if __name__ == "__main__":
    runtests(with_indexes=True)