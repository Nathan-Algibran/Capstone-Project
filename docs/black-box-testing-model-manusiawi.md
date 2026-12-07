# Laporan Black Box Testing Model Deteksi dan Klasifikasi

## Versi mudah dibaca

| Item | Keterangan |
|---|---|
| Yang diuji | Layanan deteksi dan klasifikasi satwa liar SIMAKSI |
| Kode layanan | `scripts/detection_api/api.py` |
| Model | MegaDetector V6 `MDV6-yolov9-e` dan ResNet-50 14 kelas |
| Data uji | 14 foto stok dan 2.347 foto camera trap dari split test WCS |
| Metode | Black box testing, tanpa membuka isi model |
| Hasil akhir | 57 test baru lulus, seluruh suite proyek 130 test lulus |
| Tanggal | 27 November 2026 |

> **Kesimpulan singkat:** Layanan ini sudah rapi dalam menerima dan menolak unggahan, serta mencapai akurasi 87,00% pada data uji camera trap. Namun angka itu belum membuktikan model mampu bekerja baik di lokasi baru. Data uji masih berbagi kamera dan hari dengan data latih, hanya 22 gambar berasal dari lokasi yang benar-benar baru, dan ada 18 gambar uji yang identik dengan data latih. Pada 14 foto stok di luar domain camera trap, hanya 5 yang benar. Performa detektor juga belum diukur karena belum ada ground truth bbox.

---

## 1. Pertanyaan yang ingin dijawab

Laporan ini menjawab empat pertanyaan:

1. Apakah layanan menerima file yang benar dan menolak file yang salah?
2. Apakah model menebak spesies dengan benar?
3. Apakah alur lengkap deteksi lalu klasifikasi berjalan?
4. Seberapa jauh hasil pengujian ini boleh dipercaya untuk penggunaan di lapangan?

Pertanyaan keempat adalah yang paling penting. Angka akurasi yang tinggi tidak otomatis berarti model siap dipakai di hutan, di kamera baru, atau pada spesies yang jarang muncul.

---

## 2. Cara kami menguji

Black box testing berarti kami memperlakukan model sebagai kotak tertutup. Kami tidak membedah bobot model atau mencari tahu mengapa satu gambar salah di dalam jaringan saraf. Kami hanya mengamati apa yang masuk dan apa yang keluar.

Bayangkan sebuah mesin sortir buah. Kita bisa menilai mesin itu dari apakah ia menerima buah yang benar, menolak benda yang salah, mengeluarkan hasil yang konsisten, dan tidak meninggalkan sampah. Kita tidak perlu membongkar mesinnya untuk menilai pemakaian sehari-hari.

Pengujian dilakukan pada empat lapisan:

| Lapisan | Yang diamati |
|---|---|
| Kontrak API | File diterima atau ditolak, status HTTP, bentuk jawaban, dan kebersihan file sementara |
| Classifier | Label spesies, confidence, unknown, dan akurasi pada foto stok |
| End-to-end | Deteksi hewan lalu klasifikasi spesies pada tiga foto |
| Dataset test | Akurasi dan pola kesalahan pada 2.347 foto camera trap, ditambah audit split |

Kami juga memakai tiga teknik dasar:

- **Equivalence partitioning:** mengelompokkan input yang seharusnya berperilaku sama, misalnya semua gambar valid, semua file bukan gambar, dan semua file rusak.
- **Boundary value analysis:** menguji nilai batas, misalnya file 0 byte, gambar berukuran sangat kecil, gambar berukuran sangat besar, dan confidence tepat di sekitar 50%.
- **Decision table:** memetakan kombinasi kondisi ke hasil yang seharusnya, misalnya file gambar yang terbaca tetapi pipeline gagal harus menghasilkan status 500, bukan 200.

---

## 3. Data yang dipakai

Ada dua jenis data yang tidak boleh dicampur:

| Data | Jumlah | Tujuan | Boleh disebut akurasi lapangan? |
|---|---:|---|---|
| Foto stok | 14 gambar, satu per kelas | Smoke test di luar domain camera trap | Tidak |
| Foto camera trap WCS | 2.347 gambar test | Evaluasi utama pada data yang mirip data latih | Belum, karena split belum independen |

### 3.1 Empat belas foto stok

Foto stok berasal dari `public/images/species/`. Isinya 11 JPEG dan 3 PNG, dengan ukuran 204 KB sampai 4,1 MB. Setiap kelas model diwakili satu foto.

Foto ini berguna untuk memastikan pipeline tidak rusak total. Namun satu foto per kelas tidak cukup untuk mengukur precision dan recall. Foto stok juga berbeda dari camera trap: sudut pandang, pencahayaan, latar, dan jarak hewan tidak sama.

### 3.2 Dua ribu tiga ratus empat puluh tujuh foto camera trap

Dataset WCS memiliki folder `train`, `val`, dan `test`. Evaluasi utama memakai folder `test`, bukan folder `train`.

| Bagian | Jumlah citra | Keterangan |
|---|---:|---|
| Train | 10.870 | Data latih |
| Validation | 2.326 | Data validasi |
| Test | 2.347 | Data uji utama |
| Baris CSV test | 2.354 | Tujuh gambar gagal diunduh |
| Kelas | 14 | Semua kelas model |

