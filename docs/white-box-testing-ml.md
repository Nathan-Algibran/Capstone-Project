# Laporan White Box Testing Pipeline ML SIMAKSI

## 1. Informasi pengujian

| Item | Nilai |
|---|---|
| Objek uji | Pipeline ML Python pada folder `scripts/` |
| Metode | White box testing statis dan dinamis |
| Bahasa | Python 3.14.7 |
| Framework test | pytest 9.2.0 |
| Coverage tool | coverage 7.17.3 (branch coverage) |
| Complexity tool | radon 6.0.1 |
| Tanggal eksekusi | 14 November 2026 |
| Lokasi test | `tests/python/` |
| Hasil akhir | 73 test lulus, 0 gagal |

File yang diuji:

| File | Peran |
|---|---|
| `scripts/detection_api/api.py` | FastAPI inference MegaDetector V6 dan classifier ResNet-50 |
| `scripts/gee_service/main.py` | FastAPI service MapBiomas dan Earth Engine |
| `scripts/classify_habitat.py` | Klasifikasi kelas lahan per titik deteksi dan konflik |
| `scripts/cluster_conflicts.py` | Clustering DBSCAN titik konflik |

## 2. Lingkup dan batasan

White box testing di sini menguji alur kendali, percabangan, dan kontrak fungsi pada kode pipeline. Pengujian tidak mengukur akurasi model CNN terhadap dataset berlabel, karena pengukuran akurasi merupakan ranah pengujian performa model, bukan pengujian struktural kode.

Batasan pengujian:

1. Bobot MegaDetector tidak diunduh. Modul `PytorchWildlife` diganti stub.
2. Pada unit test pipeline, checkpoint dimock. Pada test artefak bertanda `integration`, checkpoint asli `models/best_model.pth` dimuat untuk memvalidasi arsitektur dan jumlah kelas.
3. Earth Engine dan service account diganti objek palsu. Tidak ada panggilan jaringan.
4. Database diganti koneksi palsu. Tidak ada data produksi yang dibaca atau diubah.
5. Model CNN tidak dievaluasi nilai numeriknya. Yang diuji adalah pemetaan output model ke response API.

## 3. Metode pengujian

### 3.1 Analisis statis

1. Membaca source code dan memetakan node keputusan.
2. Menghitung cyclomatic complexity dengan radon.
3. Menyusun flow graph dan basis path untuk fungsi dengan kompleksitas menengah dan tinggi.

### 3.2 Pengujian dinamis

1. Setiap fungsi diuji dengan input yang memaksa cabang true dan false.
2. Dependency eksternal diisolasi memakai mock, stub, dan fake connection.
3. Seluruh test dijalankan dengan pytest.
4. Branch coverage diukur dengan coverage.py.
5. Setiap kegagalan awal diperbaiki pada test, bukan pada kode produksi.

### 3.3 Prinsip isolasi

Kode produksi tidak diubah. Modul dimuat dengan `importlib.util.spec_from_file_location` agar nama modul generik seperti `main` dan `api` tidak bertabrakan. Stub dipasang sebelum modul diimpor sehingga tidak ada inisialisasi model atau kredensial saat koleksi test.

Test artefak model ditandai `integration` agar dapat dipisahkan dari unit test pipeline:

```text
py -3.14 -m pytest -m integration
py -3.14 -m pytest -m "not integration"
```

## 4. Hasil analisis statis

### 4.1 Cyclomatic complexity

| File | Fungsi | Baris | V(G) | Grade |
|---|---|---:|---:|---|
| `detection_api/api.py` | `run_pipeline` | 118 | 6 | B |
| `detection_api/api.py` | `predict` | 161 | 4 | A |
| `detection_api/api.py` | `classify_crop` | 103 | 2 | A |
| `detection_api/api.py` | `root` | 156 | 1 | A |
| `gee_service/main.py` | `pixel_class_batch_endpoint` | 294 | 7 | B |
| `gee_service/main.py` | `get_mapbiomas_tile_url` | 137 | 4 | A |
| `gee_service/main.py` | `init_ee` | 81 | 3 | A |
| `gee_service/main.py` | `_get_cached_tile_url` | 117 | 3 | A |
| `gee_service/main.py` | `get_pixel_class` | 187 | 3 | A |
| `gee_service/main.py` | `tile_url_endpoint` | 252 | 3 | A |
| `gee_service/main.py` | `pixel_class_endpoint` | 274 | 3 | A |
| `gee_service/main.py` | `legend_endpoint` | 329 | 2 | A |
| `gee_service/main.py` | `_set_cached_tile_url` | 125 | 1 | A |
| `gee_service/main.py` | `root` | 242 | 1 | A |
| `gee_service/main.py` | `available_years_endpoint` | 344 | 1 | A |
| `classify_habitat.py` | `classify_table` | 50 | 11 | C |
| `classify_habitat.py` | `main` | 124 | 2 | A |
| `classify_habitat.py` | `get_pixel_class` | 39 | 1 | A |
| `cluster_conflicts.py` | `main` | 41 | 9 | B |

