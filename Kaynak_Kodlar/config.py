import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "veri_seti"
RESULTS_DIR = PROJECT_ROOT / "Sonuclar_ve_Loglar"
RESULTS_CSV = RESULTS_DIR / "performans_loglari.csv"

MYSQL_URI = os.getenv(
    "MYSQL_URI",
    "mysql+pymysql://root:your_password@localhost/Sales_Transactions_Performans",
)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB = os.getenv("MONGO_DB", "performance_analysis_mongodb")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "performance_results")


def ensure_results_dir() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
