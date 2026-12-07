# Laporan Black Box Testing Model Deteksi dan Klasifikasi

> Versi yang lebih mudah dibaca tersedia di [black-box-testing-model-manusiawi.md](black-box-testing-model-manusiawi.md).

## 1. Informasi pengujian

| Item | Nilai |
|---|---|
| Objek uji | Model deteksi dan klasifikasi satwa liar SIMAKSI |
| Kode service | `scripts/detection_api/api.py` |
| Artefak | `scripts/detection_api/models/best_model.pth` |
| Detektor | MegaDetector V6 `MDV6-yolov9-e` |
| Classifier | ResNet-50, 14 kelas |
| Metode | Black box testing |
| Teknik | Equivalence partitioning, boundary value analysis, decision table, metrik klasifikasi, audit split, end-to-end |
| Framework | pytest 9.2.0 |
| Python | 3.14.7 |
| Jumlah test baru | 57 test, yaitu 53 test blackbox dan 4 test end-to-end |
| Hasil | 57 lulus, 0 gagal |
| Total suite proyek | 130 lulus, 0 gagal |
| Evaluasi test set | 2.347 citra, accuracy 0,8700 |
| Evaluasi validation | 2.326 citra, accuracy 0,8581 |
| Audit split | 76,98 persen test berbagi location dan tanggal dengan train |
| Duplikat byte-identik | 41 kelompok, 89 file; 18 test identik dengan train, 10 berlabel berbeda |
| Tanggal | 27 November 2026 |

## 2. Ruang lingkup

Black box testing memandang model dan service sebagai kotak hitam. Pengujian tidak membaca struktur internal model, tetapi mengamati hubungan input dan output pada lima level:

1. Kontrak API `/predict`, yaitu validasi input, status HTTP, skema response, dan efek samping.
2. Perilaku classifier pada 14 citra spesies, yaitu label, probabilitas, confidence, dan akurasi.
3. End-to-end MegaDetector dan ResNet-50 pada tiga citra, yaitu jumlah deteksi, bbox, dan spesies.
4. Evaluasi pada test set WCS, yaitu 2.347 citra camera trap dari 14 kelas.
5. Audit independensi split, yaitu tumpang tindih site, location, location+date, dan duplikat byte-identik antara train dan test.

Di luar ruang lingkup:

1. Penelusuran alasan internal model salah klasifikasi.
2. Pengukuran performa GPU dan throughput produksi.
3. Generalisasi ke site atau lokasi baru, karena split dataset bersifat acak per gambar dan belum ada test set site-independent.
4. Service GEE, clustering, dan controller Laravel.

## 3. Strategi pengujian

### 3.1 Equivalence partitioning

| Kelas input | Contoh | Hasil yang diharapkan |
|---|---|---|
| Gambar PNG valid | `foto.png` | 200 |
| Gambar JPEG valid | `foto.jpg` | 200 |
| Gambar RGBA | PNG transparan | 200, dikonversi ke RGB |
| Gambar besar | 3000 x 2000 | 200 |
| File bukan gambar | `catatan.txt`, `dokumen.pdf` | 400 |
| File kosong | 0 byte | 400 |
| File rusak | header PNG tidak valid | 400 |
| Field file tidak dikirim | body kosong | 422 |
| Pipeline gagal | exception saat inference | 500 |
| Tidak ada deteksi | output pipeline kosong | 200, `num_detections` 0 |
| Banyak deteksi | lima deteksi | 200, `num_detections` 5 |

### 3.2 Boundary value analysis

| Batas | Nilai uji | Hasil |
|---|---|---|
| Ukuran file | 0 byte dan gambar valid | 400 dan 200 |
| Dimensi gambar | 64 x 64 dan 3000 x 2000 | 200 dan 200 |
| Jumlah deteksi | 0, 1, 2, 5 | `num_detections` sesuai |
| Classification threshold | 32,24%, 37,09%, 39,53%, 52,95% | di bawah 50% menjadi unknown, di atas 50% menjadi kelas |
| Detection threshold | 36,23% sampai 96,51% | seluruhnya di atas 10% sehingga lolos |
| Confidence response | 0% sampai 100% | tidak ada nilai di luar rentang |

### 3.3 Decision table API

| Content type gambar | File terbaca | Pipeline | Status | Detections |
|---|---|---|---|---|
| Ya | Ya | Sukses | 200 | sesuai output |
| Ya | Tidak | Tidak dipanggil | 400 | tidak ada |
| Tidak | Tidak relevan | Tidak dipanggil | 400 | tidak ada |
| Ya | Ya | Exception | 500 | tidak ada |

### 3.4 Evaluasi metrik

Metrik pada bagian ini dihitung dari 14 citra foto stok, satu citra per kelas:

1. Top-1 accuracy, yaitu jumlah prediksi benar dibagi 14.
2. Unknown rate, yaitu jumlah output `tidak_teridentifikasi` dibagi 14.
3. Mean confidence, yaitu rata-rata probabilitas maksimum.
4. Mean confidence prediksi dikenal, yaitu rata-rata tanpa kelas unknown.
5. High-confidence error, yaitu prediksi salah dengan confidence minimal 90%.

Ambang regresi yang dipakai:

1. Accuracy minimal 0,30.
2. Unknown rate maksimal 0,50.

Ambang ini adalah penjaga regresi agar checkpoint yang rusak atau tertukar terdeteksi. Ambang ini bukan target akurasi produksi.

