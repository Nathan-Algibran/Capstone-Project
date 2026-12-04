# Laporan White Box Testing Model Deteksi dan Klasifikasi

## 1. Informasi pengujian

| Item | Nilai |
|---|---|
| Objek uji | Model deteksi dan klasifikasi satwa liar SIMAKSI |
| Kode yang diuji | `scripts/detection_api/api.py` |
| Artefak model | `scripts/detection_api/models/best_model.pth` |
| Arsitektur | MegaDetector V6 `MDV6-yolov9-e` dan ResNet-50 |
| Metode | White box testing statis dan dinamis |
| Bahasa | Python 3.14.7 |
| Framework test | pytest 9.2.0 |
| Coverage tool | coverage 7.17.3 (branch coverage) |
| Complexity tool | radon 6.0.1 |
| Jumlah test | 24 test |
| Hasil | 24 lulus, 0 gagal |
| Branch coverage | 100 persen |
| Tanggal | 14 November 2026 |

## 2. Ruang lingkup

Pengujian mencakup seluruh logika inference pada `scripts/detection_api/api.py`:

1. `classify_crop`, yaitu threshold keyakinan klasifikasi dan pemetaan indeks kelas.
2. `run_pipeline`, yaitu pengambilan hasil MegaDetector, filter kelas, filter confidence, dan pemetaan bounding box.
3. `predict`, yaitu validasi upload, decoding gambar, penyimpanan sementara, dan cleanup.
4. `root`, yaitu metadata service dan daftar kelas.
5. Artefak model, yaitu struktur checkpoint, arsitektur ResNet-50, jumlah kelas, mode evaluasi, preprocessing, dan forward pass.

Di luar ruang lingkup:

1. Pengukuran akurasi model pada dataset berlabel.
2. Kualitas bounding box MegaDetector.
3. Service GEE, clustering DBSCAN, dan script klasifikasi lahan.
4. Controller Laravel dan tampilan Blade.

## 3. Alur inference yang diuji

```text
Upload gambar
     |
     v
predict()
     |
     +-- validasi content type
     +-- Image.open().convert("RGB")
     +-- simpan temp file
     |
     v
run_pipeline()
     |
     +-- MegaDetector.single_image_detection(temp_path)
     +-- jika tidak ada deteksi, return []
     +-- classify_crop(gambar utuh)
     |        |
     |        +-- ResNet-50 forward pass
     |        +-- softmax
     |        +-- confidence < 0.5 -> tidak_teridentifikasi
     |        +-- confidence >= 0.5 -> nama kelas
     |
     +-- loop deteksi
              |
              +-- class_id != 0 -> lewati
              +-- confidence < 0.1 -> lewati
              +-- selain itu -> bbox integer dan confidence 4 desimal
     |
     v
Response JSON
```

Catatan desain: classifier menerima foto utuh, bukan crop bounding box. Semua deteksi dalam satu gambar memperoleh spesies dan confidence klasifikasi yang sama. Perilaku ini diuji secara eksplisit melalui `test_run_pipeline_classifies_once_for_multiple_detections`.

## 4. Metode

### 4.1 Analisis statis

1. Membaca source code dan memetakan node keputusan.
2. Menghitung cyclomatic complexity dengan radon.
3. Menyusun flow graph dan basis path.

### 4.2 Pengujian dinamis

1. Unit test pipeline memakai mock untuk MegaDetector, classifier, dan checkpoint.
2. Test artefak bertanda `integration` memuat checkpoint asli dan menjalankan forward pass.
3. Branch coverage diukur hanya pada `scripts/detection_api`.
4. Kode produksi tidak diubah.

### 4.3 Isolasi

| Dependency | Perlakuan |
|---|---|
| `PytorchWildlife` | Diganti stub sebelum modul diimpor |
| `torch.load` | Dimock pada unit test pipeline |
| `torchvision.models.resnet50` | Dimock pada unit test pipeline |
| Checkpoint asli | Dimuat hanya pada test artefak |
| File gambar | Dibuat dengan Pillow di memori |
| Temp file | Diarahkan ke `tmp_path` pytest |