Rata-rata cyclomatic complexity seluruh blok adalah 3.29 dengan grade A. Tiga fungsi perlu perhatian:

1. `classify_table` dengan V(G) 11, grade C.
2. `cluster_conflicts.main` dengan V(G) 9, grade B.
3. `pixel_class_batch_endpoint` dengan V(G) 7, grade B.

Fungsi dengan V(G) 1 sampai 4 dinilai rendah risiko dan sudah tercakup oleh kombinasi test cabang.

## 5. Flow graph dan basis path

### 5.1 `run_pipeline` (V(G) = 6)

Node utama:

| Node | Aksi |
|---|---|
| A | masuk fungsi |
| B | `detection_model.single_image_detection(temp_path)` |
| C | `result.get("detections", None)` |
| D | `final_results = []` |
| E | keputusan `detections is None` |
| F | keputusan `len(detections.xyxy) == 0` |
| G | `return final_results` kosong |
| H | `classify_crop(pil_image)` |
| I | loop seluruh deteksi |
| J | keputusan `class_id != 0` |
| K | keputusan `det_confidence < 0.1` |
| L | `continue` |
| M | append dict hasil |
| N | `return final_results` |

Basis path:

| Path | Rute | Test pemeta |
|---|---|---|
| P1 | A-B-C-D-E(true)-G | `test_run_pipeline_returns_empty_when_detections_is_none` |
| P2 | A-B-C-D-E(false)-F(true)-G | `test_run_pipeline_returns_empty_when_no_bounding_box` |
| P3 | A-B-C-D-E(false)-F(false)-H-I(0 iterasi)-N | Secara struktur ada, tetapi tidak dapat dicapai karena F(false) menjamin minimal satu iterasi |
| P4 | A-B-C-D-E(false)-F(false)-H-I-J(true)-L-I(exit)-N | `test_run_pipeline_filters_non_animal_and_low_confidence_detections` |
| P5 | A-B-C-D-E(false)-F(false)-H-I-J(false)-K(true)-L-I(exit)-N | `test_run_pipeline_filters_non_animal_and_low_confidence_detections` |
| P6 | A-B-C-D-E(false)-F(false)-H-I-J(false)-K(false)-M-I(exit)-N | `test_run_pipeline_maps_bbox_and_rounds_confidences` dan `test_run_pipeline_classifies_once_for_multiple_detections` |

Catatan: `classify_crop` dipanggil satu kali sebelum loop, bukan per deteksi. Perilaku ini diuji eksplisit agar tidak terjadi regresi.

### 5.2 `predict` (V(G) = 4)

Basis path:

| Path | Rute | Test pemeta |
|---|---|---|
| P1 | validasi content type gagal, response 400 | `test_predict_rejects_non_image_content_type` |
| P2 | content type lolos, `Image.open` gagal, response 400 | `test_predict_rejects_unreadable_image` |
| P3 | gambar valid, pipeline sukses, temp file masih ada lalu dihapus | `test_predict_returns_detections_and_removes_temp_file` |
| P4 | gambar valid, pipeline sukses, temp file sudah tidak ada | `test_predict_tolerates_temp_file_removed_by_pipeline` |

Path tambahan untuk kegagalan pipeline di dalam blok `try/finally` diuji oleh `test_predict_removes_temp_file_when_pipeline_fails`. Path ini memastikan cleanup tetap berjalan saat inferensi melempar exception.

### 5.3 `classify_table` (V(G) = 11)

Titik keputusan:

| Kode | Keputusan |
|---|---|
| D1 | `table == "conflict_incidents"` |
| D2 | `total == 0` |
| D3 | loop seluruh baris |
| D4 | tahun insiden berada pada rentang 1990 sampai 2024 |
| D5 | tahun insiden lebih besar dari 2024 |
| D6 | `table == "detections"` saat menyusun UPDATE |
| D7 | exception per baris |