Untuk test set WCS, ambang regresi di `test_blackbox_dataset.py` adalah accuracy minimal 0,85, macro F1 minimal 0,80, top-3 accuracy minimal 0,95, selective accuracy minimal 0,90, dan ECE maksimal 0,05. Ambang ini juga bukan target produksi, melainkan batas bawah untuk mendeteksi regresi checkpoint.

Evaluasi pada test set WCS memakai classification report terpisah dan dibahas pada 6.4. Metrik tersebut tidak digabung dengan metrik foto stok karena tujuannya berbeda.

### 3.5 End-to-end

Pipeline asli dijalankan pada tiga citra melalui subprocess terpisah. Pemisahan ini mencegah stub unit test bocor dan mencegah model 234 MB dimuat di proses pytest. Yang diperiksa hanya output akhir: jumlah deteksi, bbox, detection confidence, label spesies, dan classification confidence.

## 4. Data uji foto stok

| Aspek | Nilai |
|---|---|
| Lokasi | `public/images/species/` |
| Jumlah citra | 14 |
| Cakupan kelas | 14 dari 14 kelas model |
| Format | 11 JPEG dan 3 PNG |
| Sumber | Foto stok, bukan camera trap |
| Ukuran | 204 KB sampai 4,1 MB |

Foto stok dipakai sebagai smoke test out-of-distribution, bukan test set berlabel. Satu citra per kelas tidak cukup untuk mengukur precision dan recall.

Pemetaan kelas ke citra:

| Kelas model | Citra |
|---|---|
| `argusianus_argus` | `kuau-raja.jpg` |
| `capricornis_sumatraensis` | `kambing-hutan-sumatra.jpg` |
| `elephas_maximus` | `gajah-sumatra.png` |
| `helarctos_malayanus` | `beruang-madu.jpg` |
| `hystrix_brachyura` | `landak-raya.jpg` |
| `macaca_fascicularis` | `monyet-ekor-panjang.jpg` |
| `macaca_nemestrina` | `beruk.jpg` |
| `martes_flavigula` | `musang-leher-kuning.jpg` |
| `muntiacus_muntjak` | `kijang-muntjak.jpg` |
| `paguma_larvata` | `musang-akar.jpg` |
| `panthera_tigris` | `harimau-sumatra.png` |
| `rusa_unicolor` | `rusa-sambar.jpg` |
| `sus_scrofa` | `babi-hutan.jpg` |
| `tapirus_indicus` | `tapir-asia.png` |

## 5. Hasil kontrak API

File: `tests/python/test_blackbox_api_contract.py`, 17 test.

| ID | Skenario | Hasil diharapkan | Status |
|---|---|---|---|
| B01 | Upload PNG valid | 200, nama file dipertahankan | Lulus |
| B02 | Upload JPEG valid | 200 | Lulus |
| B03 | Upload `text/plain` | 400, pipeline tidak dipanggil | Lulus |
| B04 | Upload `application/pdf` | 400, pipeline tidak dipanggil | Lulus |
| B05 | Upload file kosong | 400 | Lulus |
| B06 | Upload PNG rusak | 400 | Lulus |
| B07 | Upload PNG RGBA | 200 | Lulus |
| B08 | Upload gambar 3000 x 2000 | 200 | Lulus |
| B09 | Pipeline mengembalikan nol deteksi | 200, list kosong | Lulus |
| B10 | Pipeline mengembalikan dua deteksi | 200, dua deteksi | Lulus |
| B11 | Skema response | kunci dan tipe data sesuai | Lulus |
| B12 | Konsistensi `num_detections` | sama dengan panjang list | Lulus |
| B13 | Nama file | dipertahankan pada response | Lulus |
| B14 | Field file tidak dikirim | 422 | Lulus |
| B15 | Pipeline melempar exception | 500 | Lulus |
| B16 | Cleanup setelah sukses | tidak ada temp file tersisa | Lulus |
| B17 | Cleanup setelah gagal | tidak ada temp file tersisa | Lulus |

## 6. Hasil perilaku classifier

File: `tests/python/test_blackbox_model.py`, 22 test. Evaluasi test set WCS pada 6.4 berasal dari `tests/python/helpers/evaluate_dataset_split.py`, bukan dari test suite ini.

### 6.1 Hasil per citra

| Citra | Kelas sebenarnya | Prediksi mentah | Keputusan threshold | Confidence | Status |
|---|---|---|---|---|---|
| `kuau-raja.jpg` | `argusianus_argus` | `argusianus_argus` | `argusianus_argus` | 100,00% | Benar |
| `kambing-hutan-sumatra.jpg` | `capricornis_sumatraensis` | `capricornis_sumatraensis` | `capricornis_sumatraensis` | 99,45% | Benar |
| `gajah-sumatra.png` | `elephas_maximus` | `capricornis_sumatraensis` | `capricornis_sumatraensis` | 96,44% | Salah |
| `beruang-madu.jpg` | `helarctos_malayanus` | `capricornis_sumatraensis` | `capricornis_sumatraensis` | 99,73% | Salah |
| `landak-raya.jpg` | `hystrix_brachyura` | `hystrix_brachyura` | `hystrix_brachyura` | 99,98% | Benar |
| `monyet-ekor-panjang.jpg` | `macaca_fascicularis` | `rusa_unicolor` | `rusa_unicolor` | 99,47% | Salah |
| `beruk.jpg` | `macaca_nemestrina` | `macaca_nemestrina` | `macaca_nemestrina` | 99,96% | Benar |
| `musang-leher-kuning.jpg` | `martes_flavigula` | `helarctos_malayanus` | `tidak_teridentifikasi` | 37,09% | Unknown |
| `kijang-muntjak.jpg` | `muntiacus_muntjak` | `panthera_tigris` | `panthera_tigris` | 73,20% | Salah |
| `musang-akar.jpg` | `paguma_larvata` | `muntiacus_muntjak` | `tidak_teridentifikasi` | 32,24% | Unknown |
| `harimau-sumatra.png` | `panthera_tigris` | `panthera_tigris` | `panthera_tigris` | 99,97% | Benar |
| `rusa-sambar.jpg` | `rusa_unicolor` | `martes_flavigula` | `tidak_teridentifikasi` | 39,53% | Unknown |
| `babi-hutan.jpg` | `sus_scrofa` | `capricornis_sumatraensis` | `capricornis_sumatraensis` | 99,85% | Salah |
| `tapir-asia.png` | `tapirus_indicus` | `sus_scrofa` | `sus_scrofa` | 52,95% | Salah |