Split dibuat dengan `random.shuffle` per spesies, bukan per site, location, atau sequence. Artinya, gambar dari kamera yang sama bisa muncul di train dan test. Ini menjadi catatan penting saat membaca angka 87,00%.

---

## 4. Hasil kontrak API: pintu masuk sudah rapi

Ada 17 test kontrak API. Semuanya lulus.

| Bagian yang diuji | Contoh | Hasil |
|---|---|---|
| Menerima gambar valid | PNG, JPEG, PNG transparan, gambar 3000 x 2000 | Diterima dengan status 200 |
| Menolak file bukan gambar | `catatan.txt`, `dokumen.pdf` | Ditolak dengan status 400 |
| Menolak file bermasalah | File kosong, PNG rusak | Ditolak dengan status 400 |
| Menangani input tidak lengkap | Field `file` tidak dikirim | Status 422 |
| Menangani gangguan internal | Pipeline melempar exception | Status 500 |
| Menjaga bentuk jawaban | Kunci response, tipe data, `num_detections`, nama file | Sesuai |
| Membersihkan file sementara | Setelah sukses dan setelah gagal | Tidak ada file tersisa |

API juga menangani kasus tidak ada deteksi dan banyak deteksi dengan benar. Jika pipeline mengembalikan nol deteksi, jawaban tetap 200 dengan daftar kosong. Jika ada dua deteksi, `num_detections` bernilai 2 dan daftar deteksi berisi dua item.

Ada dua catatan:

1. **Belum ada batas ukuran unggahan.** Gambar 3000 x 2000 diterima. Untuk produksi, batas ukuran perlu ditambahkan agar satu unggahan besar tidak membebani server.
2. **Content type kosong tidak dapat diuji melalui TestClient.** Library httpx selalu mengisi content type, sehingga kondisi itu belum tercakup.

Secara umum, bagian ini adalah bagian yang paling siap. Kontrak API sudah konsisten dan tidak ditemukan kebocoran file sementara.

---

## 5. Hasil pada 14 foto stok: hanya smoke test

Dari 14 foto stok:

- 5 benar
- 6 salah
- 3 menjadi `tidak_teridentifikasi`

Tingkat kebenaran 5 dari 14, yaitu **35,71%**. Angka ini **bukan** akurasi lapangan. Foto stok hanya dipakai untuk melihat apakah model masih bisa memberi jawaban yang masuk akal di luar data camera trap.

| Foto | Sebenarnya | Ditebak | Confidence | Hasil |
|---|---|---|---:|---|
| `kuau-raja.jpg` | Kuau raja | Kuau raja | 100,00% | Benar |
| `kambing-hutan-sumatra.jpg` | Kambing hutan | Kambing hutan | 99,45% | Benar |
| `gajah-sumatra.png` | Gajah Sumatra | Kambing hutan | 96,44% | Salah |
| `beruang-madu.jpg` | Beruang madu | Kambing hutan | 99,73% | Salah |
| `landak-raya.jpg` | Landak raya | Landak raya | 99,98% | Benar |
| `monyet-ekor-panjang.jpg` | Monyet ekor panjang | Rusa sambar | 99,47% | Salah |
| `beruk.jpg` | Beruk | Beruk | 99,96% | Benar |
| `musang-leher-kuning.jpg` | Musang leher kuning | Beruang madu | 37,09% | Unknown |
| `kijang-muntjak.jpg` | Kijang | Harimau Sumatra | 73,20% | Salah |
| `musang-akar.jpg` | Musang akar | Kijang | 32,24% | Unknown |
| `harimau-sumatra.png` | Harimau Sumatra | Harimau Sumatra | 99,97% | Benar |
| `rusa-sambar.jpg` | Rusa sambar | Musang leher kuning | 39,53% | Unknown |
| `babi-hutan.jpg` | Babi hutan | Kambing hutan | 99,85% | Salah |
| `tapir-asia.png` | Tapir Asia | Babi hutan | 52,95% | Salah |

Tiga gambar dengan confidence di bawah 50% berhasil difilter menjadi unknown. Namun ada empat kesalahan dengan confidence minimal 90%:

- gajah Sumatra disebut kambing hutan dengan confidence 96,44%
- beruang madu disebut kambing hutan dengan confidence 99,73%
- monyet ekor panjang disebut rusa sambar dengan confidence 99,47%
- babi hutan disebut kambing hutan dengan confidence 99,85%

Pola ini menunjukkan bahwa confidence tinggi tidak selalu berarti jawaban benar. Pada foto yang berbeda jauh dari data latih, model bisa sangat yakin tetapi salah.

#### Mengapa empat kesalahan ini bisa sangat yakin

Empat foto yang salah bukan foto camera trap. Foto stok punya cahaya, latar, sudut, dan susunan yang berbeda dari foto latihan. Model juga melihat seluruh foto, bukan hanya hewannya, jadi latar dan bentuk tubuh ikut memengaruhi jawaban.

Untuk melihat penyebabnya, empat foto diuji ulang satu per satu. Hasilnya, model tidak ragu antara jawaban benar dan salah. Hampir semua keyakinannya justru jatuh ke satu jawaban yang salah.

