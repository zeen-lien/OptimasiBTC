# PANDUAN BELAJAR & SIMULASI UJIAN SEMINAR PROPOSAL (SEMPRO)
**PROGRAM STUDI TEKNIK INFORMATIKA — FAKULTAS SAINS DAN TEKNOLOGI**  
**UNIVERSITAS ISLAM NAHDLATUL ULAMA (UNISNU) JEPARA**

> *Disusun sinkron 100% dengan naskah cetak final ACC ([`bab 1-3.docx`](file:///d:/OneDrive/Desktop/jurnal/03_Naskah_Skripsi/study2/file%20final/bab%201-3.docx)) dan presentasi [`PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx`](file:///d:/OneDrive/Desktop/jurnal/03_Naskah_Skripsi/study2/PRESENTASI_SEMPRO_ZAINI_LEON_MOTION_FINAL.pptx).*

---

### IDENTITAS RESMI PENELITIAN
* **Nama Mahasiswa:** Zaini Leon Musthofa Kamal
* **NIM:** `231240001455`
* **Program Studi:** Teknik Informatika (S-1) — FST UNISNU Jepara
* **Dosen Pembimbing:** Teguh Tamrin, S.Kom., M.Kom. (`NIY. 4 761220 17 235`)
* **Judul Resmi Proposal:** **Optimasi Hyperparameter LSTM Menggunakan Algoritma Optuna pada Peramalan Realized Volatility Bitcoin**

---

## BAGIAN 0: PAHAMI SKRIPSI KAMU DALAM 3 MENIT (WAJIB BACA PERTAMA!)

Sebelum menghafal jawaban ke penguji, pahami dulu **"cerita besar"** penelitianmu dengan bahasa manusia biasa:

1. **Apa masalahnya?**
   Bitcoin itu pasarnya jalan 24 jam nonstop dan harganya naik-turun sangat liar. Kalau kita nebak **harga besok** (misal: besok harga Rp1,5 miliar atau Rp1,6 miliar), itu hampir mustahil karena pergerakan harga harian cenderung acak (*random walk*).
   **TAPI**, tingkat **kebringasan/keguncangan pasarnya** (*volatilitas*) ternyata punya pola: kalau hari ini pasar lagi guncang hebat, besok cenderung masih guncang; kalau minggu ini tenang, besok cenderung ikut tenang (*volatility clustering*).

2. **Apa yang sebenarnya kita ukur? (Analogi Badai & Termometer)**
   Volatilitas itu seperti "intensitas badai". Ia tidak bisa dilihat dari harga penutupan harian saja (bisa jadi jam 12 siang anjlok 8%, lalu jam 11 malam balik ke harga pagi!). Supaya jujur mengukur guncangan seharian, kita pakai **24 batang harga per 1 jam** dalam sehari, hitung persentase gerak tiap jamnya, kuadratkan, lalu jumlahkan → hasilnya disebut **Realized Variance (RV)**. Lalu di-`ln`-kan menjadi **$\log RV$** supaya angkanya rapi dan tidak menceng ekstrem.

3. **Kenapa pakai LSTM + Optuna?**
   - **LSTM** itu AI pembaca deret waktu yang punya "memori jangka pendek & panjang", cocok membaca pola beruntun (*sequential*) dari hari ke hari tanpa kena *vanishing gradient*.
   - Masalahnya, performa LSTM sangat tergantung **6 setelan (*hyperparameter*)**: seberapa jauh menoleh ke belakang (`lookback`), jumlah neuron (`units`), jumlah lapis (`layers`), tingkat buang koneksi acak (`dropout`), kecepatan belajar (`learning rate`), dan ukuran paket data (`batch size`). Kalau disetel tebak-tebakan manual, hasilnya sering jelek atau *overfitting*.
   - Di sinilah **Optuna (TPE + MedianPruner)** masuk sebagai **"asisten peneliti pintar"**: ia mencoba 50 kombinasi setelan, belajar dari percobaan sebelumnya mana kombinasi yang bagus, dan memotong dini percobaan yang jelek (*pruning*).

4. **Bagaimana cara membuktikan LSTM-Optuna memang bagus & jujur?**
   - Diuji di **lingkungan anti-contek (*anti-data leakage*)**: data dibagi kronologis murni (`2020–2023` buat cari setelan di Optuna, `2020–2025` Train Pool buat latihan model final, `Jan–Sep 2026` buat evaluasi temporal), pakai **jeda pengaman `lookback + 1` hari** di Cross-Validation, dan normalisasi `StandardScaler` dihitung hanya di data latih tiap fold.
   - Diukur pakai metrik **QLIKE** (analogi asuransi banjir: salah menaksir banjir *lebih kecil* dari aslinya dihukum jauh lebih berat daripada menaksir agak kebesaran!).
   - Diadu melawan **4 pembanding (*baseline*)** dan dibuktikan bukan hoki lewat **5 random seed**, uji **Diebold–Mariano**, dan **10.000 Moving-Block Bootstrap**.

### 🧠 4 Jembatan Hafalan Super Cepat (Singkatan Kunci!)
* **4 Fokus Judul:** **`O-L-R-B`** → **O**ptuna (TPE) + **L**STM + **R**ealized Volatility + **B**itcoin.
* **6 Fitur Masukan:** **`RV - Range - Vol - Abs - 5 - 22`**
  1. `log RV` (volatilitas kemarin), 2. `log range` (lebar High/Low), 3. `log volume` (ramainya transaksi), 4. `log absret` (kejutan harga absolut), 5. `rv_mean_5` (rata-rata 5 hari), 6. `rv_mean_22` (rata-rata 22 hari).
* **4 Benteng Anti-Leakage:** **`Kro - Gap - Sca - Iso`** → **Kro**nologis murni + Purge **Gap** (`lookback + 1`) + **Sca**ler per fold + **Iso**lasi data uji 2026.
* **4 Pembanding Baseline:** **`P - H - G - U`** → **P**ersistence, **H**AR-RV, **G**ARCH(1,1), LSTM **U**ntuned.

---

## PETUNJUK TEKNIK MENJAWAB DI DEPAN PENGUJI

> [!TIP]
> **Rumus Menjawab 3 Lapis (Supaya Terlihat Menguasai Materi):**
> 1. **🎯 Hafalan Cepat (5 Detik):** Langsung tembak jawaban intinya di kalimat pertama.
> 2. **🗣️ Jawaban Lisan:** Uraikan alasan logis secara tenang dan runtut.
> 3. **📚 Pegangan Ilmiah:** Sebut angka exact/nama pakar dari Bab II–III biar penguji langsung percaya.
>
> **Kata yang Harus Dihindari:** *"Kayaknya"*, *"Mungkin"*, *"Kurang tahu"*, *"Asal coba"*.  
> **Ganti Dengan:** *"Berdasarkan protokol di Bab III..."*, *"Merujuk pada studi..."*, *"Sesuai batasan masalah..."*.

---

## BAGIAN 1: PERTANYAAN INTI & LATAR BELAKANG (WAJIB DIHAFAL)

### Pertanyaan 1: "Coba jelaskan secara singkat, penelitian skripsi kamu ini sebenarnya ngapain?"
* **💡 Inti Pahamnya:** Prediksi seberapa liar gejolak Bitcoin besok pakai AI (LSTM) yang setelan otaknya dioptimasi otomatis oleh Optuna, tanpa mencontek data masa depan.
* **🎯 Hafalan Cepat:**
  **"Meramalkan *realized volatility* (risiko fluktuasi) Bitcoin satu hari ke depan ($t+1$) menggunakan LSTM yang hyperparameter-nya dioptimasi otomatis oleh Optuna TPE, dievaluasi dengan metrik QLIKE, dan dijaga ketat bebas kebocoran data."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Terima kasih, Bapak/Ibu Penguji. Skripsi ini merancang pipeline komputasi untuk **meramalkan tingkat fluktuasi atau *log realized variance* Bitcoin satu hari ke depan ($\log RV_{t+1}$)** menggunakan *deep learning* **Long Short-Term Memory (LSTM)**. Agar konfigurasi arsitektur LSTM tidak ditentukan lewat coba-coba manual, penelitian ini mengoptimalkannya menggunakan **Optuna (algoritma TPE dan *MedianPruner*)** pada data latih 2020–2023 dengan protokol validasi kronologis berjeda (*purge gap* `lookback + 1` hari) dan normalisasi per *fold*, lalu diuji performanya menggunakan metrik asimetris **QLIKE** terhadap model pembanding."
* **📚 Pegangan Ilmiah:**
  * Data: Kline 1 jam Spot BTC/USDT Binance Vision (1 Jan 2020 – 30 Sep 2026 = **2.464 hari observasi valid** dari 81 arsip bulanan).
  * Target: $\log RV_{t+1}$ satu langkah ke depan.

---

### Pertanyaan 2: "Kenapa memilih Bitcoin, dan kenapa yang diprediksi volatilitasnya, bukan harganya?"
* **💡 Inti Pahamnya:** Menebak harga besok itu seperti menebak lemparan koin (*random walk*), tapi menebak apakah besok badainya besar atau tenang (*volatilitas*) ada polanya karena guncangan pasar selalu mengelompok.
* **🎯 Hafalan Cepat:**
  **"Harga nominal cenderung acak (*random walk*), sedangkan volatilitas punya pola pengelompokan yang dapat dipelajari (*volatility clustering*)."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Ada dua alasan utama, Bapak/Ibu:
  1. **Bitcoin** diperdagangkan 24 jam sehari 7 hari seminggu secara global, sehingga menghasilkan data deret waktu berfrekuensi tinggi dengan lonjakan volatilitas yang kaya untuk dimodelkan.
  2. **Alasan teoretis memilih volatilitas (bukan harga):** Berbagai studi menunjukkan prediksi harga penutupan nominal mendekati lintasan acak (*random walk*) dengan sinyal yang sangat lemah. Sebaliknya, volatilitas memperlihatkan **pengelompokan volatilitas (*volatility clustering*)** (Bollerslev, 1986; Andersen & Bollerslev, 1998)—periode fluktuasi tinggi cenderung diikuti fluktuasi tinggi, dan periode tenang diikuti ketenangan. Itulah sebabnya target proksi *realized variance* jauh lebih rasional dimodelkan secara empiris."
* **📚 Pegangan Ilmiah:** Andersen et al. (2003); Corsi (2009); tercantum di Bab I sub-bab A (Latar Belakang).

---

### Pertanyaan 3: "Apa masalah utama yang melatarbelakangi penelitian kamu?"
* **💡 Inti Pahamnya:** Ada 3 masalah: (1) kripto sangat liar/berubah rezim, (2) model statistik klasik kaku/linier, (3) riset AI sebelumnya banyak yang setel manual dan sering bocor datanya.
* **🎯 Hafalan Cepat:**
  **"Tiga masalah: (1) Lonjakan non-linear dan perubahan rezim volatilitas kripto, (2) Asumsi linier kaku pada model klasik seperti HAR-RV/GARCH, dan (3) Riset AI terdahulu kerap memakai trial-and-error manual serta berisiko kebocoran data (*data leakage*)."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Berdasarkan Bab I, terdapat tiga celah yang ingin diselesaikan:
  1. **Karakter Pasar Kripto:** Bitcoin sering mengalami lonjakan ekstrem (*volatility jumps*) dan perubahan rezim mendadak (Ardia et al., 2019).
  2. **Keterbatasan Model Linier Klasik:** Model parametrik seperti GARCH(1,1) atau regresi linier HAR-RV bekerja pada relasi linier tetap sehingga perlu diuji kemampuannya dibanding arsitektur non-linear seperti LSTM.
  3. **Kelemahan Riset Deep Learning Sebelumnya:** Banyak penelitian masih menyetel *hyperparameter* secara coba-coba manual atau *random search* yang boros waktu, serta kurang ketat menjaga pemisahan kronologis, *purge gap*, maupun normalisasi lokal (*fold-specific scaling*), sehingga rentan mengalami *data leakage*."
* **📚 Pegangan Ilmiah:** Ardia et al. (2019); López de Prado (2018); Bouthillier et al. (2021).

---

### Pertanyaan 4: "Apa kebaruan (*novelty*) dan pembeda skripsimu dibanding 13 penelitian terdahulu?"
* **💡 Inti Pahamnya:** Bukan sekadar ganti model, tapi 4 paket utuh: target RV per jam, tuning otomatis Optuna TPE + Pruner, benteng anti-bocor ketat, dan pembuktian QLIKE + uji DM/Bootstrap.
* **🎯 Hafalan Cepat:**
  **"Empat pembeda dari Tabel 2.1: target *realized variance* 1 jam, optimasi Bayesian Optuna TPE + *MedianPruner*, protokol anti-leakage (*purge gap* `lookback + 1` & *fold scaler*), dan evaluasi asimetris QLIKE + uji DM & Bootstrap."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Merujuk matriks 13 penelitian terdahulu pada Tabel 2.1 Bab II, mayoritas studi Bitcoin masih memprediksi **harga penutupan nominal**, menggunakan *train-test split* sederhana atau grid/manual *tuning*, dan mengevaluasi dengan MSE/MAE tanpa uji signifikansi statistik formal.  
  Penelitian ini mengintegrasikan **empat elemen sekaligus**: (1) target proksi $\log RV_{t+1}$ dari kline 1 jam, (2) penalaan Bayesian **Optuna TPE + MedianPruner** sebanyak 50 *trial* pada data pengembangan 2020–2023, (3) pengendalian *leakage* tiga lapis (kronologis, *purge gap* `lookback + 1`, dan *fold-specific scaler*), serta (4) fungsi kerugian asimetris **QLIKE** yang diuji secara inferensial dengan **Diebold–Mariano (HAC lag 5)** dan **10.000 Moving-Block Bootstrap**."

---

## BAGIAN 2: DATA, REALIZED VOLATILITY (RV), & 6 FITUR MASUKAN

### Pertanyaan 5: "Apa itu Realized Variance (RV), bagaimana cara menghitungnya, dan kenapa harus pakai logaritma ($\log RV$)?"
* **💡 Inti Pahamnya:** RV = jumlah kuadrat gerak harga tiap 1 jam selama 24 jam sehari. Di-`ln`-kan supaya angka yang menceng sangat tajam jadi rapi mendekati kurva normal dan tidak pernah minus saat dibalikkan.
* **🎯 Hafalan Cepat:**
  **"RV adalah jumlah kuadrat *return* logaritmik open-to-close dari bar 1 jam sepanjang satu hari UTC. Diubah ke $\log RV = \ln(RV + 10^{-12})$ untuk meredam kemencengan ekstrem (*skewness*) agar pelatihan LSTM stabil dan varians prediksi tidak pernah negatif."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Volatilitas harian adalah variabel laten yang tidak terlihat hanya dari harga tutup harian. Karena itu diukur lewat proksi operasional **Realized Variance (RV)** melalui tiga langkah:
  1. Kumpulkan seluruh bar 1 jam dalam satu hari UTC (ideal 24 bar, pukul 00:00–23:59 UTC).
  2. Hitung imbal hasil logaritmik tiap bar: $r_{t,h} = \ln(C_{t,h}) - \ln(O_{t,h})$.
  3. Jumlahkan kuadratnya: $\text{RV}_t = \sum_{h \in \mathcal{H}_t} r_{t,h}^2$.
  
  Selanjutnya ditransformasikan menjadi $\log RV_t = \ln(\text{RV}_t + 10^{-12})$. Alasannya ada dua: pertama, data $\text{RV}$ sangat menceng ke kanan (*right-skewed*) sehingga $\ln$ membuat distribusinya jauh lebih simetris dan ramah bagi optimasi gradien LSTM; kedua, prediksi $\log RV$ yang dikembalikan lewat $\exp(\hat{y})$ dijamin **selalu bernilai positif**."
* **📚 Pegangan Ilmiah:** Andersen & Bollerslev (1998); Barndorff-Nielsen & Shephard (2002); Bab III Sub-bab B–C.

---

### Pertanyaan 6: "Data kamu dari mana, Spot atau Futures, dan bagaimana aturan jika ada jam yang hilang?"
* **💡 Inti Pahamnya:** Data resmi **Spot BTC/USDT Binance Vision** (81 file zip bulanan, dicek SHA-256). Jika dalam sehari kurang dari 20 jam (cuma 1 hari: 19 Feb 2020 = 19 bar), hari itu dibuang; kalau 20–23 bar tetap dipakai dan ditandai (*Amandemen A1*).
* **🎯 Hafalan Cepat:**
  **"Data resmi *Spot* BTC/USDT dari Binance Vision (81 berkas bulanan terverifikasi SHA-256). Hari dengan $< 20$ bar dibuang (hanya 19 Feb 2020), menghasilkan tepat 2.464 hari observasi valid."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Data berasal dari arsip resmi publik **Binance Vision** (`data.binance.vision`) pasar **Spot BTC/USDT** resolusi 1 jam (1 Jan 2020 – 30 Sep 2026), sebanyak 81 berkas zip bulanan yang seluruhnya diverifikasi integritasnya menggunakan **hash SHA-256**. Dipilih pasar Spot agar murni menangkap likuiditas perdagangan riil tanpa distorsi *funding rate* maupun likuidasi *leverage* derivatif futures.  
  Untuk menjaga kualitas deret waktu, sesuai **Amandemen Data A1**: hari dengan kelengkapan $< 20$ bar dieliminasi. Dari audit 2.465 hari kalender, ditemukan 15 hari dengan 19–23 bar dan **hanya 1 hari yang dibuang** yaitu **19 Februari 2020** (19 bar), sehingga tersisa **2.464 observasi harian valid**."
* **📚 Pegangan Ilmiah:** Bab III Sub-bab B.1–B.2 (Audit Kualitas dan Amandemen Data A1).

---

### Pertanyaan 7: "Jelaskan 6 fitur masukan kamu! Kenapa tidak pakai RSI, MACD, atau sentimen berita?"
* **💡 Inti Pahamnya:** 6 fitur itu murni informasi volatilitas masa lalu & hari ini (tidak melihat masa depan): RV kemarin, lebar High-Low, Volume, Kejutan Harga, Rata-rata 5 hari, Rata-rata 22 hari. Indikator tren (RSI/MACD) ditolak karena menebak arah harga, bukan besaran gejolak.
* **🎯 Hafalan Cepat:**
  **"Keenam fitur (Tabel 3.1) murni kausal hingga hari $t$: `log RV`, `log range` (rasio max High / min Low), `log volume`, `log absret`, `rv_mean_5`, dan `rv_mean_22`. RSI/MACD tidak dipakai karena mengukur arah tren harga (*lagging*), bukan dispersi varians."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Sesuai Tabel 3.1 Bab III, seluruh 6 fitur dikonstruksi secara kausal hanya memakai data hingga hari $t$ (tanpa informasi hari $t+1$):
  1. **`log RVt`:** $\ln(\text{RV}_t + 10^{-12})$ — menangkap persistensi langsung volatilitas harian terkini.
  2. **`log ranget`:** $\ln(\max_h H_{t,h} / \min_h L_{t,h})$ — mengukur rentang dispersi harga ekstrem tertinggi-terendah dalam sehari (basis estimator Parkinson).
  3. **`log volumet`:** $\ln(\sum_h V_{t,h} + 10^{-12})$ — mengukur intensitas likuiditas & transaksi harian (*Mixture of Distribution Hypothesis*).
  4. **`log absrett`:** $\ln(|\ln(C_t / C_{t-1})| + 10^{-12})$ — mengukur besaran guncangan imbal hasil harian (*price shock*) tanpa memedulikan arah naik/turun.
  5. **`rv_mean_5t`:** Rata-rata $\log RV$ pada 5 observasi kalender terakhir (memori jangka pendek/mingguan).
  6. **`rv_mean_22t`:** Rata-rata $\log RV$ pada 22 observasi kalender terakhir (memori jangka menengah/bulanan).
  
  Indikator seperti RSI/MACD difokuskan untuk arah tren harga (*trend/momentum*), sedangkan target kita adalah besaran varians. Berita/on-chain juga dikecualikan (Batasan Masalah) guna menjaga sinkronisasi *timestamp* per jam."

---

## BAGIAN 3: ARSITEKTUR LSTM & OPTIMASI BAYESIAN OPTUNA

### Pertanyaan 8: "Kenapa pakai LSTM? Kenapa tidak RNN biasa atau Transformer?"
* **💡 Inti Pahamnya:** RNN biasa cepat lupa (*vanishing gradient*); Transformer butuh puluhan/ratusan ribu baris data biar nggak *overfit* sedangkan data harian kita 2.464 baris — jadi LSTM pas di tengah!
* **🎯 Hafalan Cepat:**
  **"RNN konvensional gagal menangani ketergantungan panjang karena *vanishing gradient*, sedangkan Transformer terlalu banyak parameter (*data-hungry*) untuk 2.464 observasi harian; LSTM memiliki jalur *cell state* yang tepat ukurannya."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Ada dua pembanding arsitektur di sini, Bapak/Ibu:
  1. **Dibanding RNN biasa:** RNN standar mengalami *vanishing gradient* saat memproses urutan memori panjang (misal 22 hari ke belakang), sehingga informasi lama memudar. LSTM mengatasi ini melalui **jalur status sel (*cell state*)** dan tiga gerbang logika penyaring.
  2. **Dibanding Transformer:** Studi oleh **Zeng et al. (AAAI 2023)** menunjukkan bahwa model Transformer dengan jutaan parameter cenderung *over-parameterized* dan mudah mengalami *overfitting* pada dataset deret waktu tabular berskala beberapa ribu sampel seperti **2.464 observasi harian** kita. Karena itu LSTM yang ditala secara efisien merupakan pilihan yang proporsional."
* **📚 Pegangan Ilmiah:** Hochreiter & Schmidhuber (1997); Zeng et al. (2023); Greff et al. (2017).

---

### Pertanyaan 9: "Coba jelaskan cara kerja sel LSTM pakai bahasa sederhana!"
* **💡 Inti Pahamnya:** Bayangkan LSTM seperti siswa membaca catatan harian pasar: ada **penghapus** (*Forget Gate*), **pulpen** (*Input Gate*), **buku catatan utama** (*Cell State*), dan **ringkasan jawaban** (*Output Gate*).
* **🎯 Hafalan Cepat:**
  **"Forget Gate menghapus memori usang, Input Gate mencatat info gejolak baru ke Cell State (memori jangka panjang), lalu Output Gate mengeluarkan ringkasan ramalan hari berikutnya."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Satu sel LSTM bekerja melalui empat langkah berurutan pada setiap hari $t$:
  1. **Gerbang Lupa (*Forget Gate*, $f_t$):** Memeriksa fitur hari ini ($x_t$) dan kondisi kemarin ($h_{t-1}$) lewat sigmoid (0 sampai 1) untuk membuang info volatilitas lama yang sudah tidak relevan.
  2. **Gerbang Masuk (*Input Gate*, $i_t$ & $\tilde{c}_t$):** Memutuskan seberapa penting guncangan baru hari ini (sigmoid $i_t$) dan membentuk kandidat memori baru ($\tanh \tilde{c}_t$).
  3. **Pembaruan Status Sel (*Cell State*, $c_t$):** Memori lama yang lolos penyaringan dijumlahkan dengan memori baru: $c_t = f_t \odot c_{t-1} + i_t \odot \tilde{c}_t$. Jalur atas ini mengalir linier sehingga gradien tidak hilang.
  4. **Gerbang Keluar (*Output Gate*, $o_t$ & $h_t$):** Menyaring memori $c_t$ yang dimodulasi $\tanh$ menjadi *hidden state* $h_t$, lalu diproyeksikan lapisan *Dense* linier menjadi prediksi $\log RV_{t+1}$."

---

### Pertanyaan 10: "Kenapa Optuna TPE + MedianPruner? Kenapa bukan Grid Search atau Random Search, dan dari mana angka batas search space-nya?"
* **💡 Inti Pahamnya:** Grid Search mencoba semua kombinasi (lambat sekali); Random Search menembak acak buta; **Optuna TPE** mencatat kombinasi mana yang bagus lalu menebak arah yang lebih pintar di percobaan berikutnya + langsung memotong percobaan jelek di tengah jalan (**MedianPruner**).
* **🎯 Hafalan Cepat:**
  **"Optuna TPE memodelkan probabilitas kombinasi terbaik dari histori *trial* sebelumnya (jauh lebih hemat dari Grid/Random Search), dan *MedianPruner* langsung menghentikan *trial* yang performa awalnya di bawah median."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Grid Search meledak waktunya pada 6 dimensi parameter, sedangkan Random Search tidak belajar dari hasil *trial* sebelumnya. Sebaliknya, **Optuna TPE (Tree-structured Parzen Estimator)** (Bergstra et al., 2011; Akiba et al., 2019) membagi riwayat *trial* ke dalam distribusi konfigurasi bagus $\ell(x)$ dan buruk $g(x)$, lalu memilih *trial* baru yang memaksimalkan $\ell(x)/g(x)$. Ditambah **MedianPruner**, *trial* yang di fold/tahap awal lebih buruk dari nilai median langsung dihentikan (*pruned*).  
  
  Keenam batas *search space* pada **Tabel 3.3** (50 *trial*) mengacu pada literatur empiris (Greff et al., 2017; Srivastava et al., 2014; Kingma & Ba, 2014):
  * `lookback`: **10 – 30 hari** (rentang memori jangka pendek-bulanan tanpa terlalu banyak derau usang)
  * `units`: **16 – 128** (kapasitas representasi seimbang untuk 6 fitur)
  * `layers`: **1 atau 2** (kedalaman hierarki efisien untuk deret waktu finansial)
  * `dropout`: **0,05 – 0,40** (langkah `0,05`, mencegah *overfitting*)
  * `learning_rate`: **$3 \times 10^{-4}$ – $2 \times 10^{-3}$** (skala logaritmik standar Adam)
  * `batch_size`: **16, 32, atau 64**."

---

## BAGIAN 4: VALIDASI ANTI-LEAKAGE, BASELINE, METRIK QLIKE, & HIPOTESIS

### Pertanyaan 11: "Bagaimana pembagian waktunya (Split Data), dan apa peran 2024–2025 vs 2026?"
> [!IMPORTANT]
> **HAFALKAN BAGIAN INI BAIK-BAIK — INI SERING DITANYAKAN PENGUJI!**  
> Perhatikan posisi **2024–2025** sesuai **Tabel 3.2 di `bab 1-3.docx`**: 2024–2025 ikut **Train Pool** (bukan set optimasi Optuna dan bukan test akhir independen), sedangkan 2026 disebut **Evaluasi Temporal** (dengan pengakuan jujur keterbatasan paparan terdahulu)!

* **🎯 Hafalan Cepat:**
  **"Data dibagi kronologis murni menjadi 3 peran: 2020–2023 (1.460 hari) khusus untuk Optuna CV; 2020–2025 (2.191 hari) menjadi Train Pool pelatihan final (90% latih, 10% early stopping); dan Jan–Sep 2026 (273 hari) untuk evaluasi temporal terpisah."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Merujuk **Tabel 3.2 Bab III**, pembagian waktu disusun kronologis tanpa pengacakan:
  1. **Pengembangan (*Development*, 1 Jan 2020 – 31 Des 2023 | 1.460 hari):** Digunakan **eksklusif** untuk pelatihan lipatan CV dan penalaan 50 *trial* Optuna TPE.
  2. **Validasi / Lanjutan Train Pool (1 Jan 2024 – 31 Des 2025 | 731 hari):** Digunakan untuk pemeriksaan pipeline dan masuk ke **Train Pool gabungan (2020–2025 = 2.191 hari)** pada pelatihan model final (dibagi kronologis 90% awal untuk *fit* model/scaler dan 10% akhir untuk pemantauan *early stopping*) — bukan untuk mencari hyperparameter Optuna.
  3. **Evaluasi Temporal (1 Jan 2026 – 30 Sep 2026 | 273 hari):** Dikunci di luar pelatihan dan optimasi Optuna untuk mengevaluasi kinerja out-of-sample, sekaligus kami laporkan jujur di naskah sebagai evaluasi temporal dengan keterbatasan paparan terdahulu."

---

### Pertanyaan 12: "Apa itu *Data Leakage* dan bagaimana kamu membuktikan sistemmu bebas bocor?"
* **💡 Inti Pahamnya:** Data leakage = model tidak sengaja "ngintip kunci jawaban masa depan". Kita cegah di **4 titik**: tidak mengacak tanggal, kasih jeda `lookback + 1` hari di tiap fold CV, hitung `StandardScaler` hanya di data latih tiap fold, dan kunci 2026 dari Optuna.
* **🎯 Hafalan Cepat:**
  **"Data leakage adalah masuknya informasi masa depan ke pelatihan masa lalu. Dicegah lewat 4 lapis: partisi kronologis murni, purge gap `lookback + 1` hari, *scaler* di-fit lokal per fold latih, dan isolasi evaluasi 2026."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Kebocoran data (*look-ahead bias*) sering terjadi jika peneliti melakukan *random K-fold* atau menormalisasi data (*StandardScaler*) secara global sebelum membagi data. Di sistem ini diterapkan 4 pengaman:
  1. **Rolling-Origin Kronologis:** Data latih selalu mendahului data validasi secara kalender.
  2. **Purge Gap (`lookback + 1` hari):** Di setiap *fold* `TimeSeriesSplit`, disisipkan jarak pemisah sebesar `lookback + 1` hari antara ujung data latih dan awal data validasi agar jendela sekuens validasi tidak tumpang tindih dengan target latih, plus buffer `+1` pemutus autokorelasi lag pertama.
  3. **Fold-Specific Scaling:** Mean dan standar deviasi `StandardScaler` hanya dihitung (*fit*) dari potongan *train* tiap fold (atau 90% fit Train Pool), tidak pernah menyentuh data validasi/uji.
  4. **Isolasi Evaluasi 2026:** Pencarian Optuna hanya menyentuh blok 2020–2023."

---

### Pertanyaan 13: "Kenapa memakai QLIKE sebagai metrik utama, bukan MSE atau MAE saja?"
* **💡 Inti Pahamnya:** Volatilitas asli tidak tampak sehingga diukur lewat proksi berderau. Kata Patton (2011), MSE bisa salah meranking model kalau datanya berderau, sedangkan QLIKE tetap konsisten DAN menghukum lebih berat kalau model meremehkan risiko!
* **🎯 Hafalan Cepat:**
  **"Berdasarkan Patton (2011), QLIKE tahan terhadap derau proksi (*robust ranking*) dan bersifat asimetris: meremehkan risiko (*under-prediction*) dihukum lebih berat daripada melebihkannya (*over-prediction*), yang penting dalam analisis risiko."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Karena volatilitas laten diukur menggunakan proksi RV yang mengandung derau, **Patton (2011)** membuktikan bahwa fungsi kerugian QLIKE menghasilkan perankingan model yang tetap konsisten (*noise-robust*), sedangkan MSE/MAE rentan bias oleh ekstremitas skala.  
  Pada **Tabel 3.5**, QLIKE dihitung dari error logaritmik $e_t = \log RV_t - \widehat{\log RV}_t$ dengan rumus $\exp(e_t) - e_t - 1$ (setara $\frac{RV_t}{\widehat{RV}_t} - \ln\frac{RV_t}{\widehat{RV}_t} - 1$). Sebagai ilustrasi, jika $RV = 0{,}10$: tebakan terlalu rendah $\widehat{RV} = 0{,}05$ mendapat QLIKE **0,307**, sedangkan tebakan lebih tinggi $\widehat{RV} = 0{,}15$ (selisih absolut sama $0{,}05$) hanya mendapat QLIKE **0,072** — lebih dari **4 kali lipat** penaltinya untuk *under-prediction*! Meski demikian, **MAE dan RMSE** tetap kami laporkan sebagai metrik sekunder."

---

### Pertanyaan 14: "Apa 4 model baseline pembandingmu dan apa perannya di Bab III?"
* **🎯 Hafalan Cepat:**
  **"Dua pembanding primer untuk uji hipotesis formal adalah Persistence (baseline naif) dan HAR-RV (ekonometrika high-frequency); dua pembanding sekunder adalah GARCH(1,1) Expanding dan LSTM Untuned (mengukur efek Optuna)."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Merujuk **Tabel 3.4 Bab III**, ada 4 baseline terstandar pada grid tanggal evaluasi yang identik:
  1. **Random Walk Persistence (Primer):** $\widehat{\log RV}_{t+1} = \log RV_t$ (*sanity check* minimum; wajib dikalahkan).
  2. **HAR-RV Corsi (Primer):** Regresi OLS 3 skala horizon (harian, mingguan 7 hari, bulanan 22 hari) yang diestimasi pada Train Pool.
  3. **GARCH(1,1) Expanding Window (Sekunder):** Estimasi QML dari return harian dengan *refit* berkala bulanan.
  4. **LSTM Untuned Heuristik (Sekunder):** Konfigurasi baku tanpa Optuna (`lookback=21`, `units=64`, `layers=1`, `dropout=0,20`, `lr=10^-3`, `batch=32`, 5-seed ensemble) — untuk memisahkan kontribusi arsitektur LSTM vs kontribusi penalaan Optuna."

---

### Pertanyaan 15: "Bagaimana rumusan Hipotesis ($H_0$ vs $H_1$) dan cara mengujinya secara statistik?"
* **💡 Inti Pahamnya:** Diuji berpasangan $H_0$ vs $H_1$ (bukan H1 & H2!) dengan selisih $d_t = \text{QLIKE}_{\text{LSTM-Optuna}} - \text{QLIKE}_{\text{Baseline}}$. Karena QLIKE kecil = bagus, kalau LSTM unggul maka $d_t$ bernilai **negatif** ($E[d_t] < 0$).
* **🎯 Hafalan Cepat:**
  **"$H_0: E[d_t] \ge 0$ (LSTM-Optuna tidak lebih baik secara signifikan) vs $H_1: E[d_t] < 0$ (LSTM-Optuna lebih rendah QLIKE-nya secara signifikan). Diuji satu sisi pada $\alpha = 0{,}05$ via Diebold–Mariano (HAC lag 5) dan Moving-Block Bootstrap (blok 20 hari, 10.000 reps) dengan 5 seed tetap."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Sesuai revisi bimbingan di **Bab II Sub-bab I**, hipotesis dirumuskan berpasangan sebagai $H_0$ dan $H_1$ terhadap dua pembanding primer (**Persistence** dan **HAR-RV**), dengan selisih kerugian $d_t = \text{Loss}_{\text{QLIKE}}(\text{LSTM-Optuna})_t - \text{Loss}_{\text{QLIKE}}(\text{Baseline})_t$:
  * **$H_0$ ($E[d_t] \ge 0$):** LSTM-Optuna **tidak menghasilkan** akurasi QLIKE yang lebih baik secara signifikan dibanding Persistence dan HAR-RV pada evaluasi temporal 2026.
  * **$H_1$ ($E[d_t] < 0$):** LSTM-Optuna **menghasilkan** nilai QLIKE yang lebih rendah secara signifikan dibanding kedua baseline tersebut.
  
  Kriteria penerimaan mensyaratkan uji **Diebold–Mariano satu sisi berkoreksi HAC Newey–West (`lag = 5`, $p < 0{,}05$)** DAN **Moving-Block Bootstrap (`block = 20`, `10.000` resampel)** dengan batas atas 95% CI di bawah nol, dijalankan pada **5 seed tetap** `(42, 123, 2024, 7, 99)` agar hasilnya tidak tergantung kebetulan inisialisasi bobot."

---

### Pertanyaan 16: "Pada Bab III tertulis pengujian unit mandiri (*unit testing*), buktinya mana dan apa yang diuji?"
* **🎯 Hafalan Cepat:**
  **"Ada 34 skenario unit test di 4 file dalam folder `tests/` (`test_study2.py`, `test_s2_calendar.py`, `test_s2_split_scaler.py`, `test_s2_analyze.py`) yang semuanya lulus 100% di `pytest`."**
* **🗣️ Jawaban Lisan ke Penguji:**
  "Seluruh kontrak komputasi diuji secara fisik memakai `pytest` dalam direktori `tests/` sebanyak **34 skenario uji otomatis**:
  1. `tests/test_study2.py` (**15 tes**): Integritas data beku, aturan bar, sifat penalti QLIKE, tidak ada fitur bocor masa depan, dan DM/Bootstrap.
  2. `tests/test_s2_calendar.py` (**7 tes**): Konsistensi celah kalender pada model baseline agar tidak melompati hari terhapus secara ilegal.
  3. `tests/test_s2_split_scaler.py` (**6 tes**): Verifikasi isolasi `StandardScaler` hanya di irisan latih per fold dan penegakan purge gap `lookback + 1`.
  4. `tests/test_s2_analyze.py` (**6 tes**): Validasi `validate_prediction_alignment()` agar kelima model dievaluasi pada tanggal yang identik 100%."

---

## BAGIAN 5: PERTANYAAN JEBAKAN PENGUJI (*TRICKY QUESTIONS*)

### Jebakan 1: "Kenapa tidak bikin aplikasi Web atau Android saja sekalian?"
* **🎯 Hafalan Cepat:** **"Skripsi ini desain eksperimental komputasional (menguji akurasi & protokol anti-leakage engine AI-nya), bukan R&D antarmuka aplikasi. Membuat aplikasi tanpa memvalidasi keakuratan modelnya justru berisiko bagi pengguna."**
* **🗣️ Jawaban Lisan:** *"Sesuai Batasan Masalah Bab I dan desain eksperimental komputasional di Bab III, penelitian ini fokus membuktikan keandalan dan keabsahan statistik model peramalan intinya terlebih dahulu. Pengembangan antarmuka web/dashboard merupakan saran implementasi lanjutan setelah model teruji."*

### Jebakan 2: "Kalau hasil nanti model LSTM kamu kalah dari HAR-RV atau LSTM Untuned, apakah skripsimu gagal?"
* **🎯 Hafalan Cepat:** **"Tidak gagal. Pada Tabel 3.5 sudah ditetapkan 3 kategori hasil (Positive, Mixed, Negative) secara pra-registrasi; objektivitas ilmiah jauh lebih bernilai daripada memaksakan hasil harus menang."**
* **🗣️ Jawaban Lisan:** *"Tidak, Bapak/Ibu. Dalam sains komputasi, metode penelitian yang sahih justru menguji hipotesis secara jujur tanpa *p-hacking*. Pada Tabel 3.5 Bab III kami telah menetapkan kriteria hasil **Positive** (mengalahkan kedua baseline primer secara signifikan), **Mixed** (mengalahkan salah satu / Persistence saja), dan **Negative**. Temuan apa pun tetap berkontribusi secara metodologis karena membuktikan bagaimana performa deep learning di bawah kendali data leakage yang sangat ketat."*

### Jebakan 3: "Kenapa periode 2026 disebut 'Evaluasi Temporal', bukan 'Pure Unseen Test'?"
* **🎯 Hafalan Cepat:** **"Sebagai bentuk transparansi metodologis bahwa sebagian rentang 2026 pernah ditinjau sebelumnya pada pipeline, sementara proses pelatihan model final dan penalaan Optuna tetap dikunci ketat sebelum tahun 2026."**
* **🗣️ Jawaban Lisan:** *"Kami sengaja menyebut periode Jan–Sep 2026 sebagai **Evaluasi Temporal** (bukan klaim berlebihan sebagai pure unseen holdout) demi kejujuran ilmiah, mengingat sebagian periode tersebut pernah ditinjau saat pemeriksaan ekosistem pipeline. Namun secara komputasi, parameter Optuna murni dicari di 2020–2023 dan Train Pool berhenti tepat pada 31 Desember 2025."*

### Jebakan 4: "Kenapa di kode ada `gap = lookback + 1`?"
* **🎯 Hafalan Cepat:** **"Penambahan `+1` adalah buffer pengaman ekstra agar antara sampel jendela terakhir data latih dan sampel pertama data validasi benar-benar terputus autokorelasi lag pertamanya."**

---

## BAGIAN 6: CARA BACA RUMUS & MENJELASKAN GAMBAR DI DEPAN PENGUJI

### A. Rumus Wajib Hafal Cara Bacanya
1. **Realized Variance & Log-RV:**
   $$r_{t,h} = \ln(C_{t,h}) - \ln(O_{t,h}), \quad \text{RV}_t = \sum_{h \in \mathcal{H}_t} r_{t,h}^2, \quad \log RV_t = \ln(\text{RV}_t + 10^{-12})$$
   *Baca lisan:* "Return jam ke-h adalah logaritma natural Close dibagi Open; Realized Variance hari t adalah sigma penjumlahan kuadrat return semua bar pada hari tersebut; lalu log RV adalah ln dari RV ditambah konstanta numerik 10 pangkat minus 12 agar tidak error saat RV nol."

2. **QLIKE (dari error logaritmik $e_t = \log RV_t - \widehat{\log RV}_t$):**
   $$\text{QLIKE} = \exp(e_t) - e_t - 1 = \frac{\text{RV}_t}{\widehat{\text{RV}}_t} - \ln\left(\frac{\text{RV}_t}{\widehat{\text{RV}}_t}\right) - 1$$
   *Baca lisan:* "Rasio RV aktual dibagi RV prediksi dikurangi logaritma natural rasio tersebut dikurangi satu — bernilai 0 jika tebakan tepat sempurna, dan menghukum under-prediction jauh lebih berat."

3. **Selisih Uji Diebold–Mariano:**
   $$d_t = \text{Loss}_{\text{QLIKE}}(\text{LSTM-Optuna})_t - \text{Loss}_{\text{QLIKE}}(\text{Baseline})_t$$
   *Baca lisan:* "d sub t adalah loss QLIKE LSTM-Optuna dikurangi loss QLIKE baseline. Karena loss lebih kecil berarti lebih akurat, maka H1 terpenuhi jika rata-rata d bernilai negatif secara signifikan ($E[d_t] < 0$)."

---

### B. Skrip Singkat Menjelaskan 3 Diagram Utama
* **Gambar 2.1 (Arsitektur Sel LSTM):** Tunjuk dari kiri bawah ($x_t$ & $h_{t-1}$ masuk bersama) → tunjuk jalur lurus atas (*Cell State*, jalan tol memori bebas *vanishing gradient*) → jelaskan 3 gerbang di tengah: **Forget Gate** (membuang info usang), **Input Gate + $\tanh$** (mencatat kandidat info baru), **Output Gate** (mengeluarkan $h_t$ yang diproyeksikan jadi $\log RV_{t+1}$).
* **Gambar 2.2 (Kerangka Pemikiran Konseptual — 6 Tahap + Decision Diamond):** Urutkan dari atas ke bawah: (1) Masalah & target $\log RV_{t+1}$, (2) 81 arsip & 6 fitur kausal, (3) Split kronologis & *purge gap* `lookback + 1`, (4) **Optuna TPE + Decision Diamond** (*jika validasi belum konvergen/overfit → balik ke jalur umpan balik/loop trial baru; jika optimal → lanjut ke pelatihan final*), (5) Pelatihan Train Pool & evaluasi temporal 2026 terhadap 4 baseline, (6) Uji statistik DM & Bootstrap untuk memutuskan $H_0$ vs $H_1$.
* **Gambar 3.1 (Alur Tahapan Komputasional — 8 Tahap):** Ikuti 8 kotak berurutan: Akuisisi 81 arsip → Audit & Amandemen A1 (2.464 hari) → Target & 6 Fitur Kausal → Partisi Waktu (2020–2023 / 2020–2025 / 2026) → Optuna TPE 50 *trial* (5-fold CV, gap `lookback+1`, scaler lokal) → Pelatihan Final 90%/10% + 4 Baseline → Uji Statistik DM (HAC lag 5) & Bootstrap → Pelaporan jujur sesuai hasil.

---

## BAGIAN 7: CHEAT-SHEET 1 MENIT SEBELUM MASUK RUANG SIDANG

| Item Kunci | Angka / Spesifikasi Pasti (Sesuai `bab 1-3.docx`) |
| :--- | :--- |
| **Sumber Data** | Spot BTC/USDT Binance Vision 1 jam, **81 berkas zip bulanan**, cek **SHA-256** |
| **Periode & Total Hari** | 1 Jan 2020 – 30 Sep 2026 → **2.464 hari valid** (buang 1 hari: 19 Feb 2020 via Amandemen A1) |
| **Pembagian Waktu** | Dev **2020–2023 (1.460)** · Val ikut Train Pool **2024–2025 (731)** · Train Pool **2.191** · Evaluasi Temporal **2026 (273)** |
| **6 Fitur Kausal** | `log RV`, `log range` (`ln max H / min L`), `log volume`, `log absret`, `rv_mean_5`, `rv_mean_22` |
| **Optuna TPE & Space** | **50 trial**, `MedianPruner`, `lookback` **10–30**, `units` **16–128**, `layers` **1–2**, `dropout` **0,05–0,40**, `lr` **$3\times10^{-4}$–$2\times10^{-3}$**, `batch` **16/32/64** |
| **Anti-Leakage** | Kronologis + 5-fold CV `gap = lookback + 1` + `StandardScaler` per fold + 90%/10% early stopping |
| **4 Pembanding** | **Primer:** Persistence, HAR-RV (OLS: 1, 7, 22 hari) · **Sekunder:** GARCH(1,1) Expanding, LSTM Untuned (`L=21, U=64, D=0.20, lr=1e-3, B=32`) |
| **Uji & Seed** | Loss primer **QLIKE**, sekunder **MAE/RMSE**, **DM one-sided HAC lag 5** ($\alpha=0{,}05$), **Block Bootstrap** (blok 20, 10.000 reps), **5 seed** `(42, 123, 2024, 7, 99)` |
| **Verifikasi Kode** | **34 unit test (`pytest`)** di 4 file `tests/` (**100% passed**) |
