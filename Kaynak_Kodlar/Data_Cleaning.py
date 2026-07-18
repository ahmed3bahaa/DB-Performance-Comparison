import pandas as pd
import numpy as np


print("Data uploading...")
df = pd.read_csv(r"veri_seti\retail_data.csv")


df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_').str.replace('-', '_')

# 3. Tarih Sütunlarını Dönüştür
# Not: Veri setindeki tarih sütunlarının tam isimlerini buraya ekle
date_columns = ['transaction_date', 'last_purchase_date', 'product_manufacture_date', 'product_expiry_date', 'promotion_start_date', 'promotion_end_date']
print("changing date related columns into their DATETIME right format...")
for col in date_columns:
    if col in df.columns:
        # errors='coerce' hatalı formatları NaT (Not a Time) yapar, program çökmez
        df[col] = pd.to_datetime(df[col], errors='coerce') 

# 4. Gizli Eksik Verileri Temizle 

df.replace(['N/A', 'NA', 'Unknown', '-', ' ', ''], np.nan, inplace=True)

# Benzersiz değer sayısı az olan sütunları bul (örneğin 20'den az benzersiz değer varsa)
for col in df.select_dtypes(include=['object']).columns:
    if df[col].nunique() < 20:
        df[col] = df[col].astype('category')

# Clean data location
df.to_csv(r"veri_seti\cleaned_master_1m.csv", index=False)
print("Process Completed!")
# 