| Foto | Prediksi teratas | Confidence | Prediksi kedua | Prediksi ketiga | Kelas benar |
|---|---|---:|---|---|---|
| Gajah Sumatra | Kambing hutan | 96,44% | Babi hutan 3,28% | Tapir Asia 0,14% | Tidak masuk tiga teratas |
| Beruang madu | Kambing hutan | 99,73% | Beruang madu 0,26% | Tapir Asia 0,01% | Peringkat kedua |
| Monyet ekor panjang | Rusa sambar | 99,47% | Kijang 0,21% | Kambing hutan 0,09% | Tidak masuk tiga teratas |
| Babi hutan | Kambing hutan | 99,85% | Landak raya 0,13% | Beruang madu 0,01% | Tidak masuk tiga teratas |

Artinya, model tidak bingung antara jawaban benar dan salah. Dia justru sangat yakin pada satu jawaban yang salah. Pada tiga dari empat foto, jawaban yang benar bahkan tidak masuk tiga tebakan teratas. Jadi masalahnya bukan batas 50% yang terlalu rendah, tetapi model salah membaca foto yang berbeda dari foto latihnya.

Kenapa bisa begitu? Ini penjelasan sederhananya:

- **Gajah Sumatra → kambing hutan (96,44%).** Foto gajah diambil dari samping di jalan hutan. Model melihat badan besar, warna abu-abu, dan latar hijau. Bentuk itu mirip kambing hutan yang juga berkaki empat dan hidup di hutan. Model tidak fokus ke belalai atau gading.
- **Beruang madu → kambing hutan (99,73%).** Beruang di foto berdiri tegak. Model melihat badan gelap dan dedaunan di sekitarnya. Bentuk tubuh dan latar itu yang mungkin dibaca, bukan ciri khas beruang. Buktinya, beruang madu hanya mendapat 0,26%, sedangkan kambing hutan 99,73%. Jadi ini bukan ragu sedikit.
- **Monyet ekor panjang → rusa sambar (99,47%).** Ada tiga monyet di atas batang kayu. Wajah monyet tidak menjadi pusat perhatian karena ada beberapa individu. Model melihat keseluruhan foto: bulu cokelat, batang kayu, dan latar hijau. Akhirnya terlihat mirip rusa sambar yang juga berbulu cokelat.
- **Babi hutan → kambing hutan (99,85%).** Babi hutan difoto dari samping di rumput. Bentuknya berkaki empat, gelap, dan berbulu. Model melihat kemiripan itu dengan kambing hutan. Moncong dan taringnya tidak cukup kuat untuk membedakan.

Jadi, model bukan sedang bingung. Model justru "salah tapi yakin". Penyebab utamanya: foto stok berbeda dari foto camera trap yang dipakai untuk latihan. Cahaya, latar, sudut, dan ukuran hewan di foto stok tidak sama. Model juga melihat foto secara utuh, bukan hanya hewannya. Karena itu, confidence 99% bukan jaminan jawabannya benar.

Dua catatan:

1. **Kambing hutan bukan selalu jadi tebakan default.** Di data camera trap, 88,76% tebakan kambing hutan benar, dan 87,78% kambing hutan berhasil ditemukan.
2. **Confidence yang bagus di data camera trap belum tentu bagus di foto stok.** Ukuran kalibrasi 0,0242 hanya berlaku di data uji camera trap, bukan di foto stok.

Jadi, batas 50% hanya menyaring jawaban yang keyakinannya rendah. Batas itu tidak bisa mendeteksi foto yang berbeda dari data latih. Foto stok tetap bisa lolos dengan confidence 99%, sehingga hasil model tetap perlu dicek manusia.

---

## 6. Hasil pada 2.347 foto camera trap

### 6.1 Angka utama

| Metrik | Nilai | Cara membaca |
|---|---:|---|
| Accuracy | 87,00% | Dari 2.347 gambar, 2.042 benar |
| Rentang keyakinan 95% accuracy | 85,58% sampai 88,30% | Karena sampel terbatas, angka sebenarnya bisa berada di rentang ini |
| Macro F1 | 0,8316 | Rata-rata yang memberi bobot sama ke setiap kelas |
| Weighted F1 | 0,8733 | Rata-rata yang mengikuti jumlah gambar per kelas |
| Top-3 accuracy | 96,34% | Jawaban benar ada di tiga tebakan teratas |
| Unknown pada threshold 50% | 9,03%, yaitu 212 gambar | Model memilih tidak menjawab |
| Selective accuracy | 91,43% | Dari gambar yang berani dijawab, 91,43% benar |
| High-confidence error | 51 gambar, 2,17% | Salah dengan confidence minimal 90% |
| Expected calibration error | 0,0242 | Semakin kecil, semakin baik |
| Accuracy validation | 85,81% | Cocok dengan metadata checkpoint |

Accuracy 87,00% berarti model benar pada 2.042 dari 2.347 gambar. Angka ini lebih tinggi 1,19 poin dari validation 85,81%. Selisih yang kecil menunjukkan tidak ada tanda overfitting yang besar antara validation dan test.

Namun ada dua hal yang perlu dibaca bersama:

