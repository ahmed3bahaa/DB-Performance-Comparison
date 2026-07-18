import time
import psutil
from sqlalchemy import create_engine, text
from pymongo import MongoClient

MYSQL_URI = "mysql+pymysql://root:ahmed123@localhost/Sales_Transactions_Performans"
MONGO_URI = "mongodb://localhost:27017/" 

def run_resource_test():
    print(" CPU and RAM Test")
    mysql_engine = create_engine(MYSQL_URI)
    mongo_client = MongoClient(MONGO_URI)
    mongo_collection = mongo_client["performance_analysis_mongodb"]["performance_results"]

    # CPU percentage shoud be reseted before starting to get accurate results of each database
    psutil.cpu_percent(interval=None)
    
    print("\n10 Complex Queries Executing for MySql and mongodb")

  
    print("\nmysql test starts...")
    #i chose random columns to test
    mysql_query = "SELECT product_category, SUM(total_sales) as rev FROM sales_transactions GROUP BY product_category ORDER BY rev DESC LIMIT 5;"
    
    
    ram_before = psutil.virtual_memory().used / (1024 * 1024) # MB 
    
   
    with mysql_engine.connect() as conn:
        for _ in range(10): 
            conn.execute(text(mysql_query))
            
    # post Test calculations
    mysql_cpu = psutil.cpu_percent(interval=None) 
    ram_after = psutil.virtual_memory().used / (1024 * 1024)
    mysql_ram_diff = abs(ram_after - ram_before)
    
    print(f" MySQL Ortalama CPU Kullanımı : % {mysql_cpu:.1f}")
    print(f" MySQL Bellek  Kullanımı: {mysql_ram_diff:.2f} MB")

  # MongocB Test
    print("\ mongodb Test Ediliyor")
    mongo_pipeline = [{"$group": {"_id": "$product_category", "rev": {"$sum": "$total_sales"}}}, {"$sort": {"rev": -1}}, {"$limit": 5}]
    #since mongodb is schema based + json based data is retrieved as json too
    psutil.cpu_percent(interval=None) # REset once again for the other test
    ram_before = psutil.virtual_memory().used / (1024 * 1024)
    
    
    for _ in range(10):
        list(mongo_collection.aggregate(mongo_pipeline))
        
     # post Test calculations
    mongo_cpu = psutil.cpu_percent(interval=None)
    ram_after = psutil.virtual_memory().used / (1024 * 1024)
    mongo_ram_diff = abs(ram_after - ram_before)
    
    print(f"-> MongoDB Ortalama CPU Kullanımı : % {mongo_cpu:.1f}")
    print(f"-> MongoDB Bellek  Dalgalanması: {mongo_ram_diff:.2f} MB")

    

if __name__ == "__main__":
    run_resource_test()