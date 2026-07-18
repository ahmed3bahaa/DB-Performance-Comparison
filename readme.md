# DB Performance Comparison

Python-based benchmark project that compares MySQL and MongoDB performance across bulk inserts, single-record lookups, range queries, aggregation, update/delete operations, JOIN vs `$lookup`, and CPU/RAM usage.

**Suggested GitHub description:** Python benchmark suite comparing MySQL and MongoDB insert, CRUD, indexed query, join/lookup, and hardware-resource performance.

## Project Overview

This project evaluates relational and document database performance using the same sales transaction workload. It prepares a cleaned dataset, loads it into MySQL and MongoDB, runs comparable operations, records response times and throughput, and generates visual charts for analysis.

The repository includes:

- Python source code for running the benchmark workflow.
- Existing benchmark logs in CSV format.
- Generated charts for insert, range query, complex query, join, and hardware tests.
- A PDF report documenting the experiment.

## Benchmark Areas

- Bulk insert at 10,000, 100,000, and 1,000,000 rows.
- Single-record lookup by `transaction_id`.
- Date range queries for the year 2022.
- Aggregation by product category and total sales.
- Update operations by store location.
- Delete operations by churn state.
- Indexed vs non-indexed query comparison.
- MySQL `INNER JOIN` vs MongoDB `$lookup`.
- CPU and RAM usage during repeated complex queries.

## Project Structure

```text
.
|-- Kaynak_Kodlar/
|   |-- Main.py                 # Full benchmark workflow
|   |-- Data_Cleaning.py        # Dataset cleaning and normalization
|   |-- insert.py               # Bulk insert tests
|   |-- CRUD_Operations.py      # Select, range, aggregation, update, delete tests
|   |-- Join.py                 # MySQL JOIN vs MongoDB lookup test
|   |-- Cpu_Ram_Testi.py        # CPU/RAM usage test
|   |-- Grafik_Olusturucu.py    # Chart generation
|   `-- config.py               # Shared paths and database configuration
|-- Sonuclar_ve_Loglar/
|   |-- performans_loglari.csv
|   |-- insert_1m.png
|   |-- range_query.png
|   |-- complex_query.png
|   |-- join_testi.png
|   `-- donanim_testi.png
|-- doc/
|   `-- Rapor.pdf
|-- docs/
|   |-- PROJECT_EXPLANATION.md
|   `-- GITHUB_DEPLOYMENT.md
|-- .env.example
|-- requirements.txt
`-- readme.md
```

## Requirements

- Python 3.10+
- MySQL Server
- MongoDB Server
- A sales dataset placed at `veri_seti/sales_dataset.csv`

Python packages:

```bash
pip install -r requirements.txt
```

## Configuration

Copy the example environment file and update the MySQL password if needed:

```bash
cp .env.example .env
```

Environment variables:

```text
MYSQL_URI=mysql+pymysql://root:your_password@localhost/Sales_Transactions_Performans
MONGO_URI=mongodb://localhost:27017/
MONGO_DB=performance_analysis_mongodb
MONGO_COLLECTION=performance_results
```

The raw dataset directory is intentionally ignored by Git because it can be large. Put the source CSV here:

```text
veri_seti/sales_dataset.csv
```

## Run

Run the full workflow:

```bash
python Kaynak_Kodlar/Main.py
```

Run only insert tests:

```bash
python Kaynak_Kodlar/insert.py
```

Run CRUD/query tests:

```bash
python Kaynak_Kodlar/CRUD_Operations.py
```

Run JOIN vs lookup:

```bash
python Kaynak_Kodlar/Join.py
```

Generate charts from the CSV log:

```bash
python Kaynak_Kodlar/Grafik_Olusturucu.py
```

## Existing Results

The included `Sonuclar_ve_Loglar/performans_loglari.csv` captures completed benchmark results. Highlights from the included run:

- MongoDB insert throughput was higher than MySQL for 10K, 100K, and 1M rows.
- Indexes reduced MySQL single-select and range-query response times dramatically.
- MongoDB showed strong range-query and delete performance in the recorded run.
- MySQL JOIN was faster than MongoDB `$lookup` in the included join test.

See the chart PNG files and `doc/Rapor.pdf` for the full report.

## Validation

The Python files were syntax-checked with:

```bash
python -m py_compile Kaynak_Kodlar/*.py
```

Full benchmark execution requires local MySQL, MongoDB, and the raw dataset.