### 6.2 Metrik foto stok

| Metrik | Nilai |
|---|---|
| Top-1 accuracy | 5 dari 14, yaitu 35,71 persen |
| Unknown rate | 3 dari 14, yaitu 21,43 persen |
| Mean confidence semua prediksi | 80,70% |
| Mean confidence prediksi dikenal | 92,82% |
| Prediksi benar | 5 |
| Prediksi salah | 6 |
| Prediksi unknown | 3 |
| High-confidence error, confidence minimal 90% | 4 |

Prediksi benar berasal dari kuau raja, kambing hutan, landak raya, beruk, dan harimau Sumatra. Tiga citra dengan confidence di bawah 50% berhasil difilter menjadi unknown. Namun empat kesalahan tetap terjadi dengan confidence di atas 90%.

#### 6.2.1 Analisis empat high-confidence error

Classifier diuji langsung pada empat foto utuh dengan checkpoint dan transformasi yang sama, tanpa MegaDetector, karena pipeline juga mengklasifikasi foto utuh. Tiga probabilitas teratas menunjukkan bahwa model tidak sedang ragu antara kelas benar dan kelas salah; hampir seluruh massa probabilitas jatuh ke satu kelas yang salah.

| Citra | Prediksi teratas | Confidence | Prediksi kedua | Prediksi ketiga | Kelas benar |
|---|---|---:|---|---|---|
| Gajah Sumatra | `capricornis_sumatraensis` | 96,44% | `sus_scrofa` 3,28% | `tapirus_indicus` 0,14% | Tidak masuk tiga teratas |
| Beruang madu | `capricornis_sumatraensis` | 99,73% | `helarctos_malayanus` 0,26% | `tapirus_indicus` 0,01% | Peringkat kedua |
| Monyet ekor panjang | `rusa_unicolor` | 99,47% | `muntiacus_muntjak` 0,21% | `capricornis_sumatraensis` 0,09% | Tidak masuk tiga teratas |
| Babi hutan | `capricornis_sumatraensis` | 99,85% | `hystrix_brachyura` 0,13% | `helarctos_malayanus` 0,01% | Tidak masuk tiga teratas |

Faktor yang paling mungkin:

- **Domain shift.** Foto stok memakai pencahayaan, kedalaman bidang, latar, dan komposisi yang berbeda dari camera trap. Model tidak dilatih pada distribusi tersebut.
- **Klasifikasi foto utuh.** `api.py` mengklasifikasi seluruh foto, bukan crop bounding box. Latar dan proporsi tubuh hewan ikut menjadi fitur.
- **Softmax tanpa kelas OOD.** Model wajib memilih satu dari 14 kelas. Tidak ada kelas "bukan 14 spesies" dan tidak ada detektor OOD; threshold 50% hanya menolak probabilitas rendah.
- **Kemiripan visual dangkal.** Gajah, beruang, monyet, dan babi hutan pada foto stok memiliki siluet, warna bulu, atau latar yang mirip dengan kelas kambing hutan atau rusa sambar. Model tampaknya memakai bentuk tubuh dan latar, bukan ciri diagnostik seperti belalai, moncong, atau wajah primata.

Pada test set WCS, precision kambing hutan 88,76% dan recall 87,78%, sehingga kelas ini tidak selalu menjadi tebakan default. Yang berubah adalah domain input, bukan ambang keputusan. Karena itu, hasil foto stok tidak boleh dipakai untuk mengukur akurasi lapangan, dan confidence tinggi pada foto OOD tidak boleh dipakai sebagai dasar auto-accept.

### 6.3 Hasil test properti

| Test | Yang diperiksa | Status |
|---|---|---|
| Distribusi probabilitas | 14 nilai, finite, non-negatif, berjumlah 1 | Lulus |
| Determinisme | dua prediksi citra sama menghasilkan label dan confidence sama | Lulus |
| Baseline accuracy | minimal 0,30 | Lulus |
| Batas unknown rate | maksimal 0,50 | Lulus |
| Label valid | selalu kelas model atau `tidak_teridentifikasi` | Lulus |
| Threshold produksi | confidence di bawah 50% menjadi unknown | Lulus |
| Mean confidence | di atas 50% | Lulus |
| Prediksi stabil | lima kasus benar tidak berubah | Lulus |

### 6.4 Evaluasi pada test set WCS

Evaluasi ini memakai split `test` dari dataset camera trap WCS Indonesia. Dataset memiliki folder `train`, `val`, dan `test`; 2.347 citra berasal dari folder `test`, sehingga angka 0,8700 adalah test accuracy, bukan training accuracy. Berbeda dari 14 foto stok, dataset ini berasal dari distribusi yang sama dengan data latih dan terdiri atas 14 kelas.

