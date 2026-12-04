# LAMPIRAN C — DOKUMENTASI PENGUJIAN

**SIMAKSI — Sistem Monitoring dan Analisis Konflik Satwa Indonesia**

Dokumen ini mencatat eksekusi pengujian yang benar-benar dijalankan di lingkungan pengembangan. Isinya bukan transkrip percakapan dan bukan tangkapan layar chat. Bukti yang dilampirkan adalah perintah, log terminal, ringkasan hasil, dan artefak yang tersimpan di repositori, sehingga hasilnya dapat diperiksa dan dijalankan ulang.

---

## C.1 Ruang lingkup

Pengujian dibagi menjadi tiga bagian:

1. **White-box terbatas** pada `scripts/detection_api/api.py` dan checkpoint `models/best_model.pth`.
2. **Black-box model** pada kontrak API, perilaku classifier, pipeline end-to-end, dan artefak evaluasi dataset test WCS.
3. **Regression suite** untuk layanan GEE, clustering DBSCAN, klasifikasi habitat, dan utilitas pendukung. Test ini menjaga agar perubahan kode tidak merusak komponen lain, tetapi tidak dipakai untuk mengklaim akurasi model.

Laravel controller, GEE, dan DBSCAN bukan subjek utama klaim performa model. Keterlibatannya di suite ini adalah sebagai regression test, bukan sebagai sumber angka akurasi.

### Bukti yang disertakan

| Jenis bukti | Berkas |
|---|---|
| Log eksekusi | `docs/assets/testing/pytest-*.log` |
| Render output terminal | `docs/assets/testing/pytest-*.png` |
| Ringkasan hasil | `docs/assets/testing/pytest-summary.json` dan `.csv` |
| Metrik dataset | `docs/assets/dataset-eval/metrics.json` |
| Laporan naratif | `docs/black-box-testing-model.md`, `docs/white-box-testing-ml.md` |

---

## C.2 Lingkungan pengujian

| Komponen | Nilai |
|---|---|
| Sistem operasi | Windows |
| CPU | AMD Ryzen 7 7435HS |
| Python | 3.14.7 |
| pytest | 9.2.0 |
| PyTorch | 2.14.0+cpu |
| Ultralytics | 8.4.152 |
| Device | CPU |
| Working directory | `D:\kuliah\semester 5\Capstone\system\SIMAKSI` |
| Checkpoint | `scripts/detection_api/models/best_model.pth` |
| SHA-256 checkpoint | `74c596876a726e8fdbcab17c62f975cef56d4e0947ee20bed549e4a9eb0befdf` |

Catatan teknis: pada satu eksekusi awal, subprocess e2e mengalami `Windows fatal exception: access violation` di dalam Ultralytics ketika YOLO berjalan dengan banyak thread CPU. Helper pengujian kemudian membatasi `torch.set_num_threads(1)`. Pengaturan ini hanya berada di `tests/python/helpers/e2e_inference.py`, bukan di kode produksi. Setelah pembatasan tersebut, suite penuh dan e2e lulus.

---

## C.3 Ringkasan hasil

| Suite | Perintah | Hasil | Log |
|---|---|---:|---|
| Full suite | `py -3.14 -m pytest -q` | **130 passed** | `pytest-full.log` |
| Black-box | `py -3.14 -m pytest -q -m blackbox` | **53 passed** | `pytest-blackbox.log` |
| Dataset | `py -3.14 -m pytest -q -m dataset` | **14 passed** | `pytest-dataset.log` |
| End-to-end | `py -3.14 -m pytest -q -m e2e` | **4 passed** | `pytest-e2e.log` |

Seluruh suite berjalan tanpa kegagalan. Durasi eksekusi: full suite 54,47 detik; black-box 17,32 detik; dataset 6,74 detik; e2e 46,72 detik. Satu warning berasal dari `starlette.testclient` dan tidak menggagalkan test.

Angka black-box 53 terdiri dari 17 test kontrak API, 22 test perilaku classifier, dan 14 test artefak dataset. Empat test e2e dijalankan terpisah karena memuat MegaDetector dan ResNet-50 asli di subprocess.

### Sebaran test per file

| File test | Fokus | Jumlah |
|---|---|---:|
| `test_detection_api.py` | Unit dan white-box `api.py` | 15 |
| `test_model_artifact.py` | Integritas checkpoint dan arsitektur | 9 |
| `test_blackbox_api_contract.py` | Kontrak HTTP `/predict` | 17 |
| `test_blackbox_model.py` | Perilaku classifier pada citra nyata | 22 |
| `test_blackbox_e2e.py` | Pipeline end-to-end | 4 |
| `test_blackbox_dataset.py` | Artefak evaluasi dataset | 14 |
| `test_gee_service.py` | Regression layanan GEE | 32 |
| `test_cluster_conflicts.py` | Regression DBSCAN | 6 |
| `test_classify_habitat.py` | Regression klasifikasi habitat | 11 |
| **Total** | | **130** |

---

## C.4 Log eksekusi

### C.4.1 Full suite

![Output full suite](assets/testing/pytest-full.png)

Log lengkap: [`assets/testing/pytest-full.log`](assets/testing/pytest-full.log)

### C.4.2 Black-box

![Output black-box](assets/testing/pytest-blackbox.png)