1. **Macro F1 lebih rendah dari accuracy.** Macro F1 0,8316 berarti performa tidak merata. Kelas yang jumlahnya banyak cenderung lebih baik, sedangkan kelas langka lebih lemah.
2. **Accuracy validation cocok dengan checkpoint.** Nilai validation 0,8581255374 sama dengan `val_acc` pada checkpoint. Ini menunjukkan pipeline evaluasi berjalan sesuai pipeline training.

### 6.2 Apakah 87,00% berarti model sudah generalisasi ke lokasi baru?

Belum. Ini bagian yang paling perlu diperhatikan.

Split dataset dibuat acak per gambar. Akibatnya, gambar dari kamera yang sama bisa masuk ke train dan test. Kami mengaudit tumpang tindihnya:

| Pemeriksaan | Hasil |
|---|---:|
| Site code di test | 5 |
| Site code yang juga ada di train | 5 dari 5 |
| Location di test | 554 |
| Location yang juga ada di train | 534 dari 554 |
| Location yang hanya ada di test | 20 |
| Gambar test dari location baru | 22 dari 2.354 baris, yaitu 0,93% |
| Gambar test yang berbagi location dan tanggal dengan train | 1.812 dari 2.354, yaitu 76,98% |
| Nama file yang duplikat antar-split | 0 |

Artinya, lebih dari tiga perempat gambar test berasal dari kamera dan hari yang sama dengan data latih. Ini seperti ujian yang sebagian besar soalnya diambil dari halaman buku yang sudah pernah dilihat. Nilainya tetap berguna untuk mengukur kemampuan pada gambar baru dari kamera yang sudah dikenal, tetapi belum mengukur kemampuan pada lokasi yang benar-benar baru.

Hanya 22 gambar yang berasal dari lokasi baru. Jumlah itu terlalu kecil untuk dijadikan estimasi resmi.

### 6.3 Duplikat gambar dan label yang bertentangan

Audit byte-level menemukan masalah tambahan:

- 41 kelompok file yang isinya sama persis di lintas split
- 89 file terlibat dalam kelompok tersebut
- 18 file test identik dengan file train
- 10 dari 18 file test tersebut memiliki label yang berbeda dari pasangannya di train
- 25 kelompok file, melibatkan 54 file, memiliki label berbeda di lintas split

Contohnya, ada gambar yang sama persis tetapi di train diberi label `macaca_fascicularis` dan di test diberi label `macaca_nemestrina`.

Dampaknya terhadap skor:

| Subset | Jumlah | Benar | Accuracy |
|---|---:|---:|---:|
| Semua test | 2.347 | 2.042 | 87,00% |
| Test yang identik dengan train | 18 | 9 | 50,00% |
| Duplikat dengan label sama | 8 | 6 | 75,00% |
| Duplikat dengan label berbeda | 10 | 3 | 30,00% |
| Test yang tidak identik dengan train | 2.329 | 2.033 | 87,29% |

Yang penting: duplikat **tidak menaikkan** skor keseluruhan. Justru subset duplikat hanya 50% benar, dan subset nonduplikat sedikit lebih tinggi, yaitu 87,29%. Jadi angka 87,00% bukan akibat kebocoran duplikat.

Namun keberadaan duplikat tetap menjadi masalah karena dua alasan:

1. Split tidak bersih. Data uji seharusnya tidak memuat file yang sama dengan data latih.
2. Label tidak konsisten. Jika gambar yang sama diberi dua nama spesies berbeda, sebagian kesalahan model bisa berasal dari label yang keliru, bukan dari model yang salah mengenali hewan.

Karena itu, duplikat perlu dihapus dan label yang bertentangan perlu diperiksa sebelum model dilatih ulang.

### 6.4 Gambaran pada 22 gambar dari lokasi baru

Sebagai eksplorasi, kami memisahkan 22 gambar dari 20 location yang tidak ada di train.

| Metrik | Nilai |
|---|---:|
| Jumlah gambar | 22 |
| Kelas yang muncul | 9 dari 14 |
| Benar | 18 |
| Accuracy | 81,82% |
| Rentang keyakinan 95% | 61,48% sampai 92,69% |
| Unknown | 2 |
| Selective accuracy | 90,00% |
| Salah dengan label | 2 |

Dua kesalahan yang tetap diberi label:

- Tapir Asia disebut rusa sambar dengan confidence 99,22%
- Tapir Asia disebut gajah Sumatra dengan confidence 66,13%

Kenapa dua kesalahan ini terjadi?

- **Tapir Asia → rusa sambar (99,22%).** Pada foto ini, tapir terlihat dari samping. Kepalanya gelap dan menunduk, sehingga belalai tidak terlihat jelas. Model hanya melihat badan besar, warna terang, dan latar hutan. Bentuk itu mirip rusa sambar. Bahkan tapir tidak masuk tiga tebakan teratas; tiga tebakan model adalah rusa sambar, beruk, dan kijang.
- **Tapir Asia → gajah Sumatra (66,13%).** Pada foto ini, yang terlihat hanya kepala dan bahu tapir. Belalainya terlihat jelas, dan kepala besar berwarna abu-abu itu mirip gajah. Model memilih gajah Sumatra dengan 66,13%, tetapi tapir masih ada di posisi kedua. Karena 66,13% masih di atas batas 50%, hasilnya tetap diberi label gajah, bukan unknown.