#### 6.4.1 Dataset dan split

| Aspek | Nilai |
|---|---|
| Sumber | WCS camera traps Indonesia, LILA BC |
| Train | 10.870 citra |
| Validation | 2.326 citra |
| Test | 2.347 citra |
| Baris CSV | train 10.911, validation 2.333, test 2.354 |
| Citra gagal diunduh | 41 train, 7 validation, 7 test |
| Kelas | 14 |
| Split | acak per gambar, stratified per spesies, 70/15/15, seed 42 |
| Skrip split | `select_and_split.py` |

Split dibuat dengan `random.shuffle` per spesies, bukan per site atau sequence. Karena itu, citra dari kamera yang sama dapat muncul di train dan test.

#### 6.4.2 Audit independensi split

| Metrik | Nilai |
|---|---:|
| Site code di test | 5 |
| Site code yang juga ada di train | 5 |
| Site code khusus test | 0 |
| Location di test | 554 |
| Location yang juga ada di train | 534 |
| Location khusus test | 20 |
| Citra test dari location khusus test | 22 dari 2.354, yaitu 0,93 persen |
| Citra test yang berbagi location dan tanggal dengan train | 1.812 dari 2.354, yaitu 76,98 persen |
| `file_name` duplikat antar-split | 0 |
| Kelompok duplikat byte-identik lintas split | 41 kelompok, 89 file |
| Citra test yang identik dengan citra train | 18 |
| Citra test identik yang labelnya berbeda dari train | 10 |
| Kelompok duplikat dengan label berbeda lintas split | 25 kelompok, 54 file |

Implikasi: test set bukan test set site-independent. Mayoritas citra test berasal dari kamera dan hari yang sama dengan data latih. Angka 0,8700 mengukur kemampuan model pada citra baru dari kamera yang sudah dikenal, bukan kemampuan pada lokasi baru. Hanya 22 citra test berasal dari lokasi yang tidak ada di train, terlalu kecil untuk estimasi terpisah.

Duplikat byte-identik tidak menaikkan accuracy. Dari 18 citra test yang identik dengan train, 9 benar, sehingga accuracy subset duplikat 0,5000. Citra nonduplikat mencapai 2.033 dari 2.329, yaitu 0,8729. Jadi skor keseluruhan 0,8700 bukan akibat kebocoran duplikat. Namun duplikat tetap menunjukkan bahwa split belum bersih dan sebagian label tidak konsisten. Contohnya, satu gambar yang sama diberi label `macaca_fascicularis` di train dan `macaca_nemestrina` di test.

#### 6.4.3 Protokol evaluasi

| Aspek | Nilai |
|---|---|
| Checkpoint | `scripts/detection_api/models/best_model.pth` |
| SHA-256 | `74c596876a726e8fdbcab17c62f975cef56d4e0947ee20bed549e4a9eb0befdf` |
| Arsitektur | ResNet-50, 14 kelas |
| Preprocessing | Resize 256, CenterCrop 224, normalisasi ImageNet |
| Mode | `model.eval()`, `torch.inference_mode()`, tanpa augmentasi |
| Threshold | 0,5 |
| Device | CPU, PyTorch 2.14.0+cpu, Python 3.14.7 |
| Bootstrap | 1.000 resample untuk confidence interval macro F1 |

#### 6.4.4 Metrik keseluruhan

| Metrik | Test | Validation |
|---|---:|---:|
| Accuracy | 0,8700 | 0,8581 |
| 95% CI accuracy | 0,8558–0,8830 | 0,8434–0,8717 |
| Macro precision | 0,7988 | 0,7928 |
| Macro recall | 0,8778 | 0,8835 |
| Macro F1 | 0,8316 | 0,8297 |
| 95% CI macro F1 | 0,8093–0,8506 | — |
| Weighted precision | 0,8879 | 0,8776 |
| Weighted recall | 0,8700 | 0,8581 |
| Weighted F1 | 0,8733 | 0,8609 |
| Top-3 accuracy | 0,9634 | 0,9570 |
| Mean confidence | 88,49% | 87,91% |
| Unknown rate pada threshold 50% | 9,03 persen | 9,33 persen |
| Coverage | 90,97 persen | 90,67 persen |
| Accuracy at threshold, unknown dihitung salah | 0,8317 | 0,8242 |
| Selective accuracy | 0,9143 | 0,9090 |
| High-confidence error, confidence minimal 90% | 51 | 38 |
| Expected calibration error, 10 bin | 0,0242 | 0,0276 |
| Brier multiclass | 0,1877 | 0,1947 |

Accuracy validation 0,8581 sama persis dengan metadata `val_acc` pada checkpoint, yaitu 0,8581255374. Ini menunjukkan evaluasi mereproduksi pipeline training. Accuracy test 0,8700 lebih tinggi 0,0119 dari validation, sehingga tidak ada indikasi overfitting antara validation dan test. Training accuracy tidak tersedia di checkpoint, jadi klaim overfitting secara menyeluruh tidak dapat dibuat. Karena split tidak independen secara lokasi, kedua angka tetap optimistis untuk lokasi baru.

#### 6.4.5 Metrik per kelas

