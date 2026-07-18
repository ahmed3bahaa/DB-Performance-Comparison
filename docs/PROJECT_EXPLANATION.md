# Project Explanation

## Purpose

The goal of this project is to compare MySQL and MongoDB under similar database workloads. The benchmark measures how both systems behave when loading data, querying by key, scanning date ranges, aggregating sales, updating/deleting matching records, joining related data, and running repeated complex queries under resource monitoring.

## Workflow

1. Clean the raw sales dataset.
2. Insert subsets of 10K, 100K, and 1M rows into MySQL and MongoDB.
3. Log insert response time and throughput.
4. Run CRUD and query benchmarks without indexes.
5. Add indexes on `transaction_id` and `transaction_date`.
6. Run CRUD and query benchmarks with indexes.
7. Compare MySQL `INNER JOIN` with MongoDB `$lookup`.
8. Measure CPU and RAM usage for repeated complex queries.
9. Generate charts from the CSV log.

## Main Scripts

- `Main.py`: orchestrates cleaning, insert tests, and CRUD tests.
- `Data_Cleaning.py`: normalizes columns, converts dates, handles hidden missing values, and writes a cleaned CSV.
- `insert.py`: benchmarks bulk inserts for MySQL and MongoDB.
- `CRUD_Operations.py`: benchmarks select, range, aggregation, update, and delete operations.
- `Join.py`: compares a relational join with MongoDB lookup.
- `Cpu_Ram_Testi.py`: samples CPU and memory usage around repeated complex queries.
- `Grafik_Olusturucu.py`: creates result visualizations from `performans_loglari.csv`.
- `config.py`: centralizes paths and database connection settings.

## Data Model

The workload assumes a sales transaction dataset with fields such as:

- `transaction_id`
- `transaction_date`
- `product_category`
- `total_sales`
- `discount_applied`
- `store_location`
- `churned`

MySQL stores the workload in a `sales_transactions` table. MongoDB stores matching records in the configured `performance_results` collection.

## Outputs

Benchmark results are written to:

```text
Sonuclar_ve_Loglar/performans_loglari.csv
```

Charts are generated in the same folder:

- `insert_1m.png`
- `range_query.png`
- `complex_query.png`
- `join_testi.png`
- `donanim_testi.png`

## Notes

This is an educational benchmark project. Results depend heavily on the machine, database configuration, available RAM, index state, storage speed, and whether the dataset is already cached.