Jadi, dua kesalahan ini bukan karena model tidak mengenal tapir. Pada foto kedua, tapir justru ada di posisi kedua. Masalahnya, model melihat foto secara utuh dan ciri yang paling menonjol bisa menyesatkan. Batas 50% juga tidak menyelamatkan karena 66,13% masih lolos.

Angka 81,82% terlihat sejalan dengan 87,00%, tetapi rentang keyakinannya sangat lebar, yaitu 61,48% sampai 92,69%. Beberapa kelas hanya diwakili satu gambar. Karena itu, angka ini hanya boleh disebut **gambaran awal**, bukan estimasi generalisasi.

### 6.5 Kelas yang kuat dan kelas yang lemah

Model tidak sama baik di semua kelas.

**Kelas yang relatif stabil:**

| Kelas | F1 | Arti sederhana |
|---|---:|---|
| Kuau raja | 0,9513 | Paling konsisten |
| Landak raya | 0,9474 | Kuat |
| Kijang | 0,9159 | Kuat, tetapi masih sering tertukar dengan babi dan rusa |
| Harimau Sumatra | 0,8936 | Baik, meski jumlah gambarnya sedikit |

**Kelas yang perlu perhatian:**

| Kelas | Precision | Recall | Arti sederhana |
|---|---:|---:|---|
| Beruk | 0,9526 | 0,7743 | Kalau model menyebut beruk, biasanya benar. Tetapi 23% beruk tidak ditemukan |
| Monyet ekor panjang | 0,7143 | 0,9545 | Hampir semua ditemukan, tetapi 29% yang disebut monyet bukan monyet |
| Musang leher kuning | 0,6207 | 0,8000 | Sering salah menyebut hewan lain sebagai musang ini |
| Musang akar | 0,6383 | 0,8333 | Sering salah menyebut hewan lain sebagai musang ini |
| Rusa sambar | 0,6627 | 0,8730 | Sering muncul sebagai tebakan untuk hewan lain |
| Babi hutan | 0,6975 | 0,9071 | Sering muncul sebagai tebakan untuk hewan lain |

Cara membaca:

- **Recall** menjawab: dari semua hewan yang benar-benar kelas tersebut, berapa yang berhasil ditemukan?
- **Precision** menjawab: ketika model mengatakan kelas tersebut, berapa yang benar-benar kelas itu?

Jadi, beruk punya precision tinggi tetapi recall rendah. Model jarang salah ketika mengatakan beruk, tetapi sering melewatkan beruk. Sebaliknya, monyet ekor panjang punya recall tinggi tetapi precision rendah. Model sering menemukannya, tetapi juga sering menebak monyet pada hewan lain.

Pola precision rendah dengan recall tinggi disebut over-prediction. Kelas seperti rusa, babi, musang leher kuning, dan musang akar terlalu sering muncul sebagai jawaban.

Kelas dengan jumlah gambar sedikit juga memiliki rentang keyakinan lebar. Contohnya, recall musang akar 0,8333 dengan rentang 0,6811 sampai 0,9213. Angka ini tidak boleh dibaca sebagai presisi tinggi.

### 6.6 Kesalahan yang paling sering terjadi

| Sebenarnya | Sering disebut | Jumlah |
|---|---|---:|
| Beruk | Babi hutan | 42 |
| Beruk | Monyet ekor panjang | 41 |
| Kijang | Babi hutan | 17 |
| Kijang | Rusa sambar | 13 |
| Babi hutan | Beruk | 9 |
| Kijang | Musang leher kuning | 9 |
| Beruk | Kuau raja | 9 |
| Kuau raja | Babi hutan | 8 |

Tabel ini menghitung tebakan mentah model, termasuk tebakan yang akhirnya menjadi `unknown` karena confidence di bawah 50%. Jadi, tidak semua angka di tabel menjadi jawaban final.

Pola utamanya:

1. **Banyak foto kurang jelas.** Banyak kesalahan terjadi pada foto malam yang blur, hewan jauh atau kecil, atau tubuh hewan hanya terlihat sebagian. Model kehilangan ciri penting seperti wajah, ekor, tanduk, atau pola bulu.
2. **Beruk sering disebut babi hutan (42).** Beruk dan babi hutan sama-sama gelap, berbadan besar, dan berkaki empat. Kalau foto blur atau hewan terlihat dari samping/belakang, model lebih mudah menebak dari bentuk tubuh dan latar, bukan dari wajah atau ekor.
3. **Beruk sering disebut monyet ekor panjang (41).** Keduanya masih keluarga monyet. Bentuk tubuh dan bulunya mirip. Dari sudut tertentu, wajah dan ekor tidak terlihat, sehingga model sulit membedakan.
4. **Kijang sering disebut babi hutan (17) atau rusa sambar (13).** Kijang adalah rusa kecil, sedangkan rusa sambar lebih besar. Saat cahaya buruk atau kijang menunduk, ukuran tubuh dan tanduknya tidak jelas. Model lalu memilih mamalia hutan yang paling mirip.
5. **Babi hutan dan rusa sering jadi tebakan default.** Babi hutan punya banyak contoh di data latihan, sedangkan rusa sambar mirip kijang. Model jadi sering memilih keduanya. Akibatnya, keduanya sering benar, tetapi juga sering muncul sebagai jawaban yang salah.
6. **Beruk vs kuau raja (9) dan kuau raja vs babi hutan (8).** Kemungkinan besar karena foto gelap, blur, hewan hanya terlihat sebagian, atau ada hewan lain di latar. Jumlahnya kecil dan sebagian akhirnya menjadi unknown, jadi perlu dicek satu per satu.
7. **Sebagian kesalahan bisa berasal dari label yang keliru.** Ada gambar yang sama dengan label berbeda, dan ada kemungkinan hewan lain muncul di latar. Black box testing tidak bisa memastikan hal ini.