Basis path dan pemetaan:

| Path | Skenario | Test pemeta |
|---|---|---|
| B1 | tabel konflik kosong | `test_classify_table_stops_when_conflict_table_has_no_rows` |
| B2 | tabel deteksi kosong | `test_classify_table_stops_when_no_rows` |
| B3 | konflik, tahun dalam rentang | `test_classify_table_selects_year_per_conflict_row` |
| B4 | konflik, tahun di atas 2024 | `test_classify_table_selects_year_per_conflict_row` |
| B5 | konflik, tahun NULL | `test_classify_table_selects_year_per_conflict_row` |
| B6 | konflik, tahun di bawah 1990 | `test_classify_table_uses_fallback_for_year_before_1990` |
| B7 | deteksi, update memakai kolom `tipe` | `test_classify_table_updates_detection_rows` |
| B8 | deteksi, satu baris gagal lalu lanjut | `test_classify_table_continues_after_row_error` |
| B9 | konflik, satu baris gagal lalu lanjut | `test_classify_table_continues_after_conflict_row_error` |
| B10 | beberapa baris sukses, commit per baris | `test_classify_table_selects_year_per_conflict_row` |
| B11 | beberapa baris campuran sukses dan gagal | `test_classify_table_continues_after_row_error` dan `test_classify_table_continues_after_conflict_row_error` |

### 5.4 `pixel_class_batch_endpoint` (V(G) = 7)

| Path | Skenario | Test pemeta |
|---|---|---|
| P1 | jumlah titik lebih dari 50 | `test_pixel_class_batch_rejects_more_than_fifty_points` |
| P2 | pasangan koordinat tidak berisi dua bagian | `test_pixel_class_batch_reports_malformed_pair` |
| P3 | titik valid dan hasil kelas tersedia | `test_pixel_class_batch_returns_all_results` |
| P4 | titik valid tetapi di luar cakupan | `test_pixel_class_batch_uses_fallback_when_point_outside_coverage` |
| P5 | koordinat bukan angka, exception tertangkap | `test_pixel_class_batch_wraps_unexpected_error` |
| P6 | lookup GEE melempar exception | `test_pixel_class_batch_wraps_unexpected_error` |
| P7 | beberapa pasangan diproses berurutan | `test_pixel_class_batch_returns_all_results` |

Catatan: path P5 mengembalikan status 500, bukan 400, karena `float()` yang gagal ditangkap oleh handler generik. Ini dicatat sebagai temuan pada bagian 9.

### 5.5 `cluster_conflicts.main` (V(G) = 9)

| Path | Skenario | Test pemeta |
|---|---|---|
| P1 | tidak ada baris berkoordinat | `test_main_stops_when_no_conflict_rows` |
| P2 | satu baris, satu UPDATE | `test_main_does_not_print_noise_section_when_all_points_clustered` |
| P3 | beberapa baris, beberapa UPDATE | `test_main_clusters_points_and_marks_noise` |
| P4 | satu cluster pada ringkasan | `test_main_does_not_print_noise_section_when_all_points_clustered` |
| P5 | dua cluster pada ringkasan | `test_main_prints_multiple_cluster_summaries` |
| P6 | ada noise, cabang `n_noise > 0` true | `test_main_clusters_points_and_marks_noise` |
| P7 | tanpa noise, cabang `n_noise > 0` false | `test_main_does_not_print_noise_section_when_all_points_clustered` |
| P8 | label -1 hadir saat menghitung `n_clusters` | `test_main_reports_all_points_as_noise` |
| P9 | label -1 tidak hadir saat menghitung `n_clusters` | `test_main_does_not_print_noise_section_when_all_points_clustered` |

### 5.6 `get_mapbiomas_tile_url` (V(G) = 4)

| Path | Skenario | Test pemeta |
|---|---|---|
| P1 | cache masih valid | `test_get_mapbiomas_tile_url_returns_cached_value` |
| P2 | cache kedaluwarsa lalu regenerate | `test_get_mapbiomas_tile_url_regenerates_expired_cache` |
| P3 | band tahun tidak tersedia | `test_get_mapbiomas_tile_url_rejects_unavailable_band` |
| P4 | sukses membangun tile dan menyimpan cache | `test_get_mapbiomas_tile_url_builds_and_caches_tile` |