Log lengkap: [`assets/testing/pytest-blackbox.log`](assets/testing/pytest-blackbox.log)

### C.4.3 Dataset

![Output dataset](assets/testing/pytest-dataset.png)

Log lengkap: [`assets/testing/pytest-dataset.log`](assets/testing/pytest-dataset.log)

### C.4.4 End-to-end

![Output e2e](assets/testing/pytest-e2e.png)

Log lengkap: [`assets/testing/pytest-e2e.log`](assets/testing/pytest-e2e.log)

<div style="page-break-before: always;"></div>

## C.5 Hasil smoke test end-to-end

Empat test e2e mengirim tiga foto nyata ke pipeline. Hasil yang terlihat dari luar:

| Foto | Jumlah deteksi | Label | Confidence | Catatan |
|---|---:|---|---:|---|
| `harimau-sumatra.png` | 1 | `panthera_tigris` | 0,9997 | Benar |
| `gajah-sumatra.png` | 1 | `capricornis_sumatraensis` | 0,9644 | Salah, confidence tinggi |
| `beruk.jpg` | 3 | `macaca_nemestrina` | 0,9996 | Ketiga deteksi memakai label yang sama |

Smoke test ini membuktikan pipeline berjalan dari input gambar sampai respons JSON. Ia tidak membuktikan akurasi lapangan. Kesalahan gajah dengan confidence 0,9644 justru menunjukkan bahwa confidence tinggi tidak sama dengan kepastian benar.

---

## C.6 Artefak evaluasi dataset

| Artefak | Isi |
|---|---|
| `docs/assets/dataset-eval/metrics.json` | Metrik agregat, interval kepercayaan, calibration, dan metadata checkpoint |
| `docs/assets/dataset-eval/predictions.csv` | Prediksi per gambar pada split test |
| `docs/assets/dataset-eval/confusion_matrix.csv` | Matriks kebingungan 14 kelas |
| `docs/assets/dataset-eval/classification_report.csv` | Precision, recall, dan F1 per kelas |
| `docs/assets/dataset-eval/split_audit.json` | Audit tumpang tindih situs, lokasi, tanggal, dan duplikat |
| `docs/assets/dataset-eval/confusion_matrix.png` | Visualisasi confusion matrix |
| `docs/assets/modul/per-kelas-f1.png` | F1 per kelas |
| `docs/assets/dataset-eval/confidence_histogram.png` | Distribusi confidence |

<p class="keep-next">Metrik utama pada split test 2.347 gambar:</p>

| Metrik | Nilai |
|---|---:|
| Accuracy | 0,8700 |
| 95% CI accuracy | 0,8558–0,8830 |
| Macro F1 | 0,8316 |
| Weighted F1 | 0,8733 |
| Top-3 accuracy | 0,9634 |
| Unknown rate | 9,03% |
| Selective accuracy | 0,9143 |
| ECE 10-bin | 0,0242 |

Angka ini adalah akurasi split test internal, bukan generalisasi ke lokasi baru. Audit split menunjukkan 5 dari 5 kode situs muncul di train dan test, 534 dari 554 lokasi test juga muncul di train, dan hanya 22 gambar test berasal dari lokasi yang tidak muncul di train.

---

## C.7 Cara mereproduksi

Dari root repositori:

```powershell
py -3.14 -m pytest -q
py -3.14 -m pytest -q -m blackbox
py -3.14 -m pytest -q -m dataset
py -3.14 -m pytest -q -m e2e
```

Untuk e2e, helper sudah membatasi thread CPU. Jika lingkungan lain mengalami crash serupa, jalankan juga:

```powershell
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
```

Jangan mengubah kode produksi untuk membuat test lulus. Perbaikan lingkungan atau helper test harus dicatat terpisah, seperti pada C.2.

---

## C.8 Batas tafsir

1. **Lulus test bukan bukti akurasi.** Test kontrak memeriksa bentuk input/output, bukan kebenaran spesies.
2. **E2E hanya tiga foto.** Hasilnya smoke test, bukan evaluasi statistik.
3. **Detektor belum diukur dengan ground truth bounding box.** Precision, recall, dan false positive rate MegaDetector belum dapat dihitung.
4. **Tidak ada evaluasi penuh 2.347 gambar melalui MegaDetector.** Evaluasi dataset memakai classifier pada gambar test; biaya CPU untuk pipeline penuh sekitar 2,3 jam.
5. **Split tidak bersih secara spasial.** Hanya 22 gambar test yang berasal dari lokasi tak terlihat, sehingga klaim generalisasi harus hati-hati.
6. **Foto stok bukan data lapangan.** Empat belas foto stok hanya uji asap di luar domain; 5 benar (35,71%) dan tidak boleh disebut akurasi lapangan.

---

## C.9 Pernyataan

Dokumentasi ini disusun dari eksekusi nyata pada 3 Desember 2026. Log, gambar output, dan artefak metrik disertakan agar pembaca dapat memeriksa ulang. Tidak ada tangkapan layar percakapan di dalam lampiran ini. Jika kode, checkpoint, atau dataset berubah, hasil dan klaim pada dokumen ini harus diperbarui bersama.

**Tim Capstone Project SIMAKSI**  
3 Desember 2026