Jadi, angka di tabel bukan bukti bahwa model benar-benar "mengira" beruk adalah babi. Sering kali model hanya kekurangan ciri yang jelas pada foto. Yang bisa dilakukan adalah memeriksa ulang gambar yang salah dan mengaudit labelnya.

### 6.7 Threshold dan arti confidence

Model memakai threshold 50% (0,5 pada kode). Jika confidence tertinggi di bawah 50%, hasilnya menjadi `tidak_teridentifikasi`.

| Hal | Nilai | Arti |
|---|---:|---|
| Unknown | 212 gambar, 9,03% | Model memilih tidak menjawab |
| Coverage | 90,97%, 2.135 gambar | Model berani menjawab |
| Selective accuracy | 91,43% | Dari yang dijawab, 91,43% benar |
| Accuracy at threshold | 83,17% | Jika unknown dihitung salah, accuracy turun |
| High-confidence error | 51 gambar, 2,17% | Salah meski confidence minimal 90% |
| ECE | 0,0242 | Kalibrasi cukup baik pada test set |

Kalibrasi yang baik berarti confidence model cukup dekat dengan kenyataan. Mean confidence 88,49% berdekatan dengan accuracy 87,00%. ECE 0,0242 juga kecil. Namun masih ada 51 kesalahan dengan confidence minimal 90%.

Contoh kesalahan berkeyakinan tinggi:

| Confidence | Sebenarnya | Disebut |
|---:|---|---|
| 99,95% | Kijang | Beruang madu |
| 99,94% | Kijang | Rusa sambar |
| 99,64% | Beruk | Monyet ekor panjang |
| 99,22% | Tapir Asia | Rusa sambar |
| 99,13% | Beruang madu | Tapir Asia |

Karena itu, confidence tidak boleh dijadikan satu-satunya dasar untuk menerima hasil secara otomatis. Pada foto stok di luar domain, empat kesalahan terjadi dengan confidence minimal 90%.

### 6.8 Klaim yang boleh dan tidak boleh dibuat

| Klaim | Boleh? | Alasan |
|---|---|---|
| Model mencapai accuracy 87,00% pada test split WCS | Boleh | 2.347 gambar, rentang 85,58% sampai 88,30% |
| Model sudah mampu generalisasi ke lokasi kamera baru | Belum | 76,98% test berbagi location dan tanggal dengan train; hanya 22 gambar dari lokasi baru |
| Akurasi lapangan model 87,00% | Tidak | Test split masih berbagi kamera dengan train |
| Model hanya 35,71% akurat di lapangan | Tidak | 35,71% berasal dari 14 foto stok OOD, bukan data lapangan |
| Kontrak API `/predict` sudah sesuai | Boleh | 17 test kontrak lulus |
| Confidence terkalibrasi pada test split | Boleh | ECE 0,0242 |
| Confidence terkalibrasi pada domain baru | Belum | 4 dari 14 foto stok salah dengan confidence minimal 90% |
| Performa detektor sudah terukur | Belum | End-to-end hanya tiga gambar, tanpa ground truth bbox |
| Model siap produksi tanpa batas unggahan | Belum | Tidak ada batas ukuran file |

---

## 7. Hasil end-to-end: alur lengkap pada tiga foto

End-to-end berarti foto dimasukkan ke pipeline asli, MegaDetector mencari hewan, lalu ResNet-50 menebak spesies. Ada empat test dan semuanya lulus secara teknis.

| Foto | Deteksi | Detection confidence | Spesies | Classification confidence | Hasil |
|---|---:|---|---|---:|---|
| Harimau Sumatra | 1 | 92,17% | Harimau Sumatra | 99,97% | Benar |
| Gajah Sumatra | 1 | 96,51% | Kambing hutan | 96,44% | Salah |
| Beruk | 3 | 92,97%; 78,76%; 36,23% | Beruk | 99,96% | Benar |

Semua deteksi memiliki bbox yang valid, dengan `x1 < x2` dan `y1 < y2`. Detection confidence juga di atas 10%. Spesies yang keluar selalu termasuk 14 kelas atau `tidak_teridentifikasi`.

MegaDetector berhasil menemukan hewan pada ketiga foto. Kesalahan pada gajah berasal dari classifier, bukan dari detektor, karena detektor sudah menemukan gajah dengan confidence 96,51%.

