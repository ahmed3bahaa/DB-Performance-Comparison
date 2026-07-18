import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
plt.style.use('ggplot')
sns.set_theme(style="whitegrid")

# Çıktı 
cikti_klasoru = r'Sonuclar_Ve_Loglar'

if not os.path.exists(cikti_klasoru):
    os.makedirs(cikti_klasoru)


def grafik_ciz():
    log_dosyasi = os.path.join(cikti_klasoru, 'performans_loglari.csv')

    if not os.path.exists(log_dosyasi):
        print(f"HATA: '{log_dosyasi}' bulunamadı. Lütfen önce testleri çalıştırın.")
        return

    # Log dosyasını oku
    df = pd.read_csv(log_dosyasi)


    df_insert_1m = df[
        (df['Test Turu'] == 'Insert') &
        (df['Satir Sayisi / Detay'] == '1000000')
    ]

    if not df_insert_1m.empty:
        plt.figure(figsize=(10, 6))

        ax = sns.barplot(
            x='Veritabani',
            y='Response Time (Sn)',
            data=df_insert_1m,
            palette=['#3498db', '#2ecc71']
        )

        plt.title(
            '1 Milyon Satır Insert  Süresi Karşılaştırması',
            fontsize=14,
            fontweight='bold'
        )
        plt.ylabel('Süre (Saniye)', fontsize=12)
        plt.xlabel('Veritabanı Motoru', fontsize=12)

        for p in ax.patches:
            ax.annotate(
                f"{p.get_height():.2f} sn",
                (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center',
                va='center',
                xytext=(0, 10),
                textcoords='offset points',
                fontweight='bold'
            )

        plt.tight_layout()
        plt.savefig(os.path.join(cikti_klasoru, 'insert_1m.png'), dpi=300)
        plt.close()
        print("-> 'insert_1m.png' kaydedildi.")

   #indexed vs non-indexed Graph for Range Query
    df_range = df[df['Test Turu'].str.contains('Select Range', na=False)]

    if not df_range.empty:
        df_range = df_range.copy()

        df_range['Durum'] = df_range['Test Turu'].apply(
            lambda x: 'İndeksli' if 'İndeksli' in str(x) else 'İndekssiz'
        )

        plt.figure(figsize=(10, 6))

        ax = sns.barplot(
            x='Veritabani',
            y='Response Time (Sn)',
            hue='Durum',
            data=df_range,
            palette=['#e74c3c', '#27ae60']
        )

        plt.title(
            'Aralık Sorgusu (Range Query): İndekssiz vs İndeksli',
            fontsize=14,
            fontweight='bold'
        )
        plt.ylabel('Süre (Saniye)', fontsize=12)
        plt.xlabel('Veritabanı Motoru', fontsize=12)
        plt.legend(title='İndeks Durumu')

        for p in ax.patches:
            height = p.get_height()
            if height > 0:
                ax.annotate(
                    f"{height * 1000:.1f} ms",
                    (p.get_x() + p.get_width() / 2., height),
                    ha='center',
                    va='center',
                    xytext=(0, 10),
                    textcoords='offset points',
                    fontsize=9
                )

        plt.tight_layout()
        plt.savefig(os.path.join(cikti_klasoru, 'range_query.png'), dpi=300)
        plt.close()
        print("-> 'range_query.png' kaydedildi.")

 #complex Query Graph (Indexed vs Non-Indexed)
    df_complex = df[
        (df['Test Turu'] == 'Complex Query (İndeksli)') |
        (df['Test Turu'] == 'Complex Query')
    ]

    if not df_complex.empty:
        df_complex_latest = df_complex.tail(2)

        plt.figure(figsize=(8, 5))

        ax = sns.barplot(
            x='Veritabani',
            y='Response Time (Sn)',
            data=df_complex_latest,
            palette=['#9b59b6', '#f1c40f']
        )

        plt.title(
            'Karmaşık Sorgu (Kategori Bazlı Toplam Satış)',
            fontsize=14,
            fontweight='bold'
        )
        plt.ylabel('Süre (Saniye)', fontsize=12)
        plt.xlabel('Veritabanı Motoru', fontsize=12)

        for p in ax.patches:
            height = p.get_height()
            if height > 0:
                ax.annotate(
                    f"{height:.3f} sn",
                    (p.get_x() + p.get_width() / 2., height),
                    ha='center',
                    va='center',
                    xytext=(0, 10),
                    textcoords='offset points',
                    fontweight='bold'
                )

        plt.tight_layout()
        plt.savefig(os.path.join(cikti_klasoru, 'complex_query.png'), dpi=300)
        plt.close()
        print("-> 'complex_query.png' kaydedildi.")


def ekstra_grafikleri_ciz():
   

  #join vs lookup Graph
    join_data = pd.DataFrame({
        'Veritabani': ['MySQL', 'MongoDB'],
        'Sure': [0.0147, 0.1497]
    })

    plt.figure(figsize=(8, 5))

    ax = sns.barplot(
        x='Veritabani',
        y='Sure',
        data=join_data,
        palette=['#3498db', '#2ecc71']
    )

    plt.title(
        'Tablo Birleştirme (JOIN vs $lookup) Yanıt Süresi',
        fontsize=14,
        fontweight='bold'
    )
    plt.ylabel('Süre (Saniye)', fontsize=12)
    plt.xlabel('Veritabanı Motoru', fontsize=12)

    for p in ax.patches:
        height = p.get_height()
        ax.annotate(
            f"{height:.4f} sn",
            (p.get_x() + p.get_width() / 2., height),
            ha='center',
            va='center',
            xytext=(0, 10),
            textcoords='offset points',
            fontweight='bold'
        )

    plt.tight_layout()
    plt.savefig(os.path.join(cikti_klasoru, 'join_testi.png'), dpi=300)
    plt.close()
    print("-> 'join_testi.png' başarıyla kaydedildi.")

   #CPU ve RAM Graph
    donanim_data = pd.DataFrame({
        'Veritabani': ['MySQL', 'MongoDB'],
        'CPU': [14.7, 16.6],
        'RAM': [423.89, 763.80]
    })

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    fig.suptitle(
        'Karmaşık Sorgu (Stres Testi) Donanım Tüketimi',
        fontsize=16,
        fontweight='bold'
    )


    sns.barplot(
        x='Veritabani',
        y='CPU',
        data=donanim_data,
        palette=['#e74c3c', '#f1c40f'],
        ax=axes[0]
    )

    axes[0].set_title('Ortalama CPU Kullanımı (%)', fontsize=12)
    axes[0].set_ylabel('CPU (%)', fontsize=11)
    axes[0].set_xlabel('')
    axes[0].set_ylim(0, 25)

    for p in axes[0].patches:
        axes[0].annotate(
            f"% {p.get_height():.1f}",
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha='center',
            va='center',
            xytext=(0, 10),
            textcoords='offset points',
            fontweight='bold'
        )

  
    sns.barplot(
        x='Veritabani',
        y='RAM',
        data=donanim_data,
        palette=['#9b59b6', '#34495e'],
        ax=axes[1]
    )

    axes[1].set_title('Bellek (RAM) Tüketimi (MB)', fontsize=12)
    axes[1].set_ylabel('RAM (MB)', fontsize=11)
    axes[1].set_xlabel('')
    axes[1].set_ylim(0, 900)

    for p in axes[1].patches:
        axes[1].annotate(
            f"{p.get_height():.2f} MB",
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha='center',
            va='center',
            xytext=(0, 10),
            textcoords='offset points',
            fontweight='bold'
        )

    plt.tight_layout()
    plt.savefig(os.path.join(cikti_klasoru, 'donanim_testi.png'), dpi=300)
    plt.close()
    print("-> 'donanim_testi.png' başarıyla kaydedildi.")


def tum_grafikleri_ciz():
    grafik_ciz()
    ekstra_grafikleri_ciz()


if __name__ == "__main__":
    tum_grafikleri_ciz()