| Kelas | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `argusianus_argus` | 0,9568 | 0,9459 | 0,9513 | 351 |
| `capricornis_sumatraensis` | 0,8876 | 0,8778 | 0,8827 | 90 |
| `elephas_maximus` | 0,7885 | 0,8542 | 0,8200 | 48 |
| `helarctos_malayanus` | 0,7356 | 0,8101 | 0,7711 | 79 |
| `hystrix_brachyura` | 0,9450 | 0,9497 | 0,9474 | 199 |
| `macaca_fascicularis` | 0,7143 | 0,9545 | 0,8171 | 110 |
| `macaca_nemestrina` | 0,9526 | 0,7743 | 0,8543 | 545 |
| `martes_flavigula` | 0,6207 | 0,8000 | 0,6990 | 45 |
| `muntiacus_muntjak` | 0,9714 | 0,8664 | 0,9159 | 509 |
| `paguma_larvata` | 0,6383 | 0,8333 | 0,7229 | 36 |
| `panthera_tigris` | 0,8571 | 0,9333 | 0,8936 | 45 |
| `rusa_unicolor` | 0,6627 | 0,8730 | 0,7534 | 63 |
| `sus_scrofa` | 0,6975 | 0,9071 | 0,7886 | 183 |
| `tapirus_indicus` | 0,7547 | 0,9091 | 0,8247 | 44 |

Kelas dengan support kecil memiliki confidence interval lebar. Contohnya, recall `paguma_larvata` 0,8333 dengan 95% CI 0,6811–0,9213, dan `martes_flavigula` 0,8000 dengan 95% CI 0,6618–0,8910. Angka per kelas langka tidak boleh dibaca sebagai presisi tinggi.

#### 6.4.6 Confusion matrix dan pola kesalahan

![Confusion matrix test set](assets/dataset-eval/confusion_matrix.png)

| Jumlah | Sebenarnya | Diprediksi |
|---:|---|---|
| 42 | `macaca_nemestrina` | `sus_scrofa` |
| 41 | `macaca_nemestrina` | `macaca_fascicularis` |
| 17 | `muntiacus_muntjak` | `sus_scrofa` |
| 13 | `muntiacus_muntjak` | `rusa_unicolor` |
| 9 | `sus_scrofa` | `macaca_nemestrina` |
| 9 | `muntiacus_muntjak` | `martes_flavigula` |
| 9 | `macaca_nemestrina` | `argusianus_argus` |
| 8 | `argusianus_argus` | `sus_scrofa` |

Angka pada tabel adalah `raw_label` sebelum threshold. Setelah threshold 50%, sebagian berubah menjadi unknown; misalnya `macaca_nemestrina` → `sus_scrofa` turun dari 42 menjadi 24 prediksi final.

Pola utama:

1. `macaca_nemestrina` memiliki precision 0,9526 tetapi recall 0,7743. Model jarang salah ketika memprediksi beruk, tetapi sering melewatkan beruk. Sebanyak 42 citra beruk diprediksi sebagai babi hutan dan 41 sebagai monyet ekor panjang.
2. `muntiacus_muntjak` memiliki recall 0,8664. Kesalahan terbanyak adalah 17 citra diprediksi sebagai babi hutan, 13 sebagai rusa, dan 9 sebagai musang leher kuning.
3. `macaca_fascicularis` memiliki precision 0,7143 tetapi recall 0,9545. Model cenderung over-predict monyet ekor panjang.
4. `rusa_unicolor`, `sus_scrofa`, `martes_flavigula`, dan `paguma_larvata` juga menunjukkan precision rendah dengan recall tinggi, yaitu pola over-prediction.
5. Kelas paling stabil adalah `argusianus_argus` dengan F1 0,9513, `hystrix_brachyura` 0,9474, `muntiacus_muntjak` 0,9159, dan `panthera_tigris` 0,8936.

#### 6.4.7 Threshold dan kalibrasi

| Metrik | Nilai |
|---|---:|
| Unknown rate pada threshold 50% | 9,03 persen, yaitu 212 citra |
| Coverage | 90,97 persen, yaitu 2.135 citra |
| Selective accuracy | 0,9143 |
| Accuracy at threshold, unknown dihitung salah | 0,8317 |
| Expected calibration error, 10 bin | 0,0242 |
| Brier multiclass | 0,1877 |
| High-confidence error, confidence minimal 90% | 51, yaitu 2,17 persen |

Selective accuracy dihitung dari citra yang tidak menjadi unknown, sedangkan accuracy at threshold menghitung unknown sebagai prediksi salah.

Kalibrasi pada test set tergolong baik: mean confidence 88,49% berdekatan dengan accuracy 87,00%, dan ECE 0,0242. ECE mengukur selisih rata-rata antara confidence dan akurasi per bin, sedangkan Brier multiclass mengukur mean squared error antara vektor probabilitas dan label one-hot. Semakin kecil nilainya, semakin baik. Meskipun begitu, masih ada 51 kesalahan dengan confidence minimal 90%. Contohnya:

| Confidence | Sebenarnya | Diprediksi |
|---:|---|---|
| 99,95% | `muntiacus_muntjak` | `helarctos_malayanus` |
| 99,94% | `muntiacus_muntjak` | `rusa_unicolor` |
| 99,64% | `macaca_nemestrina` | `macaca_fascicularis` |
| 99,22% | `tapirus_indicus` | `rusa_unicolor` |
| 99,13% | `helarctos_malayanus` | `tapirus_indicus` |

Confidence tidak boleh dipakai sebagai satu-satunya dasar auto-accept. Pada foto stok OOD, kesalahan berkeyakinan tinggi jauh lebih sering terjadi.

#### 6.4.8 Artefak evaluasi