### 5.7 Fungsi kompleksitas rendah

| Fungsi | V(G) | Cabang yang diuji |
|---|---:|---|
| `classify_crop` | 2 | confidence di atas dan di bawah 0.5, termasuk nilai tepat 0.5 |
| `init_ee` | 3 | sudah init, key hilang, init sukses lalu early return |
| `_get_cached_tile_url` | 3 | entry valid, entry kedaluwarsa, tahun tidak ada |
| `get_pixel_class` | 3 | di luar cakupan, kelas tidak dikenal, kelas dikenal |
| `tile_url_endpoint` | 3 | sukses, HTTPException diteruskan, error generik menjadi 500 |
| `pixel_class_endpoint` | 3 | di luar cakupan, hasil valid, error generik menjadi 500 |
| `legend_endpoint` | 2 | seluruh kelas diurutkan berdasarkan class id |
| `classify_habitat.main` | 2 | service GEE tidak terjangkau, alur sukses dua tabel |
| `_set_cached_tile_url` | 1 | penyimpanan URL dan TTL |
| `api.root` dan `gee.root` | 1 | metadata service |
| `available_years_endpoint` | 1 | daftar tahun 1990 sampai 2024 |

## 6. Matriks test case

### 6.1 Detection API

| ID | Fungsi | Input atau kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| D01 | `classify_crop` | logits kelas B dominan | label kelas B, confidence tinggi | Lulus |
| D02 | `classify_crop` | tiga kelas seragam | `tidak_teridentifikasi` | Lulus |
| D03 | `classify_crop` | confidence tepat 0.5 | bukan `tidak_teridentifikasi` | Lulus |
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

### 6.2 GEE service

| ID | Fungsi | Input atau kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| G01 | `init_ee` | flag sudah true | `Initialize` tidak dipanggil | Lulus |
| G02 | `init_ee` | key file tidak ada | `RuntimeError` | Lulus |
| G03 | `init_ee` | key valid | inisialisasi sekali, panggilan kedua early return | Lulus |
| G04 | cache | entry valid | URL dari cache | Lulus |
| G05 | cache | entry kedaluwarsa atau tidak ada | `None` | Lulus |
| G06 | cache | set URL | TTL 3600 detik | Lulus |
| G07 | `get_mapbiomas_tile_url` | cache valid | tidak memanggil Earth Engine | Lulus |
| G08 | `get_mapbiomas_tile_url` | band tidak ada | HTTP 400 | Lulus |
| G09 | `get_mapbiomas_tile_url` | sukses | remap palette, `getMapId`, cache terisi | Lulus |
| G10 | `get_pixel_class` | nilai piksel None | `None` | Lulus |
| G11 | `get_pixel_class` | class id tidak dikenal | label `Tidak Diketahui` | Lulus |
| G12 | `get_pixel_class` | class id 3 | Formasi Hutan, habitat | Lulus |
| G13 | `tile_url_endpoint` | tahun valid | payload tile lengkap | Lulus |
| G14 | endpoint | tahun 1989 atau 2025 | 422 | Lulus |
| G15 | endpoint | HTTPException | status dan detail diteruskan | Lulus |
| G16 | endpoint | error generik | 500 dengan pesan tile | Lulus |
| G17 | `pixel_class_endpoint` | di luar cakupan | label `Di luar cakupan` | Lulus |
| G18 | `pixel_class_endpoint` | koordinat tidak valid | 422 | Lulus |
| G19 | endpoint batch | 51 titik | 400 | Lulus |
| G20 | endpoint batch | pasangan rusak | entry `error` tanpa menggagalkan request | Lulus |
| G21 | endpoint batch | titik di luar cakupan | fallback `class_id: null` | Lulus |
| G22 | endpoint batch | koordinat bukan angka | 500 dari handler generik | Lulus |
| G23 | `legend_endpoint` | GET | 21 kelas terurut | Lulus |
| G24 | `available_years_endpoint` | GET | 1990 sampai 2024 | Lulus |

### 6.3 Classify habitat

