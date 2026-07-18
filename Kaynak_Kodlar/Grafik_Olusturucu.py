import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from config import RESULTS_CSV, RESULTS_DIR, ensure_results_dir


plt.style.use("ggplot")
sns.set_theme(style="whitegrid")


def _annotate_bars(ax, suffix="", multiplier=1.0):
    for patch in ax.patches:
        height = patch.get_height()
        if height > 0:
            ax.annotate(
                f"{height * multiplier:.2f}{suffix}",
                (patch.get_x() + patch.get_width() / 2.0, height),
                ha="center",
                va="center",
                xytext=(0, 10),
                textcoords="offset points",
                fontsize=9,
                fontweight="bold",
            )


def grafik_ciz():
    ensure_results_dir()

    if not RESULTS_CSV.exists():
        print(f"Missing log file: {RESULTS_CSV}. Run the benchmark scripts first.")
        return

    df = pd.read_csv(RESULTS_CSV)

    df_insert_1m = df[
        (df["Test Turu"] == "Insert") &
        (df["Satir Sayisi / Detay"].astype(str) == "1000000")
    ]
    if not df_insert_1m.empty:
        plt.figure(figsize=(10, 6))
        ax = sns.barplot(
            x="Veritabani",
            y="Response Time (Sn)",
            hue="Veritabani",
            data=df_insert_1m,
            palette=["#3498db", "#2ecc71"],
            legend=False,
        )
        plt.title("1 Million Row Insert Time Comparison", fontsize=14, fontweight="bold")
        plt.ylabel("Time (seconds)", fontsize=12)
        plt.xlabel("Database Engine", fontsize=12)
        _annotate_bars(ax, " sec")
        plt.tight_layout()
        plt.savefig(RESULTS_DIR / "insert_1m.png", dpi=300)
        plt.close()
        print("Saved insert_1m.png")

    df_range = df[df["Test Turu"].str.contains("Select Range", na=False)].copy()
    if not df_range.empty:
        df_range["Durum"] = df_range["Test Turu"].apply(
            lambda value: "Indexed" if "ndeksli" in str(value) else "No index"
        )

        plt.figure(figsize=(10, 6))
        ax = sns.barplot(
            x="Veritabani",
            y="Response Time (Sn)",
            hue="Durum",
            data=df_range,
            palette=["#e74c3c", "#27ae60"],
        )
        plt.title("Range Query: No Index vs Indexed", fontsize=14, fontweight="bold")
        plt.ylabel("Time (seconds)", fontsize=12)
        plt.xlabel("Database Engine", fontsize=12)
        plt.legend(title="Index State")
        _annotate_bars(ax, " ms", multiplier=1000)
        plt.tight_layout()
        plt.savefig(RESULTS_DIR / "range_query.png", dpi=300)
        plt.close()
        print("Saved range_query.png")

    df_complex = df[df["Test Turu"].str.contains("Complex Query", na=False)]
    if not df_complex.empty:
        df_complex_latest = df_complex.tail(2)

        plt.figure(figsize=(8, 5))
        ax = sns.barplot(
            x="Veritabani",
            y="Response Time (Sn)",
            hue="Veritabani",
            data=df_complex_latest,
            palette=["#9b59b6", "#f1c40f"],
            legend=False,
        )
        plt.title("Complex Query: Category Revenue", fontsize=14, fontweight="bold")
        plt.ylabel("Time (seconds)", fontsize=12)
        plt.xlabel("Database Engine", fontsize=12)
        _annotate_bars(ax, " sec")
        plt.tight_layout()
        plt.savefig(RESULTS_DIR / "complex_query.png", dpi=300)
        plt.close()
        print("Saved complex_query.png")


def ekstra_grafikleri_ciz():
    ensure_results_dir()

    join_data = pd.DataFrame(
        {
            "Veritabani": ["MySQL", "MongoDB"],
            "Sure": [0.0147, 0.1497],
        }
    )
    plt.figure(figsize=(8, 5))
    ax = sns.barplot(
        x="Veritabani",
        y="Sure",
        hue="Veritabani",
        data=join_data,
        palette=["#3498db", "#2ecc71"],
        legend=False,
    )
    plt.title("JOIN vs $lookup Response Time", fontsize=14, fontweight="bold")
    plt.ylabel("Time (seconds)", fontsize=12)
    plt.xlabel("Database Engine", fontsize=12)
    _annotate_bars(ax, " sec")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "join_testi.png", dpi=300)
    plt.close()
    print("Saved join_testi.png")

    hardware_data = pd.DataFrame(
        {
            "Veritabani": ["MySQL", "MongoDB"],
            "CPU": [14.7, 16.6],
            "RAM": [423.89, 763.80],
        }
    )
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle("Complex Query Hardware Consumption", fontsize=16, fontweight="bold")

    sns.barplot(
        x="Veritabani",
        y="CPU",
        hue="Veritabani",
        data=hardware_data,
        palette=["#e74c3c", "#f1c40f"],
        legend=False,
        ax=axes[0],
    )
    axes[0].set_title("Average CPU Usage (%)", fontsize=12)
    axes[0].set_ylabel("CPU (%)", fontsize=11)
    axes[0].set_xlabel("")
    axes[0].set_ylim(0, 25)
    _annotate_bars(axes[0], "%")

    sns.barplot(
        x="Veritabani",
        y="RAM",
        hue="Veritabani",
        data=hardware_data,
        palette=["#9b59b6", "#34495e"],
        legend=False,
        ax=axes[1],
    )
    axes[1].set_title("RAM Usage (MB)", fontsize=12)
    axes[1].set_ylabel("RAM (MB)", fontsize=11)
    axes[1].set_xlabel("")
    axes[1].set_ylim(0, 900)
    _annotate_bars(axes[1], " MB")

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "donanim_testi.png", dpi=300)
    plt.close()
    print("Saved donanim_testi.png")


def tum_grafikleri_ciz():
    grafik_ciz()
    ekstra_grafikleri_ciz()


if __name__ == "__main__":
    tum_grafikleri_ciz()