- [metrics.json](assets/dataset-eval/metrics.json)
- [classification_report.csv](assets/dataset-eval/classification_report.csv)
- [confusion_matrix.csv](assets/dataset-eval/confusion_matrix.csv)
- [predictions.csv](assets/dataset-eval/predictions.csv)
- [confidence_histogram.png](assets/dataset-eval/confidence_histogram.png)
- [split_audit.json](assets/dataset-eval/split_audit.json)
- [Metrik validation](assets/dataset-eval/val/metrics.json)

#### 6.4.9 Klaim yang didukung dan tidak didukung

| Klaim | Status | Dasar |
|---|---|---|
| Model mencapai accuracy 0,8700 pada test split WCS | Didukung | 2.347 citra; 95% CI 0,8558–0,8830 |
| Model generalisasi ke lokasi kamera baru | Tidak didukung | 76,98 persen test berbagi location dan tanggal dengan train; hanya 22 citra dari lokasi baru; 18 citra test identik dengan train |
| Model mencapai 35,71 persen pada foto web | Didukung hanya sebagai smoke test OOD | 14 citra, satu per kelas |
| Kontrak API `/predict` sesuai | Didukung | 17 test kontrak |
| Confidence terkalibrasi pada test split | Didukung | ECE 0,0242 |
| Confidence terkalibrasi pada OOD | Tidak didukung | 4 dari 14 foto stok salah dengan confidence minimal 90% |
| Performa detektor terukur | Tidak didukung | End-to-end hanya tiga citra, tanpa ground truth bbox |
| Model siap produksi tanpa batas upload | Tidak didukung | Tidak ada batas ukuran; gambar 3000 x 2000 diterima |

#### 6.4.10 Eksplorasi 22 citra dari lokasi baru

Sebagai gambaran awal, 22 citra test dari 20 location yang tidak ada di train dievaluasi terpisah. Subset ini mencakup 9 dari 14 kelas, dengan beberapa kelas hanya diwakili satu citra.

| Metrik | Nilai |
|---|---:|
| Jumlah citra | 22 |
| Kelas yang muncul | 9 |
| Benar | 18 |
| Accuracy | 0,8182 |
| 95% CI Wilson accuracy | 0,6148–0,9269 |
| Unknown | 2 |
| Selective accuracy | 0,9000 |
| Salah dengan label | 2 |

Dua kesalahan dengan label adalah `tapirus_indicus` diprediksi `rusa_unicolor` dengan confidence 99,22% dan `tapirus_indicus` diprediksi `elephas_maximus` dengan confidence 66,13%.

Penyebab yang paling mungkin:

- Pada citra pertama, kepala tapir gelap dan menunduk sehingga belalai tidak terlihat. Top-3 prediksi adalah `rusa_unicolor`, `macaca_nemestrina`, dan `muntiacus_muntjak`; `tapirus_indicus` tidak masuk top-3. Model kemungkinan memakai siluet tubuh dan latar, bukan ciri khas tapir.
- Pada citra kedua, hanya kepala dan bahu tapir yang terlihat. Belalai tapir mirip belalai gajah, dan top-3 prediksi adalah `elephas_maximus`, `tapirus_indicus`, lalu `rusa_unicolor`. Confidence 66,13% masih di atas threshold 50%, sehingga hasilnya menjadi label gajah, bukan unknown.

Angka 0,8182 tidak boleh dipakai sebagai estimasi generalisasi. Rentang keyakinannya sangat lebar, kelas yang tersedia tidak lengkap, dan sebagian kelas hanya memiliki satu citra. Hasil ini hanya menunjukkan bahwa performa pada 22 citra lokasi baru tidak langsung anjlok, bukan bahwa model sudah teruji di lokasi baru.

## 7. Hasil end-to-end

File: `tests/python/test_blackbox_e2e.py`, 4 test. Pipeline asli dijalankan pada CPU.

| Citra | Jumlah deteksi | Detection confidence | Spesies hasil | Classification confidence | Status |
|---|---:|---|---|---:|---|
| `harimau-sumatra.png` | 1 | 92,17% | `panthera_tigris` | 99,97% | Benar |
| `gajah-sumatra.png` | 1 | 96,51% | `capricornis_sumatraensis` | 96,44% | Salah |
| `beruk.jpg` | 3 | 92,97%, 78,76%, 36,23% | `macaca_nemestrina` | 99,96% | Benar |

Seluruh deteksi memiliki bbox valid, `x1 < x2`, `y1 < y2`, detection confidence minimal 10%, dan spesies yang termasuk daftar kelas atau unknown.

MegaDetector berhasil menemukan hewan pada ketiga citra. Kesalahan pada gajah berasal dari classifier, bukan detektor.

Evaluasi end-to-end pada 2.347 citra test tidak dijalankan penuh karena MegaDetector membutuhkan sekitar 3,5 detik per citra di CPU, atau sekitar 2,3 jam. Tiga citra di atas adalah smoke test pipeline, bukan ukuran performa detektor. Evaluasi performa detektor memerlukan ground truth bbox dan belum dilakukan.

## 8. Temuan