## 5. Analisis statis

### 5.1 Cyclomatic complexity

| Blok | Baris | V(G) | Grade | Risiko |
|---|---:|---:|---|---|
| `run_pipeline` | 118 | 6 | B | Sedang |
| `predict` | 161 | 4 | A | Rendah |
| `classify_crop` | 103 | 2 | A | Rendah |
| `root` | 156 | 1 | A | Rendah |
| `Detection` | 90 | 1 | A | Rendah |
| `PredictResponse` | 97 | 1 | A | Rendah |

Rata-rata V(G) 2.5 dengan grade A. Tidak ada fungsi pada file ini yang masuk kategori kompleks tinggi.

### 5.2 Titik keputusan

| Fungsi | Keputusan |
|---|---|
| `classify_crop` | `confidence_value < UNKNOWN_CONFIDENCE_THRESHOLD` |
| `run_pipeline` | `detections is None`, `len(detections.xyxy) == 0`, loop deteksi, `class_id != 0`, `det_confidence < 0.1` |
| `predict` | `not file.content_type.startswith("image/")`, exception `Image.open`, `os.path.exists(temp_path)` |
| `root` | tidak ada |

## 6. Flow graph dan basis path

### 6.1 `classify_crop` (V(G) = 2)

Node:

| Node | Aksi |
|---|---|
| A | masuk fungsi |
| B | transform dan forward classifier |
| C | softmax dan ambil confidence |
| D | keputusan `confidence < 0.5` |
| E | return `tidak_teridentifikasi` |
| F | return `class_names[pred_idx]` |

Basis path:

| Path | Rute | Test pemeta |
|---|---|---|
| P1 | A-B-C-D(true)-E | `test_classify_crop_returns_unknown_when_confidence_below_threshold` |
| P2 | A-B-C-D(false)-F | `test_classify_crop_returns_class_when_confidence_above_threshold` dan `test_classify_crop_exact_threshold_is_not_treated_as_unknown` |

Nilai tepat 0.5 dianggap valid karena perbandingan memakai operator kurang dari. Batas ini diuji khusus.

### 6.2 `run_pipeline` (V(G) = 6)

Node:

| Node | Aksi |
|---|---|
| A | masuk fungsi |
| B | `detection_model.single_image_detection(temp_path)` |
| C | `result.get("detections", None)` |
| D | `final_results = []` |
| E | keputusan `detections is None` |
| F | keputusan `len(detections.xyxy) == 0` |
| G | return list kosong |
| H | `classify_crop(pil_image)` |
| I | loop seluruh deteksi |
| J | keputusan `class_id != 0` |
| K | keputusan `det_confidence < 0.1` |
| L | `continue` |
| M | append dict hasil |
| N | return `final_results` |

Basis path:

| Path | Rute | Test pemeta |
|---|---|---|
| P1 | A-B-C-D-E(true)-G | `test_run_pipeline_returns_empty_when_detections_is_none` |
| P2 | A-B-C-D-E(false)-F(true)-G | `test_run_pipeline_returns_empty_when_no_bounding_box` |
| P3 | A-B-C-D-E(false)-F(false)-H-I(0 iterasi)-N | Tidak dapat dicapai karena F(false) menjamin minimal satu iterasi |
| P4 | A-B-C-D-E(false)-F(false)-H-I-J(true)-L-I(exit)-N | `test_run_pipeline_filters_non_animal_and_low_confidence_detections` |
| P5 | A-B-C-D-E(false)-F(false)-H-I-J(false)-K(true)-L-I(exit)-N | `test_run_pipeline_filters_non_animal_and_low_confidence_detections` |
| P6 | A-B-C-D-E(false)-F(false)-H-I-J(false)-K(false)-M-I(exit)-N | `test_run_pipeline_maps_bbox_and_rounds_confidences` dan `test_run_pipeline_classifies_once_for_multiple_detections` |

### 6.3 `predict` (V(G) = 4)

