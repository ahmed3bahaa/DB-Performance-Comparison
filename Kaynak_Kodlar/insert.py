import pandas as pd
import time
import csv
import os
from sqlalchemy import create_engine
from pymongo import MongoClient

MYSQL_URI = "mysql+pymysql://root:ahmed123@localhost/Sales_Transactions_Performans"
MONGO_URI = "mongodb://localhost:27017/" 

def log_to_csv(test_name, batch_size, db_name, response_time, throughput):
    file_exists = os.path.isfile('ٍSonuclar_Ve_Loglar\performans_loglari.csv')
    with open('ٍSonuclar_Ve_Loglar\performans_loglari.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['Test Turu', 'Satir Sayisi / Detay', 'Veritabani', 'Response Time (Sn)', 'Throughput (Islem/Sn)'])
        writer.writerow([test_name, batch_size, db_name, round(response_time, 4), round(throughput, 0)])

def run_insert_tests(data_file="veri_seti/cleaned_master_1m.csv"):
    print("\n--- ADIM 1: Insert (Yazma) Testleri Başlıyor ---")
    df = pd.read_csv(data_file)
    test_sizes = [10000, 100000, 1000000]
    
    mysql_engine = create_engine(MYSQL_URI)
    mongo_client = MongoClient(MONGO_URI)
    mongo_collection = mongo_client["performance_analysis_mongodb"]["performance_results"]

    for size in test_sizes:
        print(f"\n[Test Boyutu: {size} Satır]")
        df_subset = df.head(size)
        
        # MySQL Insert
        start_time = time.perf_counter()
        df_subset.to_sql('sales_transactions', con=mysql_engine, if_exists='append', index=False, chunksize=5000)
        mysql_time = time.perf_counter() - start_time
        mysql_throughput = size / mysql_time if mysql_time > 0 else 0
        print(f" MySQL -> Süre: {mysql_time:.2f} sn | Hız: {mysql_throughput:.0f} satir/sn")
        log_to_csv("Insert", size, "MySQL", mysql_time, mysql_throughput)

        # MongoDB Insert
        records_for_mongo = df_subset.to_dict(orient='records')
        mongo_collection.drop() 
        start_time = time.perf_counter()
        mongo_collection.insert_many(records_for_mongo)
        mongo_time = time.perf_counter() - start_time
        mongo_throughput = size / mongo_time if mongo_time > 0 else 0
        print(f" MongoDB -> Süre: {mongo_time:.2f} sn | Hız: {mongo_throughput:.0f} satir/sn")
        log_to_csv("Insert", size, "MongoDB", mongo_time, mongo_throughput)

if __name__ == "__main__":
    run_insert_tests()