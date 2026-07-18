# GitHub Deployment Guide

## Target Repository

```text
https://github.com/ahmed3bahaa/DB-Performance-Comparison.git
```

## Recommended Repository Description

```text
Python benchmark suite comparing MySQL and MongoDB insert, CRUD, indexed query, join/lookup, and hardware-resource performance.
```

## Suggested Topics

```text
python, mysql, mongodb, database-performance, benchmarking, sqlalchemy, pymongo, pandas, seaborn, data-visualization
```

## Publish Commands

From the prepared repository root:

```bash
git remote add origin https://github.com/ahmed3bahaa/DB-Performance-Comparison.git
git branch -M main
git push -u origin main
```

## Clean Clone Verification

```bash
git clone https://github.com/ahmed3bahaa/DB-Performance-Comparison.git
cd DB-Performance-Comparison
pip install -r requirements.txt
python -m py_compile Kaynak_Kodlar/*.py
```

Full benchmark execution also requires MySQL, MongoDB, and `veri_seti/sales_dataset.csv`.

## Commit Strategy Used

```text
feat: add database benchmark scripts
data: add benchmark results and charts
docs: add performance comparison report
fix: clean benchmark configuration and script paths
docs: add benchmark README and project guide
```