| ID | Fungsi | Input atau kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| C01 | `get_pixel_class` | koordinat dan tahun | GET `/pixel-class` dengan parameter tepat | Lulus |
| C02 | `classify_table` | tabel konflik kosong | berhenti, tanpa update | Lulus |
| C03 | `classify_table` | tabel deteksi kosong | berhenti, tanpa update | Lulus |
| C04 | `classify_table` | deteksi normal | UPDATE dengan `tipe`, commit | Lulus |
| C05 | `classify_table` | konflik tahun 2020, 2026, NULL | tahun 2020, 2024, fallback 2022 | Lulus |
| C06 | `classify_table` | konflik tahun 1980 | fallback ke tahun CLI | Lulus |
| C07 | `classify_table` | deteksi gagal pada baris pertama | baris kedua tetap diproses | Lulus |
| C08 | `classify_table` | konflik gagal pada baris pertama | baris kedua tetap diproses | Lulus |
| C09 | `main` | GEE tidak terjangkau | `SystemExit` kode 1, DB tidak dibuka | Lulus |
| C10 | `main` | alur sukses | dua tabel diproses, koneksi ditutup | Lulus |
| C11 | `main` | argumen CLI khusus | tahun dan URL dipakai | Lulus |

### 6.4 Cluster conflicts

| ID | Fungsi | Input atau kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| K01 | `main` | tidak ada baris | pesan kosong, koneksi ditutup | Lulus |
| K02 | `main` | tiga titik berdekatan dan satu jauh | satu cluster, satu noise, empat UPDATE | Lulus |
| K03 | `main` | dua cluster | ringkasan cluster 0 dan 1 | Lulus |
| K04 | `main` | semua titik noise | tidak ada ringkasan cluster, noise dicetak | Lulus |
| K05 | `main` | semua titik cluster | tidak ada baris noise | Lulus |
| K06 | `main` | `--eps-km` dan `--min-samples` | nilai argumen dipakai | Lulus |

### 6.5 Artefak model deteksi dan klasifikasi

Test ini memuat checkpoint asli dan memvalidasi kontrak antara artefak model dengan kode inference.

| ID | Objek | Kondisi | Hasil yang diharapkan | Status |
|---|---|---|---|---|
| M01 | checkpoint | file dimuat | kunci `class_names` dan `model_state_dict` ada | Lulus |
| M02 | checkpoint | daftar kelas | 14 kelas unik, tidak kosong, berformat nama ilmiah | Lulus |
| M03 | checkpoint | metadata latih | `val_acc` berada pada rentang 0 sampai 1 | Lulus |
| M04 | state dict | dimuat ke ResNet-50 | 320 entri, tanpa prefix `module.`, `fc` 2048 ke 14 | Lulus |
| M05 | forward pass | tensor acak 1x3x224x224 | logits 1x14, nilai finite, softmax berjumlah 1 | Lulus |
| M06 | mode model | setelah `eval()` | seluruh modul berada pada mode evaluasi | Lulus |
| M07 | preprocessing | gambar 300x400 | tensor 3x224x224 bertipe float32 | Lulus |
| M08 | normalisasi | langkah `Normalize` | mean dan std sesuai standar ImageNet | Lulus |
| M09 | konstanta inference | ukuran input dan threshold | 224, 0.5, 0.1, dan versi MegaDetector sesuai | Lulus |

## 7. Hasil eksekusi

Perintah:

```text
py -3.14 -m pytest -q
```

Hasil:

```text
73 passed, 1 warning in 8.54s
```

Warning berasal dari `starlette.testclient` yang memakai alias `anyio.abc.BlockingPortal`. Warning ini berasal dari dependency, bukan dari kode proyek.

Rincian jumlah test:

| File test | Jumlah test |
|---|---:|
| `test_detection_api.py` | 15 |
| `test_gee_service.py` | 32 |
| `test_classify_habitat.py` | 11 |
| `test_cluster_conflicts.py` | 6 |
| `test_model_artifact.py` | 9 |
| Total | 73 |

## 8. Branch coverage

Perintah:

```text
py -3.14 -m coverage run --branch --source=scripts -m pytest -q
py -3.14 -m coverage report -m
```

Hasil:

| File | Statement | Miss | Branch | Partial | Cover | Baris tidak tercakup |
|---|---:|---:|---:|---:|---:|---|
| `detection_api/api.py` | 80 | 0 | 14 | 0 | 100% | tidak ada |
| `gee_service/main.py` | 136 | 3 | 24 | 1 | 98% | 358 sampai 361 |
| `classify_habitat.py` | 81 | 1 | 14 | 1 | 98% | 165 |
| `cluster_conflicts.py` | 60 | 1 | 12 | 1 | 97% | 139 |