Namun tiga foto bukan ukuran performa detektor. Evaluasi penuh pada 2.347 gambar tidak dijalankan karena MegaDetector membutuhkan sekitar 3,5 detik per gambar di CPU, atau sekitar 2,3 jam. Selain itu, belum ada ground truth bbox, sehingga precision dan recall detektor belum bisa dihitung.

---

## 8. Temuan utama

### Yang sudah baik

1. **Kontrak API konsisten.** Validasi file, status HTTP, bentuk response, jumlah deteksi, nama file, dan pembersihan file sementara semuanya lulus 17 test.
2. **Akurasi pada test split WCS cukup tinggi.** 87,00% dengan rentang 85,58% sampai 88,30%, dan top-3 96,34%.
3. **Validation cocok dengan checkpoint.** Accuracy 85,81% sama dengan `val_acc` pada checkpoint, sehingga pipeline evaluasi dapat dipercaya.
4. **Kalibrasi pada test set baik.** ECE 0,0242 dan mean confidence 88,49% berdekatan dengan accuracy 87,00%.
5. **Threshold 50% berguna.** 9,03% gambar menjadi unknown, dan selective accuracy naik menjadi 91,43%.

### Yang perlu diperbaiki

1. **Split belum independen.** 76,98% gambar test berbagi location dan tanggal dengan train, dan hanya 22 gambar berasal dari lokasi baru.
2. **Ada duplikat dan label bertentangan.** 18 gambar test identik dengan train, 10 di antaranya berlabel berbeda.
3. **Kelas tertentu lemah.** Beruk sering tidak ditemukan; monyet ekor panjang, rusa, babi, dan musang sering menjadi tebakan berlebihan.
4. **Kesalahan berkeyakinan tinggi masih ada.** 51 gambar salah dengan confidence minimal 90%.
5. **Foto stok OOD jauh lebih sulit.** Hanya 5 dari 14 benar, dan 4 kesalahan berconfidence minimal 90%.
6. **Detektor belum diukur.** End-to-end tiga gambar hanya smoke test, bukan precision dan recall detektor.
7. **Belum ada batas ukuran unggahan.** Gambar besar diterima tanpa batas.
8. **Satu label dipakai untuk seluruh gambar.** Jika satu gambar berisi beberapa spesies, semua deteksi mendapat label yang sama.
9. **Pemuatan model bergantung pada working directory.** `api.py` harus dijalankan dari `scripts/detection_api`.
10. **Tujuh gambar test gagal diunduh.** CSV berisi 2.354 baris, tetapi hanya 2.347 gambar yang tersedia.

---

## 9. Rekomendasi

### Prioritas 1: sebelum mengklaim performa lapangan

1. **Ganti split acak per gambar menjadi group split per site, location, atau sequence.** Sisakan seluruh site untuk test agar metrik benar-benar mengukur lokasi baru.
2. **Hapus duplikat byte-identik sebelum split.** Jangan biarkan file yang sama muncul di train dan test.
3. **Audit label yang bertentangan.** Mulai dari 10 duplikat test-train yang labelnya berbeda, lalu periksa confusion besar seperti beruk ke babi dan kijang ke rusa.
4. **Kumpulkan test set independen.** Idealnya minimal 60 gambar per kelas. Saat ini kelas langka hanya memiliki 36 sampai 48 gambar, sehingga rentang keyakinannya lebar.

### Prioritas 2: sebelum produksi

5. **Pilih threshold pada validation, bukan test.** Laporkan coverage dan selective accuracy secara eksplisit.
6. **Tambahkan batas ukuran unggahan dan validasi isi file.** Jangan hanya bergantung pada content type dari client.
7. **Tambahkan `ImageOps.exif_transpose`.** Foto dari ponsel atau kamera dapat memiliki orientasi EXIF yang berbeda.
8. **Klasifikasi per crop, bukan satu label untuk seluruh gambar.** Ini penting jika satu gambar dapat berisi beberapa spesies.
9. **Sediakan jalur review manusia untuk hasil berkeyakinan tinggi yang masih salah.** Confidence tinggi bukan jaminan.

### Prioritas 3: evaluasi lanjutan

10. **Tambahkan hard negative dan tangani class imbalance.** Class weighting, oversampling, atau focal loss dapat dicoba, lalu evaluasi ulang precision kelas yang over-predicted.
11. **Tambahkan gambar kosong atau negatif.** Tanpa itu, false positive rate detektor dan classifier belum terukur.
12. **Tambahkan ground truth bbox dan evaluasi detektor pada IoU 0,5.** End-to-end tiga gambar belum cukup.
13. **Uji kalibrasi pada domain baru dan OOD.** Kalibrasi baik pada test set tidak otomatis berlaku pada foto lapangan.
14. **Jalankan regression test dataset di CI.** Ambang saat ini: accuracy minimal 0,85, macro F1 minimal 0,80, selective accuracy minimal 0,90, dan ECE maksimal 0,05.

---

## 10. Keterbatasan

