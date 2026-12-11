import sys, os
from pathlib import Path
sys.path.insert(0, r'D:\OneDrive\Desktop\jurnal\scripts')
from deck_kit import Deck, PALETTES, bar_chart, hbar_chart
from morph import apply_morph, name_shape

ROOT = Path(r'D:\OneDrive\Desktop\jurnal')
OUT = ROOT / 'SEMPRO_PPT_ZAINI'
PRE = OUT / 'preview'
PRE.mkdir(parents=True, exist_ok=True)
CHART = PRE / 'qlike.png'

t = PALETTES['midnight']
bar_chart(['Persistence','HAR-RV','GARCH','LSTM-Optuna','LSTM Untuned'], [0.80521,0.46846,0.44898,0.40333,0.34422], str(CHART), t, ylabel='QLIKE (lebih rendah lebih baik)', highlight=[4])

d = Deck(t, running_title='SEMPRO | Zaini Leon')
# 1
d.cover('SEMINAR PROPOSAL | TEKNIK INFORMATIKA', 'Optimasi Hyperparameter LSTM\nMenggunakan Algoritma Optuna', 'pada Peramalan Realized Volatility Bitcoin', 'Zaini Leon Musthofa Kamal  •  231240001455\nFST UNISNU Jepara  •  2026  •  Pembimbing: Teguh Tamrin, S.Kom., M.Kom.')
# 2
d.statement('MASALAH PENELITIAN', 'Harga Bitcoin sulit ditebak, tetapi intensitas gejolaknya menunjukkan pola yang dapat dipelajari.', 'Volatility clustering menjadi dasar pemilihan target realized volatility. Bab I; Andersen et al. (2003); Corsi (2009).')
# 3
d.two_col('RESEARCH GAP', 'Mengapa penelitian ini perlu dilakukan?', 'Yang masih umum', ['Prediksi harga penutupan nominal', 'Tuning manual atau random search', 'Evaluasi hanya MSE/MAE', 'Pemisahan data belum selalu ketat'], 'Yang diuji di sini', ['Target log RV satu hari ke depan', 'Optuna TPE + MedianPruner, 50 trial', 'QLIKE + DM + bootstrap', 'Purge gap dan scaler per fold'], 'Novelty adalah integrasi protokol, bukan klaim bahwa model selalu menang.')
# 4
d.bullets('PERTANYAAN PENELITIAN', 'Tiga pertanyaan yang mengikat eksperimen', [('RQ1', 'Bagaimana merancang LSTM untuk meramalkan log RV Bitcoin satu hari ke depan?'), ('RQ2', 'Apakah Optuna meningkatkan konfigurasi LSTM dibanding LSTM tanpa tuning?'), ('RQ3', 'Bagaimana kinerja model dibanding Persistence, HAR-RV, dan GARCH secara out-of-sample?')], 'Rumusan masalah dan tujuan diselaraskan dengan Bab I.')
# 5
d.kpis('DATA PENELITIAN', 'Data resmi, rentang panjang, audit integritas', [('81', 'arsip bulanan Binance Vision'), ('2.464', 'hari valid'), ('6', 'fitur kausal'), ('273', 'hari test 2026')], 'Spot BTC/USDT, resolusi 1 jam, 1 Jan 2020–30 Sep 2026. Satu hari dengan <20 bar dieliminasi.')
# 6
d.timeline('TARGET', 'Dari 24 bar per hari menjadi target log RV', [('01','Kline 1 jam'),('02','Return log'),('03','Jumlah kuadrat'),('04','Transformasi ln'),('05','Prediksi t+1')], 'RV_t = Σ r²_t,h  •  log RV_t = ln(RV_t + 10⁻¹²)  •  target: log RV_{t+1}')
# 7
d.bullets('FITUR INPUT', 'Enam fitur memakai informasi hingga hari t', [('log RV', 'Persistensi volatilitas terkini'), ('log range + log volume', 'Rentang harga dan intensitas transaksi'), ('log absret', 'Besaran kejutan harga tanpa arah'), ('rv_mean_5 + rv_mean_22', 'Memori jangka pendek dan menengah')], 'RSI/MACD tidak dipakai karena fokus penelitian adalah besaran volatilitas, bukan arah harga.')
# 8
d.timeline('KERANGKA METODE', 'Pipeline penelitian dari data sampai bukti', [('01','Data & audit'),('02','Feature engineering'),('03','Optuna TPE'),('04','LSTM + baseline'),('05','Evaluasi'),('06','Inferensi')], 'Split kronologis: Dev 2020–2023  •  Val 2024–2025  •  Test 2026.')
# 9
d.two_col('ARSITEKTUR', 'LSTM membaca urutan, bukan satu titik', 'Masukan', ['6 fitur kausal', 'Lookback 10–30 hari', 'Urutan harian'], 'Sel LSTM', ['Forget gate menyaring memori lama', 'Input gate mencatat sinyal baru', 'Output gate menghasilkan log RV_{t+1}'], 'LSTM dipilih sebagai kompromi antara RNN biasa yang mudah kehilangan memori dan Transformer yang lebih data-hungry.')
# 10
d.bullets('OPTIMASI HYPERPARAMETER', 'Optuna membuat pencarian konfigurasi lebih terarah', [('TPE', 'Belajar dari trial baik dan buruk untuk memilih konfigurasi berikutnya.'), ('MedianPruner', 'Menghentikan trial yang sejak awal berada di bawah median.'), ('50 trial', 'Pencarian pada lookback, units, layers, dropout, learning rate, batch size.')], 'Validasi menggunakan 5-fold Purged Rolling-Origin CV pada data pengembangan.')
# 11
d.two_col('ANTI-DATA LEAKAGE', 'Data masa depan tidak boleh ikut memilih model', 'Benteng protokol', ['Split kronologis murni', 'Purge gap = lookback + 1 hari', 'StandardScaler dihitung per fold', 'Test 2026 diisolasi'], 'Makna', ['Hasil lebih realistis', 'Tidak ada informasi test saat tuning', 'Skala train tidak “membocorkan” masa depan', 'Reproducible dan dapat diaudit'], 'Protokol dijelaskan di Bab III dan didukung 34 unit test.')
# 12
d.two_col('EVALUASI', 'QLIKE menjadi metrik utama', 'Metrik', ['QLIKE: semakin rendah semakin baik', 'MAE dan RMSE pada skala log RV', 'Diebold–Mariano, HAC Newey-West lag 5'], 'Keandalan', ['5 random seed', 'Moving-Block Bootstrap', '10.000 replikasi; blok 20'], 'Pengujian membedakan performa yang konsisten dari hasil yang mungkin terjadi karena satu pembagian data.')
# 13
d.chart('HASIL RUN TERSEDIA', 'Perbandingan QLIKE test 2026', str(CHART), 'LSTM Untuned memiliki QLIKE terendah pada run ini; LSTM-Optuna tetap mengungguli baseline klasik dan Persistence.', 'Sumber: hasil eksperimen Study 2 / MASTER_CONTEXT_AI.md.')
# 14
d.two_col('HIPOTESIS & BATASAN', 'Kesimpulan harus jujur terhadap hasil', 'Hipotesis yang diuji', ['LSTM-Optuna dibandingkan dengan empat baseline', 'Keunggulan diuji, bukan diasumsikan', 'Bukti dilihat dari metrik dan uji inferensial'], 'Batasan', ['Data hanya Spot BTC/USDT', 'Horizon satu hari ke depan', 'Fitur dibatasi variabel pasar', 'Hasil kategori mixed, bukan kemenangan mutlak'], 'DM vs Persistence: p = 5,18×10⁻⁶. DM vs HAR-RV: p = 0,05344.')
# 15
d.closing('Terima kasih', 'Penelitian ini menguji pipeline forecasting yang ketat, terukur, dan dapat direproduksi.', 'Zaini Leon Musthofa Kamal  •  231240001455  •  Teknik Informatika FST UNISNU Jepara')

# name recurring anchors for Morph continuity
for i, s in enumerate(d.prs.slides):
    for j, sh in enumerate(list(s.shapes)[:3]):
        try: name_shape(sh, f'frame_{j}')
        except Exception: pass
    if i > 0: apply_morph(s, 1000 if i not in (1,14) else 1300, 'byObject', 'fade')

out = OUT / 'PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx'
d.save(str(out))
print(out)
print('slides', len(d.prs.slides))