Baris yang tidak tercakup seluruhnya adalah blok `if __name__ == "__main__":`. Baris tersebut hanya berjalan saat file dieksekusi sebagai program utama, bukan saat diimpor sebagai modul. Blok itu tidak dijalankan dalam test agar tidak menyalakan server uvicorn atau meminta argumen CLI.

Statement gabungan keempat file: 352 dari 357 baris, setara 98.6 persen.

## 9. Temuan dan rekomendasi

Temuan berikut dicatat, tetapi tidak diubah karena di luar scope pengujian.

| No | Lokasi | Temuan | Dampak | Rekomendasi |
|---:|---|---|---|---|
| 1 | `detection_api/api.py` baris 54 sampai 79 | Model MegaDetector dan checkpoint 94 MB dimuat saat modul diimpor | Test, CLI, dan proses apa pun yang mengimpor modul wajib punya bobot model | Pindahkan pemuatan ke lifespan FastAPI atau factory yang dipanggil sekali saat startup |
| 2 | `detection_api/api.py` baris 174 | Nama temp file memakai `file.filename` dari client | Nama seperti `../../target` berpotensi menulis di luar direktori kerja | Gunakan `tempfile.NamedTemporaryFile` atau hash nama file |
| 3 | `detection_api/api.py` baris 162 | Validasi hanya memeriksa prefix `image/` yang dikirim client | Tipe MIME bisa dipalsukan; belum ada batas ukuran gambar | Tambahkan batas ukuran byte dan `Image.verify()` sebelum diproses |
| 4 | `classify_habitat.py` baris 66 dan 72 | Nama tabel dimasukkan ke SQL dengan f-string | Aman selama pemanggil hanya memakai dua konstanta internal, tetapi rapuh bila fungsi dipakai ulang | Tambahkan whitelist nama tabel |
| 5 | `gee_service/main.py` baris 294 | Koordinat non-angka pada batch menghasilkan 500 | Status error tidak akurat untuk input pengguna | Tangkap `ValueError` per pasangan dan kembalikan 400 |
| 6 | `gee_service/main.py` baris 301 | Maksimal 50 titik diproses berurutan | Request bisa melewati timeout proxy bila GEE lambat | Batasi waktu per titik atau proses paralel terkontrol |
| 7 | `cluster_conflicts.py` baris 107 | UPDATE dijalankan per baris tanpa transaksi eksplisit | Kegagalan di tengah proses menyisakan data setengah terlabel | Bungkus update dalam satu transaksi atau batch executemany |
| 8 | `gee_service/main.py` baris 121 | Cache tile memakai TTL tetap satu jam | Token tile bisa kedaluwarsa lebih cepat | Tambahkan invalidasi saat respons GEE mengembalikan 403 |

## 10. Keterbatasan pengujian

1. Akurasi klasifikasi ResNet-50 dan MegaDetector tidak diukur. Diperlukan dataset uji berlabel dan metrik seperti accuracy, precision, recall, dan F1.
2. Test artefak memvalidasi checkpoint asli, tetapi tidak membuktikan kualitas prediksi. Earth Engine dan database tetap memakai test double.
3. Blok entry point tidak dieksekusi.
4. Pengujian tidak mencakup `fetch_gbif_habitats.py` dan `fetch_species_photos.py` karena di luar scope yang disetujui.
5. Branch coverage tinggi tidak menjamin semua kombinasi kondisi teruji. Basis path yang tidak dapat dicapai secara struktur telah ditandai pada bagian 5.

## 11. Cara mereproduksi

```text
py -3.14 -m pip install -r tests/python/requirements-test.txt
py -3.14 -m pytest -q

py -3.14 -m pytest -q -m integration
py -3.14 -m pytest -q -m "not integration"

py -3.14 -m coverage run --branch --source=scripts -m pytest -q
py -3.14 -m coverage report -m

py -3.14 -m radon cc scripts/detection_api/api.py scripts/gee_service/main.py scripts/classify_habitat.py scripts/cluster_conflicts.py -s -a
```

File test:

```text
tests/python/conftest.py
tests/python/test_detection_api.py
tests/python/test_gee_service.py
tests/python/test_classify_habitat.py
tests/python/test_cluster_conflicts.py
tests/python/test_model_artifact.py
tests/python/requirements-test.txt
pytest.ini
```