1. Split test dibuat acak per gambar, bukan per site, location, atau sequence.
2. 76,98% gambar test berbagi location dan tanggal dengan train, sehingga metrik optimistis untuk lokasi baru.
3. Hanya 22 gambar test berasal dari lokasi yang tidak ada di train.
4. Ada 18 gambar test yang identik dengan train, dan 10 di antaranya berlabel berbeda. Split belum bersih dan sebagian label tidak konsisten.
5. Tujuh gambar test gagal diunduh, yaitu 0,30% dari baris CSV.
6. Label bersifat image-level dan single-label. Tidak ada ground truth bbox dan tidak ada gambar kosong.
7. Tidak ada audit label independen. Sebagian confusion dapat berasal dari label noise atau hewan lain di latar.
8. Foto stok hanya 14 gambar OOD, satu per kelas, sehingga precision dan recall per kelas tidak bermakna.
9. End-to-end hanya memakai tiga gambar. Evaluasi penuh 2.347 gambar tidak dijalankan karena biaya CPU sekitar 2,3 jam.
10. Pengujian dijalankan pada CPU, bukan pengukuran throughput atau performa GPU.
11. Black box testing tidak dapat menjelaskan penyebab internal kesalahan klasifikasi.
12. Kondisi content type kosong tidak dapat dipicu melalui TestClient karena httpx selalu mengisi content type.
13. Dataset hanya mencakup 14 kelas. Spesies di luar 14 kelas dan gambar tanpa hewan tidak diukur.
14. Validitas eksternal ke lokasi, kamera, musim, atau wilayah lain di luar dataset WCS ini belum diketahui.
15. Kalibrasi diukur pada split acak yang berbagi kamera dengan train. Kalibrasi pada domain dan lokasi baru dapat berbeda.

---

## 11. Istilah sederhana

| Istilah | Arti sederhana |
|---|---|
| Accuracy | Dari semua gambar, berapa persen yang benar |
| Precision | Ketika model menyebut suatu kelas, berapa persen yang benar-benar kelas itu |
| Recall | Dari semua gambar kelas tersebut, berapa persen yang berhasil ditemukan |
| F1 | Gabungan precision dan recall dalam satu angka |
| Macro F1 | Rata-rata F1 yang memberi bobot sama ke setiap kelas, sehingga kelas langka tidak tenggelam |
| Weighted F1 | Rata-rata F1 yang mengikuti jumlah gambar per kelas |
| Confidence | Tingkat keyakinan model pada jawabannya, belum tentu benar |
| Threshold | Batas confidence untuk menerima jawaban; di bawah 50% menjadi unknown |
| Unknown | Model memilih tidak menjawab karena confidence terlalu rendah |
| Coverage | Persentase gambar yang berani dijawab model |
| Selective accuracy | Akurasi hanya pada gambar yang dijawab |
| Confidence interval 95% | Rentang ketidakpastian karena sampel terbatas |
| OOD | Out-of-distribution, data yang berbeda dari data latih, misalnya foto stok |
| ECE | Ukuran selisih antara confidence dan akurasi sebenarnya |
| Brier score | Ukuran kesalahan probabilitas; semakin kecil semakin baik |
| Label noise | Label yang keliru atau tidak konsisten |
| Over-prediction | Model terlalu sering menebak kelas tertentu |

---

## 12. Cara mereproduksi

```text
# audit independensi split dan duplikat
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
seluruh suite: 130 passed
marker blackbox: 53 passed
marker dataset: 14 passed
marker e2e: 4 passed
```

Jumlah test baru adalah 57, terdiri atas 53 test blackbox dan 4 test end-to-end. Test dataset membaca artefak JSON/CSV, sehingga suite tetap cepat dan hasilnya dapat diaudit tanpa menjalankan inference ulang.

Helper evaluasi membutuhkan PyTorch, torchvision, scikit-learn, matplotlib, dan Pillow. Test `test_blackbox_dataset.py` hanya membutuhkan pytest dan artefak JSON/CSV. Jika artefak belum tersedia, test dataset akan skip; jalankan helper evaluasi terlebih dahulu.

Default path pada helper mengarah ke lokasi dataset di mesin ini. Sesuaikan `--dataset-root`, `--split-csv`, `--checkpoint`, dan `--output-dir` bila repositori dipindahkan.

---

## 13. Artefak

- [Laporan teknis](black-box-testing-model.md)
- [metrics.json](assets/dataset-eval/metrics.json)
- [classification_report.csv](assets/dataset-eval/classification_report.csv)
- [confusion_matrix.csv](assets/dataset-eval/confusion_matrix.csv)
- [confusion_matrix.png](assets/dataset-eval/confusion_matrix.png)
- [predictions.csv](assets/dataset-eval/predictions.csv)
- [confidence_histogram.png](assets/dataset-eval/confidence_histogram.png)
- [split_audit.json](assets/dataset-eval/split_audit.json)
- [Metrik validation](assets/dataset-eval/val/metrics.json)
- `tests/python/test_blackbox_api_contract.py`
- `tests/python/test_blackbox_model.py`
- `tests/python/test_blackbox_e2e.py`
- `tests/python/test_blackbox_dataset.py`
- `tests/python/helpers/evaluate_dataset_split.py`
- `tests/python/helpers/audit_split.py`
- `tests/python/helpers/e2e_inference.py`