| Path | Rute | Test pemeta |
|---|---|---|
| P1 | content type bukan gambar, return 400 | `test_predict_rejects_non_image_content_type` |
| P2 | content type gambar, `Image.open` gagal, return 400 | `test_predict_rejects_unreadable_image` |
| P3 | gambar valid, pipeline sukses, temp file ada lalu dihapus | `test_predict_returns_detections_and_removes_temp_file` |
| P4 | gambar valid, pipeline sukses, temp file sudah tidak ada | `test_predict_tolerates_temp_file_removed_by_pipeline` |

Path tambahan diuji oleh `test_predict_removes_temp_file_when_pipeline_fails`, yaitu pipeline melempar exception tetapi blok `finally` tetap menghapus temp file dan response menjadi 500.

### 6.4 `root` (V(G) = 1)

Satu path langsung mengembalikan status, pesan, dan daftar kelas. Diuji oleh `test_root_reports_status_and_classes`.

## 7. Matriks test case

### 7.1 Logika pipeline

| ID | Fungsi | Input atau kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| D01 | `classify_crop` | logits kelas kedua dominan | label kelas kedua, confidence tinggi | Lulus |
| D02 | `classify_crop` | tiga kelas seragam | `tidak_teridentifikasi`, confidence 1/3 | Lulus |
| D03 | `classify_crop` | confidence tepat 0.5 | dianggap valid, bukan unknown | Lulus |
| D04 | `run_pipeline` | `detections` None | list kosong, classifier tidak dipanggil | Lulus |
| D05 | `run_pipeline` | `xyxy` kosong | list kosong, classifier tidak dipanggil | Lulus |
| D06 | `run_pipeline` | class id bukan 0 dan confidence rendah | hanya deteksi valid yang lolos | Lulus |
| D07 | `run_pipeline` | bbox desimal, confidence panjang | bbox integer, confidence 4 desimal | Lulus |
| D08 | `run_pipeline` | dua deteksi valid | classifier dipanggil satu kali | Lulus |
| D09 | `predict` | content type `text/plain` | 400, pipeline tidak dipanggil | Lulus |
| D10 | `predict` | byte bukan gambar | 400 | Lulus |
| D11 | `predict` | PNG valid | 200, `num_detections` sesuai, temp file dihapus | Lulus |
| D12 | `predict` | pipeline menghapus temp file | 200, cleanup tidak error | Lulus |
| D13 | `predict` | pipeline melempar exception | 500, temp file tetap dihapus | Lulus |
| D14 | import modul | checkpoint tidak ada | `FileNotFoundError` | Lulus |
| D15 | `root` | GET `/` | status ok dan daftar kelas | Lulus |

### 7.2 Artefak model

| ID | Objek | Kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| M01 | checkpoint | file dimuat | kunci `class_names` dan `model_state_dict` ada | Lulus |
| M02 | checkpoint | daftar kelas | 14 kelas unik, tidak kosong, berformat nama ilmiah | Lulus |
| M03 | checkpoint | metadata latih | `val_acc` berada pada rentang 0 sampai 1 | Lulus |
| M04 | state dict | dimuat ke ResNet-50 | 320 entri, tanpa prefix `module.`, `fc` 2048 ke 14 | Lulus |
| M05 | forward pass | tensor acak 1x3x224x224 | logits 1x14, finite, softmax berjumlah 1 | Lulus |
| M06 | mode model | setelah `eval()` | seluruh modul berada pada mode evaluasi | Lulus |
| M07 | preprocessing | gambar 300x400 | tensor 3x224x224 float32 | Lulus |
| M08 | normalisasi | langkah `Normalize` | mean dan std sesuai standar ImageNet | Lulus |
| M09 | konstanta inference | ukuran input dan threshold | 224, 0.5, 0.1, dan versi MegaDetector sesuai | Lulus |

## 8. Hasil eksekusi

Perintah:

```text
py -3.14 -m pytest tests/python/test_detection_api.py tests/python/test_model_artifact.py -q
```

Hasil:

```text
24 passed, 1 warning in 5.44s
```

Rincian:

| File test | Jumlah |
|---|---:|
| `test_detection_api.py` | 15 |
| `test_model_artifact.py` | 9 |
| Total | 24 |