| No | Temuan | Bukti | Dampak |
|---:|---|---|---|
| 1 | Test set mencapai accuracy 0,8700 | 2.347 citra; 95% CI 0,8558–0,8830; macro F1 0,8316 | Metrik internal pada split acak, bukan generalisasi ke lokasi baru |
| 2 | Validation konsisten dengan checkpoint | Validation 0,8581 sama dengan `val_acc` 0,8581255374; test 0,8700; gap 0,0119 | Pipeline evaluasi konsisten; tidak ada gap validation-test, tetapi training accuracy tidak tersedia |
| 3 | Split tidak independen secara lokasi atau sequence | 76,98 persen test berbagi location dan tanggal dengan train; 534 dari 554 lokasi test ada di train; hanya 22 citra dari lokasi baru | Accuracy 0,8700 optimistis untuk lokasi baru; generalization gap belum terukur |
| 4 | Ada duplikat byte-identik dan label bertentangan | 41 kelompok duplikat, 89 file; 18 citra test identik dengan train; 10 di antaranya berlabel berbeda; 25 kelompok label berbeda lintas split | Split belum bersih dan sebagian confusion dapat berasal dari label noise; accuracy keseluruhan tidak naik karena duplikat |
| 5 | Hanya 22 citra berasal dari lokasi baru | 18 dari 22 benar, accuracy 0,8182, 95% CI 0,6148–0,9269; 9 kelas; 2 unknown | Terlalu kecil untuk estimasi generalisasi; hanya gambaran awal |
| 6 | Kesalahan terkonsentrasi pada beruk dan kijang | 42 beruk diprediksi babi, 41 beruk diprediksi monyet ekor panjang, 17 kijang diprediksi babi, 13 kijang diprediksi rusa | Perlu audit label, hard negative, dan data tambahan untuk kelas ini |
| 7 | Kelas minoritas memiliki confidence interval lebar | Support 36 sampai 48; recall `paguma_larvata` 0,833 dengan CI 0,681–0,921; `martes_flavigula` 0,800 dengan CI 0,662–0,891 | Klaim performa per kelas langka harus hati-hati |
| 8 | Kalibrasi baik pada test set | ECE 0,0242; mean confidence 0,8849 berdekatan dengan accuracy 0,8700 | Namun 51 error memiliki confidence minimal 0,9; confidence tidak cukup untuk auto-accept |
| 9 | Threshold 50% menukar coverage dengan akurasi | Unknown rate 9,03 persen; selective accuracy 91,43 persen; accuracy at threshold 83,17 persen | Threshold harus dipilih pada validation, bukan test |
| 10 | Terjadi domain mismatch antara foto stok dan data camera trap | Accuracy 35,71 persen pada 14 foto stok | Metrik OOD, bukan akurasi lapangan |
| 11 | Detektor belum dievaluasi penuh | End-to-end hanya tiga citra | Perlu ground truth bbox untuk mengukur detection precision dan recall |
| 12 | Kontrak API sudah baik | Validasi, skema, status, dan cleanup lulus 17 test | Risiko integrasi rendah |
| 13 | Tidak ada batas ukuran upload | Gambar 3000 x 2000 diterima | Perlu batas ukuran untuk mencegah beban berlebih |
| 14 | Pemuatan model bergantung working directory | Import `api.py` gagal bila dijalankan dari root proyek | Deployment harus menetapkan direktori kerja |
| 15 | Satu label klasifikasi dipakai untuk seluruh gambar | Tiga deteksi beruk semuanya `macaca_nemestrina` | Gambar dengan beberapa spesies berisiko salah label |
| 16 | Tujuh citra test gagal diunduh | CSV test 2.354 baris, citra lokal 2.347 | Dampak kecil, tetapi harus dicatat dalam reproduksi |

## 9. Rekomendasi

1. Ganti split acak per gambar menjadi group split per site, location, atau sequence camera trap. Sisakan seluruh site untuk test agar metrik mengukur lokasi baru.
2. Hapus duplikat byte-identik sebelum split. Saat ini ada 41 kelompok duplikat lintas split; 18 citra test identik dengan train.
3. Audit label yang bertentangan. Prioritas pertama adalah 10 duplikat test-train yang labelnya berbeda, lalu confusion utama: `macaca_nemestrina` ke `sus_scrofa` dan `macaca_fascicularis`, serta `muntiacus_muntjak` ke `sus_scrofa` dan `rusa_unicolor`.
4. Kumpulkan test set independen dengan idealnya minimal 60 citra per kelas. Saat ini kelas langka hanya memiliki support 36 sampai 48, sehingga confidence interval per kelas masih lebar.
5. Laporkan accuracy beserta confidence interval, macro F1, dan recall per kelas. Jangan hanya melaporkan accuracy atau weighted F1.
6. Tambahkan hard negative dan atasi class imbalance dengan class weighting, oversampling, atau focal loss. Evaluasi ulang precision kelas yang over-predicted.
7. Pilih threshold pada validation, bukan test. Pertimbangkan selective prediction dengan target coverage dan selective accuracy yang eksplisit.
8. Uji kalibrasi pada domain baru dan OOD. Kalibrasi baik pada test set tidak otomatis berlaku pada foto lapangan atau spesies di luar 14 kelas.
9. Tambahkan citra kosong atau negatif untuk mengukur false positive rate detektor dan classifier.
10. Tambahkan ground truth bbox dan evaluasi MegaDetector dengan precision dan recall pada IoU 0,5. End-to-end tiga citra belum cukup.
11. Klasifikasi per crop, bukan satu label untuk seluruh gambar, jika satu gambar dapat berisi beberapa spesies.
12. Tambahkan batas ukuran file, `ImageOps.exif_transpose`, dan validasi isi file di luar MIME dari client.
13. Jalankan regression test dataset di CI dengan ambang accuracy minimal 0,85, macro F1 minimal 0,80, selective accuracy minimal 0,90, dan ECE maksimal 0,05.
14. Sediakan jalur review manusia untuk hasil berkeyakinan tinggi yang masih salah. Ada 51 kesalahan dengan confidence minimal 0,9.
15. Jangan memakai 0,8700 sebagai klaim akurasi untuk lokasi baru, atau 35,71 persen sebagai akurasi lapangan. Selalu sebutkan dataset, split, dan domainnya.

