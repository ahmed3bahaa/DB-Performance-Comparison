import os
from Data_Cleaning import temizle
from insert import run_insert_tests
from CRUD_Operations import runtests

def main():

    if os.path.exists("Sonuclar_Ve_Loglar\performans_loglari.csv"):
        os.remove("Sonuclar_Ve_Loglar\performans_loglari.csv")         
    ham_veri_adi = "veri_seti\sales_dataset.csv" 
    temiz_veri_adi = "veri_seti\cleaned_master_1m.csv"
    basari = temizle(input_file=ham_veri_adi, output_file=temiz_veri_adi)
    
    if not basari:
        print("\nData Cleaning Step Failure")
        return
    
    run_insert_tests(data_file=temiz_veri_adi)
 
    runtests(with_indexes=False)

    runtests(with_indexes=True)

if __name__ == "__main__":
    main()