Warning berasal dari `starlette.testclient` yang memakai alias `anyio.abc.BlockingPortal`. Warning berasal dari dependency, bukan kode proyek.

## 9. Branch coverage

Perintah:

```text
py -3.14 -m coverage run --branch --source=scripts/detection_api -m pytest tests/python/test_detection_api.py tests/python/test_model_artifact.py -q
py -3.14 -m coverage report -m
```

Hasil:

| File | Statement | Miss | Branch | Partial | Coverage |
|---|---:|---:|---:|---:|---:|
| `scripts/detection_api/api.py` | 80 | 0 | 14 | 0 | 100 persen |

Seluruh statement dan seluruh cabang pada file model tercakup.

## 10. Temuan dan rekomendasi

| No | Lokasi | Temuan | Dampak | Rekomendasi |
|---:|---|---|---|---|
| 1 | `api.py` baris 54 sampai 79 | MegaDetector dan checkpoint 90 MB dimuat saat modul diimpor | Setiap import, termasuk test dan CLI, wajib memiliki bobot model | Pindahkan pemuatan ke lifespan FastAPI atau factory saat startup |
| 2 | `api.py` baris 174 | Nama temp file memakai `file.filename` dari client | Nama seperti `../../target` berpotensi menulis di luar direktori kerja | Gunakan `tempfile.NamedTemporaryFile` atau hash nama file |
| 3 | `api.py` baris 162 | Validasi hanya memeriksa prefix `image/` dari header client | MIME dapat dipalsukan dan `content_type` dapat bernilai None | Tambahkan pemeriksaan None, batas ukuran byte, dan `Image.verify()` |
| 4 | `api.py` baris 132 | Classifier menerima foto utuh, bukan crop bounding box | Dua spesies dalam satu gambar memperoleh label yang sama | Dokumentasikan batasan atau latih classifier pada crop |
| 5 | `api.py` baris 138 | Filter memakai `class_id != 0` secara hardcoded | Perubahan indeks kelas MegaDetector dapat membuang semua deteksi tanpa error | Jadikan indeks kelas hewan sebagai konstanta bernama |
| 6 | `api.py` baris 112 | Confidence tepat 0.5 dianggap valid | Perilaku batas perlu disepakati | Dokumentasikan atau ubah menjadi kurang dari sama dengan bila diinginkan |
| 7 | `api.py` baris 168 | Tidak ada penanganan orientasi EXIF | Foto camera trap yang berputar dapat menurunkan akurasi klasifikasi | Terapkan `ImageOps.exif_transpose` sebelum konversi RGB |
| 8 | checkpoint | Urutan `class_names` menentukan arti indeks prediksi | Checkpoint baru dengan urutan berbeda mengubah label tanpa error | Simpan versi pemetaan kelas atau identitas spesies di checkpoint |

## 11. Keterbatasan

1. Akurasi model tidak diukur. Diperlukan dataset uji berlabel dan metrik accuracy, precision, recall, serta F1.
2. Kualitas bounding box MegaDetector tidak dievaluasi.
3. Test artefak memvalidasi struktur dan satu forward pass, bukan performa pada gambar satwa nyata.
4. Bobot MegaDetector tidak diunduh, sehingga inferensi detektor memakai stub pada unit test.
5. Basis path P3 pada `run_pipeline` tidak dapat dicapai secara struktur dan telah ditandai pada bagian 6.2.

## 12. Cara mereproduksi

```text
py -3.14 -m pip install -r tests/python/requirements-test.txt

py -3.14 -m pytest tests/python/test_detection_api.py tests/python/test_model_artifact.py -q

py -3.14 -m pytest tests/python/test_detection_api.py -q
py -3.14 -m pytest tests/python/test_model_artifact.py -q

py -3.14 -m coverage run --branch --source=scripts/detection_api -m pytest tests/python/test_detection_api.py tests/python/test_model_artifact.py -q
py -3.14 -m coverage report -m

py -3.14 -m radon cc scripts/detection_api/api.py -s -a
```

File test yang digunakan:

```text
tests/python/conftest.py
tests/python/test_detection_api.py
tests/python/test_model_artifact.py
```