## 10. Keterbatasan

1. Split test bersifat acak per gambar, bukan per site, location, atau sequence. Sebanyak 76,98 persen citra test berbagi location dan tanggal dengan train, sehingga metrik bersifat optimistis untuk lokasi baru.
2. Hanya 22 citra test berasal dari lokasi yang tidak ada di train. Jumlah ini terlalu kecil untuk mengestimasi performa pada lokasi baru.
3. Ada 18 citra test yang identik dengan train, dan 10 di antaranya berlabel berbeda. Split belum bersih dan sebagian label tidak konsisten.
4. Tujuh citra test gagal diunduh, yaitu 2.354 baris CSV menjadi 2.347 citra lokal. Proporsinya 0,30 persen.
5. Label bersifat image-level dan single-label. Tidak ada bbox ground truth dan tidak ada citra kosong, sehingga detection precision, recall, dan false positive rate belum terukur.
6. Tidak ada audit label independen. Sebagian confusion, terutama beruk ke babi dan kijang ke rusa, dapat berasal dari label noise atau hewan lain di latar.
7. Foto stok hanya 14 citra OOD, satu per kelas, sehingga precision dan recall per kelas tidak bermakna.
8. End-to-end hanya memakai tiga citra. Evaluasi penuh 2.347 citra tidak dijalankan karena biaya CPU MegaDetector sekitar 2,3 jam.
9. Pengujian dijalankan pada CPU dan bukan pengukuran throughput atau performa GPU.
10. Black box tidak dapat menjelaskan penyebab internal kesalahan klasifikasi.
11. Kondisi `content_type` kosong tidak dapat dipicu melalui TestClient karena httpx selalu mengisi content type.
12. Dataset hanya mencakup 14 kelas. Spesies di luar 14 kelas, termasuk citra tanpa hewan, tidak diukur dalam evaluasi ini.
13. Validitas eksternal ke lokasi, kamera, musim, atau wilayah lain di luar dataset WCS ini belum diketahui.
14. Kalibrasi diukur pada split acak yang berbagi kamera dengan train. Kalibrasi pada domain dan lokasi baru dapat berbeda.

## 11. Cara mereproduksi

```text
# audit independensi split
py -3.14 tests/python/helpers/audit_split.py

# evaluasi validation dan test
py -3.14 tests/python/helpers/evaluate_dataset_split.py --split val --bootstrap 0 --output-dir docs/assets/dataset-eval/val
py -3.14 tests/python/helpers/evaluate_dataset_split.py --split test --bootstrap 1000

# test black box
py -3.14 -m pytest tests/python/test_blackbox_api_contract.py -q
py -3.14 -m pytest tests/python/test_blackbox_model.py -q
py -3.14 -m pytest tests/python/test_blackbox_e2e.py -q
py -3.14 -m pytest tests/python/test_blackbox_dataset.py -q

py -3.14 -m pytest -m blackbox -q
py -3.14 -m pytest -m dataset -q
py -3.14 -m pytest -m e2e -q
py -3.14 -m pytest -q
```

Hasil terakhir:

```text
test_blackbox_api_contract.py: 17 passed
test_blackbox_model.py: 22 passed
test_blackbox_e2e.py: 4 passed
test_blackbox_dataset.py: 14 passed
marker blackbox: 53 passed
marker dataset: 14 passed
marker e2e: 4 passed
seluruh suite: 130 passed
```

Jumlah test baru adalah 57, terdiri atas 53 test blackbox dan 4 test end-to-end.

Metrik test set 2.347 citra dan validation 2.326 citra dihasilkan oleh `tests/python/helpers/evaluate_dataset_split.py`. Artefak metrik, prediksi, confusion matrix, dan audit split disimpan di `docs/assets/dataset-eval/`. Test `test_blackbox_dataset.py` membaca artefak tersebut, sehingga suite tetap cepat dan hasilnya dapat diaudit tanpa menjalankan inference ulang.

Default path pada helper mengarah ke lokasi dataset di mesin ini. Sesuaikan `--dataset-root`, `--split-csv`, `--checkpoint`, dan `--output-dir` bila repositori dipindahkan. Helper evaluasi membutuhkan PyTorch, torchvision, scikit-learn, matplotlib, dan Pillow. Test `test_blackbox_dataset.py` hanya membutuhkan pytest dan artefak JSON/CSV. Jika artefak belum tersedia, 14 test dataset akan skip; jalankan helper evaluasi terlebih dahulu.

## 12. File pengujian dan artefak

```text
tests/python/test_blackbox_api_contract.py
tests/python/test_blackbox_model.py
tests/python/test_blackbox_e2e.py
tests/python/test_blackbox_dataset.py
tests/python/helpers/e2e_inference.py
tests/python/helpers/evaluate_dataset_split.py
tests/python/helpers/audit_split.py

docs/black-box-testing-model.md
docs/black-box-testing-model-manusiawi.md
docs/assets/dataset-eval/metrics.json
docs/assets/dataset-eval/classification_report.csv
docs/assets/dataset-eval/confusion_matrix.csv
docs/assets/dataset-eval/confusion_matrix.png
docs/assets/dataset-eval/predictions.csv
docs/assets/dataset-eval/confidence_histogram.png
docs/assets/dataset-eval/split_audit.json
docs/assets/dataset-eval/val/metrics.json
```
