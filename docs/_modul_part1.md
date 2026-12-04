<div class="cover">
  <div class="cover-top">
    <div class="cover-mark">SIMAKSI</div>
    <div class="cover-rule"></div>
    <div class="cover-kicker">MODUL PENGEMBANGAN SISTEM</div>
    <h1>SISTEM INFORMASI<br>MONITORING DAN ANALISIS<br>KONFLIK SATWA LIAR INDONESIA</h1>
    <p class="cover-sub">Panduan teknis dari perancangan hingga implementasi: Laravel, FastAPI, MegaDetector, ResNet-50, Google Earth Engine, dan DBSCAN</p>
  </div>
  <div class="cover-bottom">
    <div class="cover-meta">
      <p class="cover-label">DISUSUN OLEH</p>
      <p class="cover-strong">TIM CAPSTONE PROJECT SIMAKSI</p>
      <p>Program Studi Teknik Informatika</p>
      <p class="cover-label" style="margin-top:18px">DOSEN PEMBIMBING</p>
      <p class="cover-strong">Ir. Arie Vatresia, S.T., M.T.I., Ph.D., IPP.</p>
    </div>
    <div class="cover-inst">
      <p class="cover-label">FAKULTAS TEKNIK</p>
      <p class="cover-strong">UNIVERSITAS BENGKULU</p>
      <p>2026</p>
    </div>
  </div>
</div>

<h2 class="front-title">KATA PENGANTAR</h2>

<p>Puji syukur kami panjatkan ke hadirat Tuhan Yang Maha Esa atas selesainya penyusunan <em>Modul Pengembangan Sistem: SIMAKSI — Sistem Informasi Monitoring dan Analisis Konflik Satwa Liar Indonesia</em>. Modul ini disusun sebagai panduan teknis yang sistematis untuk memahami perancangan, implementasi, pengujian, dan pengembangan sistem monitoring konflik satwa liar berbasis kecerdasan buatan.</p>

<p>SIMAKSI lahir dari kebutuhan yang cukup nyata di lapangan. Kamera trap menghasilkan ribuan foto setiap kali dipasang. Sebagian besar foto berisi daun, ranting, atau hewan yang lewat begitu cepat. Petugas konservasi tidak mungkin memeriksa semuanya secara manual dengan cepat, apalagi ketika harus mencocokkan temuan dengan data konflik dan tutupan lahan. Modul ini menjelaskan bagaimana SIMAKSI menjawab masalah tersebut melalui empat bagian utama: aplikasi web Laravel, layanan deteksi dan klasifikasi berbasis FastAPI, layanan tutupan lahan Google Earth Engine, dan pengelompokan titik konflik dengan DBSCAN.</p>

<p>Penyusunan modul ini tidak terlepas dari bantuan berbagai pihak. Kami menyampaikan terima kasih kepada dosen pembimbing atas arahan mengenai ruang lingkup, metode, dan etika penulisan; kepada tim Capstone Project atas kerja sama dalam pengembangan sistem; serta kepada pihak-pihak yang menyediakan data, dokumentasi, dan masukan teknis. Kami juga berterima kasih kepada komunitas open source di balik Laravel, FastAPI, PyTorch, PytorchWildlife, Leaflet, Google Earth Engine, dan MapBiomas Indonesia.</p>

<p>Modul ini tidak dimaksudkan sebagai klaim bahwa sistem sudah siap digunakan di seluruh Sumatra tanpa pengujian tambahan. Sebaliknya, modul ini menunjukkan cara membangun sistem, cara menguji klaimnya, dan bagian mana yang masih perlu diperbaiki. Kami berharap modul ini dapat membantu pembaca memahami bukan hanya “cara menjalankan kode”, tetapi juga alasan di balik setiap keputusan teknis.</p>

<p style="margin-top:28px">Bengkulu, 2026</p>
<p><strong>Tim Capstone Project SIMAKSI</strong></p>

<h2 class="front-title">DAFTAR ISI</h2>

<div class="toc">
  <div class="toc-line"><span>KATA PENGANTAR</span><span class="toc-dots"></span><span class="toc-page" data-heading="KATA PENGANTAR">—</span></div>
  <div class="toc-line"><span>DAFTAR ISI</span><span class="toc-dots"></span><span class="toc-page" data-heading="DAFTAR ISI">—</span></div>
  <div class="toc-line"><span>DESKRIPSI MODUL</span><span class="toc-dots"></span><span class="toc-page" data-heading="DESKRIPSI MODUL">—</span></div>

  <div class="toc-line toc-module"><span>MODUL 1 — ANALISIS SISTEM SIMAKSI</span><span class="toc-dots"></span><span class="toc-page" data-heading="MODUL 1">—</span></div>
  <div class="toc-line toc-sub"><span>1.1 Latar Belakang Masalah</span><span class="toc-dots"></span><span class="toc-page" data-heading="1.1 Latar Belakang Masalah">—</span></div>
  <div class="toc-line toc-sub"><span>1.2 Profil Sistem dan Teknologi</span><span class="toc-dots"></span><span class="toc-page" data-heading="1.2 Profil Sistem dan Teknologi">—</span></div>
  <div class="toc-line toc-sub"><span>1.3 Analisis Kebutuhan Fungsional</span><span class="toc-dots"></span><span class="toc-page" data-heading="1.3 Analisis Kebutuhan Fungsional">—</span></div>
  <div class="toc-line toc-sub"><span>1.4 Analisis Kebutuhan Non-Fungsional</span><span class="toc-dots"></span><span class="toc-page" data-heading="1.4 Analisis Kebutuhan Non-Fungsional">—</span></div>
  <div class="toc-line toc-sub"><span>1.5 Arsitektur Global Sistem</span><span class="toc-dots"></span><span class="toc-page" data-heading="1.5 Arsitektur Global Sistem">—</span></div>

  <div class="toc-line toc-module"><span>MODUL 2 — PERANCANGAN ARSITEKTUR DAN ALUR DATA</span><span class="toc-dots"></span><span class="toc-page" data-heading="MODUL 2">—</span></div>
  <div class="toc-line toc-sub"><span>2.1 Alur Logika Sistem</span><span class="toc-dots"></span><span class="toc-page" data-heading="2.1 Alur Logika Sistem">—</span></div>
  <div class="toc-line toc-sub"><span>2.2 Pipeline Deteksi dan Klasifikasi</span><span class="toc-dots"></span><span class="toc-page" data-heading="2.2 Pipeline Deteksi dan Klasifikasi">—</span></div>
  <div class="toc-line toc-sub"><span>2.3 Skema Integrasi Layanan dan Basis Data</span><span class="toc-dots"></span><span class="toc-page" data-heading="2.3 Skema Integrasi Layanan dan Basis Data">—</span></div>
  <div class="toc-line toc-sub"><span>2.4 Perancangan Tata Letak Antarmuka</span><span class="toc-dots"></span><span class="toc-page" data-heading="2.4 Perancangan Tata Letak Antarmuka">—</span></div>

  <div class="toc-line toc-module"><span>MODUL 3 — PERSIAPAN LINGKUNGAN PENGEMBANGAN</span><span class="toc-dots"></span><span class="toc-page" data-heading="MODUL 3">—</span></div>
  <div class="toc-line toc-sub"><span>3.1 Instalasi Perangkat Lunak Dasar</span><span class="toc-dots"></span><span class="toc-page" data-heading="3.1 Instalasi Perangkat Lunak Dasar">—</span></div>
  <div class="toc-line toc-sub"><span>3.2 Pembuatan Virtual Environment</span><span class="toc-dots"></span><span class="toc-page" data-heading="3.2 Pembuatan Virtual Environment">—</span></div>
  <div class="toc-line toc-sub"><span>3.3 Manajemen Dependensi</span><span class="toc-dots"></span><span class="toc-page" data-heading="3.3 Manajemen Dependensi">—</span></div>
  <div class="toc-line toc-sub"><span>3.4 Konfigurasi Awal Laravel dan Struktur Folder</span><span class="toc-dots"></span><span class="toc-page" data-heading="3.4 Konfigurasi Awal Laravel dan Struktur Folder">—</span></div>
  <div class="toc-line toc-sub"><span>3.5 Menjalankan Tiga Layanan</span><span class="toc-dots"></span><span class="toc-page" data-heading="3.5 Menjalankan Tiga Layanan">—</span></div>

  <div class="toc-line toc-module"><span>MODUL 4 — IMPLEMENTASI BACK-END DAN LAYANAN AI</span><span class="toc-dots"></span><span class="toc-page" data-heading="MODUL 4">—</span></div>
  <div class="toc-line toc-sub"><span>4.1 Implementasi Controller Deteksi</span><span class="toc-dots"></span><span class="toc-page" data-heading="4.1 Implementasi Controller Deteksi">—</span></div>
  <div class="toc-line toc-sub"><span>4.2 Pipeline MegaDetector dan ResNet-50</span><span class="toc-dots"></span><span class="toc-page" data-heading="4.2 Pipeline MegaDetector dan ResNet-50">—</span></div>
  <div class="toc-line toc-sub"><span>4.3 Layanan GEE dan Klasifikasi Tutupan Lahan</span><span class="toc-dots"></span><span class="toc-page" data-heading="4.3 Layanan GEE dan Klasifikasi Tutupan Lahan">—</span></div>
  <div class="toc-line toc-sub"><span>4.4 Clustering Konflik dengan DBSCAN</span><span class="toc-dots"></span><span class="toc-page" data-heading="4.4 Clustering Konflik dengan DBSCAN">—</span></div>
  <div class="toc-line toc-sub"><span>4.5 Integrasi Penyimpanan dan Penanganan Kegagalan</span><span class="toc-dots"></span><span class="toc-page" data-heading="4.5 Integrasi Penyimpanan dan Penanganan Kegagalan">—</span></div>

  <div class="toc-line toc-module"><span>MODUL 5 — IMPLEMENTASI FRONT-END</span><span class="toc-dots"></span><span class="toc-page" data-heading="MODUL 5">—</span></div>
  <div class="toc-line toc-sub"><span>5.1 Struktur Layout dan Komponen Blade</span><span class="toc-dots"></span><span class="toc-page" data-heading="5.1 Struktur Layout dan Komponen Blade">—</span></div>
  <div class="toc-line toc-sub"><span>5.2 Halaman Unggah Foto</span><span class="toc-dots"></span><span class="toc-page" data-heading="5.2 Halaman Unggah Foto">—</span></div>
  <div class="toc-line toc-sub"><span>5.3 Halaman Hasil Deteksi</span><span class="toc-dots"></span><span class="toc-page" data-heading="5.3 Halaman Hasil Deteksi">—</span></div>
  <div class="toc-line toc-sub"><span>5.4 Peta Interaktif Leaflet</span><span class="toc-dots"></span><span class="toc-page" data-heading="5.4 Peta Interaktif Leaflet">—</span></div>
  <div class="toc-line toc-sub"><span>5.5 Ekspor CSV dan Cetak PDF</span><span class="toc-dots"></span><span class="toc-page" data-heading="5.5 Ekspor CSV dan Cetak PDF">—</span></div>
  <div class="toc-line toc-sub"><span>5.6 Halaman Direktori Spesies</span><span class="toc-dots"></span><span class="toc-page" data-heading="5.6 Halaman Direktori Spesies">—</span></div>

  <div class="toc-line toc-module"><span>MODUL 6 — PENGUJIAN DAN EVALUASI</span><span class="toc-dots"></span><span class="toc-page" data-heading="MODUL 6">—</span></div>
  <div class="toc-line toc-sub"><span>6.1 Pengujian Fungsional Black-Box</span><span class="toc-dots"></span><span class="toc-page" data-heading="6.1 Pengujian Fungsional Black-Box">—</span></div>
  <div class="toc-line toc-sub"><span>6.2 Pengujian Validasi Model</span><span class="toc-dots"></span><span class="toc-page" data-heading="6.2 Pengujian Validasi Model">—</span></div>
  <div class="toc-line toc-sub"><span>6.3 Evaluasi Performa Model</span><span class="toc-dots"></span><span class="toc-page" data-heading="6.3 Evaluasi Performa Model">—</span></div>
  <div class="toc-line toc-sub"><span>6.4 Analisis Error dan Batasan</span><span class="toc-dots"></span><span class="toc-page" data-heading="6.4 Analisis Error dan Batasan">—</span></div>
  <div class="toc-line toc-sub"><span>6.5 Kesimpulan dan Rekomendasi</span><span class="toc-dots"></span><span class="toc-page" data-heading="6.5 Kesimpulan dan Rekomendasi">—</span></div>

  <div class="toc-line"><span>DAFTAR PUSTAKA</span><span class="toc-dots"></span><span class="toc-page" data-heading="DAFTAR PUSTAKA">—</span></div>
  <div class="toc-line"><span>LAMPIRAN A — DAFTAR ENDPOINT DAN KONFIGURASI</span><span class="toc-dots"></span><span class="toc-page" data-heading="LAMPIRAN A">—</span></div>
  <div class="toc-line"><span>LAMPIRAN B — CHECKLIST PENGUJIAN DAN SERAH TERIMA</span><span class="toc-dots"></span><span class="toc-page" data-heading="LAMPIRAN B">—</span></div>
</div>

<h2 class="front-title">DESKRIPSI MODUL</h2>

<div class="desc-block">
<p><strong>1. Identitas dan Latar Belakang Sistem.</strong> SIMAKSI adalah platform web untuk mendeteksi spesies satwa liar dari foto camera trap, memetakan titik konflik manusia-satwa, dan menghubungkan temuan dengan tutupan lahan MapBiomas Indonesia. Proyek ini menggabungkan aplikasi Laravel, dua layanan Python berbasis FastAPI, model visi komputer, dan analisis spasial. Modul ini disusun sebagai dokumentasi pengembangan yang dapat diikuti ulang oleh mahasiswa, peneliti, atau pengembang lain yang ingin membangun sistem serupa.</p>

<p><strong>2. Fokus Instruksional.</strong> Modul ini menitikberatkan pada tiga hal: (a) cara merancang alur data yang memisahkan aplikasi web, layanan model, dan layanan geospasial; (b) cara mengimplementasikan inferensi MegaDetector dan ResNet-50 secara aman di lingkungan produksi lokal; serta (c) cara menguji klaim performa model tanpa mencampuradukkan akurasi internal dengan kesiapan lapangan. Pembahasan mencakup Laravel, Blade, Tailwind CSS, Alpine.js, Leaflet, FastAPI, PyTorch, PytorchWildlife, Google Earth Engine, dan DBSCAN.</p>

<p><strong>3. Tujuan Pembelajaran.</strong> Setelah mengikuti modul ini, pembaca diharapkan mampu: menyiapkan lingkungan pengembangan PHP, Node.js, dan Python; memahami kontrak API antara Laravel dan layanan deteksi; menjelaskan urutan MegaDetector, filter bounding box, transformasi gambar, dan klasifikasi ResNet-50; mengintegrasikan layanan GEE untuk tutupan lahan; menjalankan DBSCAN dengan metrik Haversine; membangun antarmuka upload, hasil deteksi, peta, dan ekspor; serta mengevaluasi model dengan metrik yang jujur, termasuk keterbatasan split data.</p>

<p><strong>4. Metode Penyusunan.</strong> Modul ini menggunakan pendekatan <em>step-by-step tutorial</em> yang dipadukan dengan penjelasan desain. Setiap modul dimulai dari alasan dan konsep, dilanjutkan dengan potongan kode yang benar-benar dipakai di repositori, lalu diakhiri dengan penjelasan teknis dan catatan pengujian. Potongan kode tidak ditulis ulang secara sempurna; bagian yang tidak relevan dipotong, tetapi nama fungsi, parameter, dan urutan proses dipertahankan agar sesuai dengan implementasi.</p>

<p><strong>5. Prasyarat dan Cara Membaca.</strong> Pembaca diharapkan memiliki pengetahuan dasar tentang PHP, JavaScript, Python, SQL, dan konsep machine learning. Modul 1 dan 2 sebaiknya dibaca berurutan karena menjelaskan masalah dan rancangan. Modul 3 dapat diikuti sambil membuka terminal. Modul 4 dan 5 paling berguna jika dibaca sambil membuka repositori. Modul 6 sebaiknya dibaca setelah sistem berjalan, karena menjelaskan cara menguji dan membaca hasilnya secara kritis.</p>
</div>

<h1 class="module-title">MODUL 1<br><span>ANALISIS SISTEM SIMAKSI</span></h1>

<h2>1.1 Latar Belakang Masalah</h2>

<p>Sumatra memiliki bentang hutan yang luas, tetapi juga menjadi salah satu wilayah dengan tekanan manusia-satwa yang tinggi. Pembukaan lahan, perluasan perkebunan, pembangunan jalan, dan perburuan mempersempit ruang gerak satwa. Ketika satwa keluar dari kawasan hutan dan memasuki kebun atau permukiman, muncul konflik yang merugikan kedua pihak. Gajah merusak tanaman, harimau memangsa ternak, dan masyarakat merasa keselamatannya terancam. Di sisi lain, satwa kehilangan habitat dan sering dibunuh sebagai respons.</p>

<p>Upaya konservasi sudah dilakukan oleh berbagai pihak: BKSDA, taman nasional, lembaga swadaya masyarakat, perguruan tinggi, dan komunitas lokal. Namun, data lapangan sering tersebar dalam bentuk laporan terpisah, spreadsheet, foto, dan catatan manual. Camera trap menghasilkan banyak sekali gambar. Sebagian besar gambar tidak berisi satwa, sebagian berisi satwa yang sama berulang kali, dan sebagian lagi sulit dikenali karena malam, hujan, kabut, atau sudut pengambilan yang buruk. Pemeriksaan manual menjadi lambat, melelahkan, dan tidak konsisten antar-pengamat.</p>

<p>Masalah lain muncul ketika data deteksi harus dihubungkan dengan lokasi konflik dan tutupan lahan. Sebuah foto yang menunjukkan harimau tidak dengan sendirinya menjelaskan apakah lokasi itu hutan primer, perkebunan, atau area permukiman. Tanpa konteks spasial, informasi dari camera trap sulit dipakai untuk prioritas mitigasi. Petugas membutuhkan satu tempat yang menyatukan bukti visual, identitas spesies, tingkat keyakinan model, riwayat konflik, dan kelas tutupan lahan.</p>

<p>SIMAKSI dirancang untuk menjawab tiga kebutuhan tersebut. Pertama, mempercepat penyaringan foto camera trap menggunakan model deteksi dan klasifikasi. Kedua, menyimpan hasil deteksi dalam basis data yang dapat ditelusuri. Ketiga, menyajikan peta konflik dan tutupan lahan yang dapat difilter berdasarkan spesies dan tahun. Sistem ini bukan pengganti ahli biologi atau petugas lapangan. Sistem ini adalah alat bantu yang mengurangi beban kerja berulang dan membuat data lebih mudah diperiksa.</p>

<p>Ada satu prinsip yang perlu dipegang sejak awal: <strong>akurasi model bukan satu-satunya ukuran keberhasilan</strong>. Model bisa mencapai angka tinggi pada data uji, tetapi tetap gagal jika kamera dipasang di lokasi baru, jika foto diambil pada malam hari, atau jika spesies yang muncul jarang ada di data latih. Karena itu, modul ini membedakan tiga hal yang sering tercampur: kebenaran kontrak API, performa klasifikasi pada data uji, dan kesiapan sistem untuk digunakan di lapangan.</p>

<h2>1.2 Profil Sistem dan Teknologi</h2>

<p>SIMAKSI adalah aplikasi web monolit pada sisi presentasi, tetapi memakai layanan terpisah untuk pekerjaan yang berat. Laravel menangani routing, validasi unggahan, penyimpanan data, dan penyajian halaman. Dua layanan FastAPI menangani pekerjaan yang lebih khusus: layanan deteksi menjalankan MegaDetector dan ResNet-50, sedangkan layanan GEE mengambil tile dan kelas tutupan lahan dari Google Earth Engine. Pemisahan ini membuat aplikasi web tetap ringan dan memungkinkan layanan model dijalankan, diuji, atau diganti secara terpisah.</p>

<table>
<thead><tr><th>Lapisan</th><th>Teknologi</th><th>Peran</th></tr></thead>
<tbody>
<tr><td>Presentasi</td><td>Laravel 13, Blade, Tailwind CSS 4, Alpine.js, Leaflet 1.9</td><td>Halaman, formulir unggah, peta, tabel, ekspor</td></tr>
<tr><td>Basis data</td><td>MySQL 8</td><td>Spesies, deteksi, konflik, titik habitat</td></tr>
<tr><td>Layanan model</td><td>FastAPI, PyTorch, PytorchWildlife, torchvision</td><td>MegaDetector V6 dan ResNet-50</td></tr>
<tr><td>Layanan geospasial</td><td>FastAPI, earthengine-api, MapBiomas Indonesia Collection 4</td><td>Tile tutupan lahan dan kelas piksel</td></tr>
<tr><td>Analisis spasial</td><td>scikit-learn DBSCAN, metrik Haversine</td><td>Pengelompokan titik konflik</td></tr>
<tr><td>Build front-end</td><td>Vite 8, npm</td><td>Aset CSS dan JavaScript</td></tr>
</tbody>
</table>

<p>Model klasifikasi menggunakan ResNet-50 dengan 14 kelas spesies. ResNet-50 dipilih karena kedalamannya cukup untuk membedakan tekstur bulu, pola tubuh, dan bentuk tubuh, tetapi masih dapat dijalankan pada CPU untuk satu gambar. Model deteksi menggunakan MegaDetector V6 varian <code>MDV6-yolov9-e</code> dari PytorchWildlife. MegaDetector tidak mengenali spesies; ia hanya menjawab pertanyaan “apakah ada hewan di gambar ini?” dan mengembalikan kotak pembatas. Pertanyaan “hewan apa?” dijawab oleh ResNet-50.</p>

<p>Ada detail penting yang sering salah dipahami: pada implementasi saat ini, ResNet-50 mengklasifikasi <strong>foto utuh</strong>, bukan potongan gambar di dalam bounding box. Bounding box dari MegaDetector dipakai untuk menyaring deteksi dan menampilkan lokasi, bukan sebagai input klasifikasi. Alasannya, model klasifikasi dilatih dengan foto utuh. Memotong gambar secara ketat dapat mengubah komposisi dan menyebabkan <em>domain mismatch</em>. Keputusan ini punya konsekuensi: jika satu foto berisi dua spesies berbeda, classifier tetap menghasilkan satu label untuk seluruh gambar. Keterbatasan ini dibahas di Modul 6.</p>

<h3>Empat belas kelas spesies</h3>

<table>
<thead><tr><th>No</th><th>Nama umum</th><th>Nama ilmiah</th><th>Status IUCN</th></tr></thead>
<tbody>
<tr><td>1</td><td>Harimau Sumatra</td><td><em>Panthera tigris sumatrae</em></td><td>Kritis</td></tr>
<tr><td>2</td><td>Gajah Sumatra</td><td><em>Elephas maximus sumatranus</em></td><td>Kritis</td></tr>
<tr><td>3</td><td>Tapir Asia</td><td><em>Tapirus indicus</em></td><td>Terancam Punah</td></tr>
<tr><td>4</td><td>Beruang Madu</td><td><em>Helarctos malayanus</em></td><td>Rentan</td></tr>
<tr><td>5</td><td>Rusa Sambar</td><td><em>Rusa unicolor</em></td><td>Rentan</td></tr>
<tr><td>6</td><td>Babi Hutan</td><td><em>Sus scrofa</em></td><td>Risiko Rendah</td></tr>
<tr><td>7</td><td>Kijang Muntjak</td><td><em>Muntiacus muntjak</em></td><td>Risiko Rendah</td></tr>
<tr><td>8</td><td>Landak Raya</td><td><em>Hystrix brachyura</em></td><td>Risiko Rendah</td></tr>
<tr><td>9</td><td>Beruk</td><td><em>Macaca nemestrina</em></td><td>Rentan</td></tr>
<tr><td>10</td><td>Monyet Ekor Panjang</td><td><em>Macaca fascicularis</em></td><td>Terancam Punah</td></tr>
<tr><td>11</td><td>Kuau Raja</td><td><em>Argusianus argus</em></td><td>Hampir Terancam</td></tr>
<tr><td>12</td><td>Kambing Hutan Sumatra</td><td><em>Capricornis sumatraensis</em></td><td>Rentan</td></tr>
<tr><td>13</td><td>Musang Leher Kuning</td><td><em>Martes flavigula</em></td><td>Risiko Rendah</td></tr>
<tr><td>14</td><td>Musang Akar</td><td><em>Paguma larvata</em></td><td>Risiko Rendah</td></tr>
</tbody>
</table>

<p>Status konservasi di atas mengikuti kategori IUCN yang dipakai pada data seed aplikasi. Status ini bukan hasil analisis model; ia adalah metadata spesies yang ditampilkan untuk memberi konteks kepada pengguna. Model hanya memprediksi nama kelas, bukan status konservasi.</p>

<h2>1.3 Analisis Kebutuhan Fungsional</h2>

<p>Kebutuhan fungsional menjelaskan apa yang harus dapat dilakukan sistem dari sudut pandang pengguna. SIMAKSI memiliki empat kelompok fungsi utama: deteksi foto, penelusuran hasil, pemetaan konflik, dan pengelolaan informasi spesies.</p>

<h3>Kebutuhan input</h3>
<ul>
<li>Foto camera trap berformat JPG, JPEG, atau PNG dengan ukuran maksimum 10 MB. Validasi dilakukan di Laravel sebelum file dikirim ke layanan model.</li>
<li>Data konflik manusia-satwa yang berisi spesies, koordinat, lokasi, tanggal, sumber, dan deskripsi. Data ini berasal dari BKSDA, KLHK, balai taman nasional, pemberitaan, dan organisasi konservasi.</li>
<li>Titik habitat dari GBIF yang berisi koordinat, tahun, basis observasi, dataset, dan lokalitas.</li>
<li>Pilihan pengguna pada peta: spesies, tahun, dan jenis layer yang ingin ditampilkan.</li>
<li>Kredensial layanan eksternal: URL Detection API, URL GEE Service, dan service account Google Earth Engine.</li>
</ul>

<h3>Kebutuhan proses</h3>
<ul>
<li>Validasi tipe dan ukuran file, penyimpanan foto ke storage publik, dan pemanggilan Detection API melalui HTTP multipart.</li>
<li>Deteksi keberadaan hewan dengan MegaDetector, penyaringan kelas dan ambang keyakinan, lalu klasifikasi spesies dengan ResNet-50.</li>
<li>Pemilihan deteksi terbaik di Laravel berdasarkan <code>classification_confidence</code>, dengan mengabaikan label <code>tidak_teridentifikasi</code>.</li>
<li>Pencocokan nama kelas model (contoh <code>panthera_tigris</code>) dengan nama ilmiah di tabel <code>species</code>, termasuk pencocokan awalan untuk nama subspesies.</li>
<li>Penyimpanan hasil deteksi, penghitungan jumlah deteksi per spesies, dan penyajian halaman hasil.</li>
<li>Pengambilan tile MapBiomas dan kelas tutupan lahan melalui GEE Service, dengan cache untuk mengurangi panggilan berulang.</li>
<li>Pengelompokan titik konflik dengan DBSCAN dan penampilan pusat/radius klaster di peta.</li>
<li>Ekspor data konflik ke CSV dan penyajian halaman cetak yang ramah PDF.</li>
</ul>

<h3>Kebutuhan output</h3>
<ul>
<li>Halaman hasil yang menampilkan foto, nama spesies, nama ilmiah, status konservasi, dan tingkat keyakinan.</li>
<li>Peta habitat dan titik konflik yang dapat difilter berdasarkan spesies dan tahun.</li>
<li>Legenda tutupan lahan MapBiomas, termasuk kemampuan menyalakan/mematikan layer dan mengatur transparansi.</li>
<li>Tabel kejadian konflik dan ringkasan statistik: total kejadian, lokasi paling sering, dan kejadian terakhir.</li>
<li>Berkas CSV untuk analisis lanjutan dan halaman cetak untuk laporan PDF.</li>
<li>Direktori 14 spesies dengan deskripsi, habitat, ancaman utama, dan status konservasi.</li>
</ul>

<h2>1.4 Analisis Kebutuhan Non-Fungsional</h2>

<p>Kebutuhan non-fungsional menentukan kualitas sistem: seberapa cepat, seberapa tahan gagal, dan seberapa mudah dirawat. SIMAKSI dirancang untuk berjalan di laptop pengembang atau server kecil, dengan layanan model yang dapat menggunakan GPU jika tersedia dan tetap berjalan di CPU jika tidak.</p>

<table>
<thead><tr><th>Aspek</th><th>Kebutuhan</th><th>Catatan implementasi</th></tr></thead>
<tbody>
<tr><td>Performa unggah</td><td>Menerima foto hingga 10 MB dan memberi umpan balik saat diproses</td><td>Validasi Laravel; tombol berubah menjadi status memuat; API memiliki timeout 30 detik</td></tr>
<tr><td>Performa inferensi</td><td>Satu foto diproses dalam hitungan detik pada CPU yang wajar</td><td>MegaDetector dan ResNet-50 dimuat sekali saat startup, bukan per request</td></tr>
<tr><td>Ketersediaan</td><td>Aplikasi tetap dapat menampilkan halaman meski layanan model mati</td><td>Kegagalan API ditangkap, dicatat, dan diubah menjadi hasil “tidak teridentifikasi”</td></tr>
<tr><td>Konsistensi data</td><td>Nama kelas model harus cocok dengan tabel spesies</td><td>Normalisasi garis bawah menjadi spasi dan pencocokan <code>LIKE</code> pada nama ilmiah</td></tr>
<tr><td>Keamanan dasar</td><td>Hanya file gambar yang diterima; tidak ada eksekusi file unggahan</td><td>Validasi <code>image</code>, <code>mimes</code>, dan <code>max</code>; file disimpan di storage publik</td></tr>
<tr><td>Portabilitas</td><td>Dapat dijalankan di Windows, Linux, atau macOS</td><td>Laravel, Python, dan Node.js tersedia lintas platform; path model dibuat relatif</td></tr>
<tr><td>Kemudahan perawatan</td><td>Komponen dipisahkan berdasarkan tanggung jawab</td><td>Controller, service Python, komponen Blade, dan script analisis berdiri sendiri</td></tr>
<tr><td>Keterbacaan</td><td>Antarmuka mudah dipahami pengguna non-teknis</td><td>Bahasa Indonesia, label status jelas, warna konservasi, dan legenda peta</td></tr>
</tbody>
</table>

<p>Spesifikasi minimum yang realistis untuk pengembangan adalah prosesor quad-core, RAM 8 GB, dan ruang disk yang cukup untuk foto serta checkpoint model 90 MB. GPU NVIDIA sangat membantu, tetapi bukan syarat mutlak. Pada pengujian di CPU, menjalankan seluruh 2.347 gambar test melalui pipeline deteksi dan klasifikasi membutuhkan waktu sekitar 2,3 jam. Angka ini bukan waktu respons satu unggahan; ini waktu untuk evaluasi penuh seluruh dataset, yang jauh lebih berat.</p>

<h2>1.5 Arsitektur Global Sistem</h2>

<p>Arsitektur SIMAKSI dapat dibaca sebagai alur Input–Process–Output dengan empat zona: input, presentasi, mesin analisis, dan penyimpanan. Zona input berisi foto, data konflik, titik habitat, dan citra tutupan lahan. Zona presentasi adalah aplikasi Laravel yang dilihat pengguna. Zona mesin analisis berisi Detection API, GEE Service, MegaDetector, ResNet-50, DBSCAN, dan klasifikasi piksel MapBiomas. Zona penyimpanan berisi MySQL dan storage foto.</p>

<figure>
<img src="assets/modul/arsitektur-global.png" alt="Arsitektur global SIMAKSI">
<figcaption>Gambar 1.1 Arsitektur global SIMAKSI. Laravel menjadi pusat orkestrasi, sedangkan pekerjaan model dan geospasial dijalankan oleh layanan terpisah.</figcaption>
</figure>

<p>Pemisahan layanan punya tiga manfaat. Pertama, aplikasi web tidak perlu memuat PyTorch atau Earth Engine di dalam proses PHP. Kedua, layanan model dapat diuji dengan kontrak HTTP yang jelas. Ketiga, jika layanan GEE mati, halaman peta masih dapat menampilkan titik konflik dan habitat tanpa overlay tutupan lahan. Sebaliknya, jika Detection API mati, aplikasi tetap bisa menyimpan foto dan menampilkan hasil “tidak teridentifikasi” alih-alih menampilkan error total.</p>

<p>Namun, pemisahan juga menambah kompleksitas. Ada tiga proses yang harus hidup berdampingan, tiga konfigurasi port, dan potensi perbedaan versi Python. Modul 3 membahas cara menjalankan ketiganya dengan urutan yang benar. Modul 4 membahas kontrak antar-layanan. Modul 6 membahas apa yang belum terbukti dari arsitektur ini.</p>

<h1 class="module-title">MODUL 2<br><span>PERANCANGAN ARSITEKTUR DAN ALUR DATA</span></h1>

<h2>2.1 Alur Logika Sistem</h2>

<p>Alur logika sistem menggambarkan perjalanan satu foto dari saat dipilih pengguna sampai hasilnya ditampilkan. Ada dua jalur yang perlu dibedakan: jalur sukses dan jalur gagal. Jalur sukses melewati validasi, penyimpanan, pemanggilan API, deteksi, klasifikasi, pemilihan hasil terbaik, dan penyimpanan ke basis data. Jalur gagal dapat terjadi di validasi, di koneksi API, atau di dalam pipeline model.</p>

<figure>
<img src="assets/modul/alur-deteksi.png" alt="Alur logika deteksi SIMAKSI">
<figcaption>Gambar 2.1 Alur logika unggah dan deteksi. Perhatikan bahwa kegagalan API tidak menghentikan seluruh halaman; sistem menyimpan hasil kosong dan menampilkan status tidak teridentifikasi.</figcaption>
</figure>

<p>Alur dimulai ketika pengguna membuka <code>/deteksi</code>. Halaman menampilkan dropzone yang menerima klik, seret-lepas, dan input keyboard. Setelah file dipilih, JavaScript menampilkan pratinjau, nama file, dan ukuran file. Tombol <em>Analisis Foto</em> baru aktif setelah file valid dipilih. Saat formulir dikirim, Laravel memvalidasi bahwa file benar-benar gambar, memiliki ekstensi yang diizinkan, dan tidak melebihi 10 MB. Jika validasi gagal, pengguna kembali ke halaman yang sama dengan pesan error dan file tidak dikirim ke layanan model.</p>

<p>Jika validasi lolos, file disimpan di <code>storage/app/public/detections</code>. Laravel kemudian mengirim file tersebut ke Detection API melalui HTTP multipart dengan timeout 30 detik. Detection API membaca gambar, menjalankan MegaDetector, dan mengembalikan daftar deteksi. Jika tidak ada deteksi yang lolos filter, Laravel tetap membuat record <code>Detection</code> dengan <code>species_id</code> kosong. Jika ada deteksi, Laravel memilih deteksi dengan <code>classification_confidence</code> tertinggi yang bukan <code>tidak_teridentifikasi</code>, mencocokkannya dengan tabel spesies, menaikkan penghitung <code>jumlah_terdeteksi</code>, lalu menyimpan hasil.</p>

<p>Setelah record tersimpan, pengguna diarahkan ke <code>/deteksi/hasil/{id}</code>. Halaman ini menampilkan foto, kartu hasil, peta habitat, dan tabel konflik. Peta memanggil GEE Service untuk tile MapBiomas tahun 2024 dan legenda. Jika GEE tidak tersedia, halaman tetap tampil dengan pemberitahuan bahwa layer tutupan lahan tidak aktif. Inilah pola <em>graceful degradation</em>: fitur tambahan boleh gagal, tetapi fungsi inti tetap berjalan.</p>

<h2>2.2 Pipeline Deteksi dan Klasifikasi</h2>

<p>Pipeline model adalah bagian yang paling sering disalahpahami. Urutan sebenarnya bukan “potong bounding box lalu klasifikasi potongan itu”. Urutan sebenarnya adalah: deteksi objek, filter deteksi, klasifikasi foto utuh, lalu gabungkan hasil. Gambar 2.2 menunjukkan urutan tersebut.</p>

<figure>
<img src="assets/modul/pipeline-model.png" alt="Pipeline deteksi dan klasifikasi">
<figcaption>Gambar 2.2 Pipeline inferensi. Bounding box dipakai untuk filter dan informasi lokasi; classifier menerima foto utuh yang sudah ditransformasi.</figcaption>
</figure>

<p>MegaDetector menerima path file gambar dan mengembalikan objek deteksi yang berisi <code>xyxy</code>, <code>class_id</code>, dan <code>confidence</code>. Pada implementasi ini, hanya <code>class_id == 0</code> (hewan) dengan <code>confidence >= 0,1</code> yang dipertahankan. Ambang 0,1 sengaja dibuat rendah karena tujuan tahap ini adalah menyaring kandidat, bukan membuat keputusan akhir. Ambang klasifikasi yang lebih tinggi, yaitu 0,5, dipakai setelah ResNet-50 menghasilkan probabilitas.</p>

<p>Transformasi gambar mengikuti konfigurasi training ResNet-50: <code>Resize(256)</code>, <code>CenterCrop(224)</code>, <code>ToTensor()</code>, dan normalisasi ImageNet dengan mean <code>[0.485, 0.456, 0.406]</code> serta std <code>[0.229, 0.224, 0.225]</code>. Model dijalankan dalam mode <code>eval()</code> dan inferensi dibungkus <code>torch.no_grad()</code>. Softmax mengubah logit menjadi probabilitas; nilai maksimum menjadi <code>confidence</code>, indeksnya menjadi kelas prediksi. Jika confidence di bawah 0,5, label diganti menjadi <code>tidak_teridentifikasi</code>.</p>

<p>Keputusan memakai foto utuh punya alasan historis. Model klasifikasi dilatih dengan foto utuh, sehingga distribusi piksel saat inferensi harus mirip dengan distribusi saat training. Memotong gambar secara ketat mengubah rasio objek terhadap latar dan dapat menurunkan akurasi. Namun, keputusan ini juga berarti satu foto dengan beberapa individu atau beberapa spesies hanya menghasilkan satu label. Untuk camera trap, kompromi ini masih masuk akal karena sebagian besar foto berisi satu individu utama, tetapi tetap harus dicatat sebagai batasan.</p>

<h2>2.3 Skema Integrasi Layanan dan Basis Data</h2>

<p>Integrasi SIMAKSI terdiri dari tiga kontrak: kontrak Laravel–Detection API, kontrak Laravel–GEE Service, dan kontrak aplikasi–MySQL. Ketiganya harus jelas karena layanan berjalan di proses terpisah.</p>

<h3>Kontrak Laravel–Detection API</h3>

<table>
<thead><tr><th>Aspek</th><th>Nilai</th></tr></thead>
<tbody>
<tr><td>Metode dan path</td><td><code>POST /predict</code></td></tr>
<tr><td>Format body</td><td><code>multipart/form-data</code> dengan field <code>file</code></td></tr>
<tr><td>Tipe file</td><td>Harus diawali <code>image/</code>; jika tidak, API mengembalikan 400</td></tr>
<tr><td>Respons sukses</td><td><code>filename</code>, <code>num_detections</code>, <code>detections[]</code></td></tr>
<tr><td>Isi deteksi</td><td><code>bbox</code>, <code>detection_confidence</code>, <code>species</code>, <code>classification_confidence</code></td></tr>
<tr><td>Timeout Laravel</td><td>30 detik</td></tr>
<tr><td>Perilaku gagal</td><td>Laravel mencatat log dan mengembalikan <code>null</code>; record tetap dibuat</td></tr>
</tbody>
</table>

<h3>Kontrak Laravel–GEE Service</h3>

<table>
<thead><tr><th>Endpoint</th><th>Fungsi</th><th>Cache di Laravel</th></tr></thead>
<tbody>
<tr><td><code>GET /tile-url?year=2024</code></td><td>URL tile MapBiomas untuk Leaflet</td><td>50 menit, hanya hasil sukses</td></tr>
<tr><td><code>GET /pixel-class?lat=&lng=&year=</code></td><td>Kelas tutupan lahan di satu titik</td><td>Tidak di-cache di controller</td></tr>
<tr><td><code>GET /pixel-class-batch?coords=...</code></td><td>Kelas untuk maksimal 50 titik</td><td>Dipakai script klasifikasi</td></tr>
<tr><td><code>GET /legend</code></td><td>Legenda kelas dan warna</td><td>24 jam</td></tr>
<tr><td><code>GET /available-years</code></td><td>Daftar tahun 1990–2024</td><td>Tidak di-cache</td></tr>
</tbody>
</table>

<p>Pada sisi basis data, ada empat tabel inti. Tabel <code>species</code> menyimpan identitas dan metadata 14 spesies. Tabel <code>detections</code> menyimpan hasil unggahan, termasuk confidence, lokasi opsional, kelas lahan, tipe habitat/konflik, dan cluster. Tabel <code>conflict_incidents</code> menyimpan kejadian konflik dengan koordinat, tanggal, sumber, dan kelas lahan. Tabel <code>habitat_occurrences</code> menyimpan titik habitat dari GBIF. Relasi utamanya adalah satu spesies memiliki banyak deteksi, banyak konflik, dan banyak titik habitat.</p>

<figure>
<img src="assets/modul/erd-simaksi.png" alt="ERD SIMAKSI">
<figcaption>Gambar 2.3 Entity Relationship Diagram inti SIMAKSI. Kolom koordinat memakai presisi tujuh angka desimal agar titik konflik tidak kehilangan akurasi.</figcaption>
</figure>

<p>Ada beberapa keputusan skema yang perlu diperhatikan. <code>species_id</code> pada <code>detections</code> dan <code>conflict_incidents</code> boleh kosong dan memakai <code>nullOnDelete</code>, sehingga penghapusan spesies tidak menghapus riwayat. <code>cluster_id</code> memakai nilai <code>-1</code> untuk noise, mengikuti konvensi DBSCAN. <code>land_class_id</code> dan <code>land_class_label</code> disimpan sebagai salinan agar halaman tidak perlu memanggil GEE setiap kali menampilkan riwayat. <code>tipe</code> hanya diisi untuk deteksi, karena tabel konflik sudah secara konsep merupakan konflik.</p>

<h3>Alur data peta</h3>
<p>Untuk halaman peta, <code>PetaController</code> mengambil konflik berdasarkan tahun dan spesies, menghitung pusat/radius klaster, meminta tile GEE, meminta legenda, dan mengambil titik habitat GBIF sampai tahun yang dipilih. Data kemudian dikirim ke komponen <code>map-container</code>. Komponen ini membuat peta Leaflet, menambahkan layer OpenStreetMap, layer MapBiomas jika tersedia, marker konflik, marker habitat, dan lingkaran klaster. Jika GEE gagal, <code>geeData['available']</code> bernilai <code>false</code> dan layer tambahan tidak ditambahkan.</p>

<h2>2.4 Perancangan Tata Letak Antarmuka</h2>

<p>Antarmuka SIMAKSI memakai bahasa visual konservasi: hijau hutan yang dalam, krem hangat, aksen emas tanah, serta tipografi serif untuk judul dan sans-serif untuk isi. Tujuannya bukan sekadar terlihat “alami”, tetapi membantu pengguna membedakan tiga lapisan informasi: identitas spesies, keyakinan model, dan konteks spasial.</p>

<figure>
<img src="assets/modul/ui-deteksi.png" alt="Rancangan halaman deteksi">
<figcaption>Gambar 2.4 Ilustrasi rancangan halaman deteksi. Dropzone menerima klik, seret-lepas, dan input keyboard; tombol analisis baru aktif setelah file dipilih.</figcaption>
</figure>

<p>Halaman deteksi dibuat sesederhana mungkin. Pengguna hanya melihat satu tindakan utama: memilih foto. Di bawah dropzone, tiga kartu menjelaskan alur “unggah, deteksi, analisis hasil” agar pengguna tahu apa yang akan terjadi. Tidak ada pengaturan model yang ditampilkan, karena pengguna tidak perlu memilih ambang keyakinan atau arsitektur. Pengaturan seperti itu adalah tanggung jawab pengembang dan administrator.</p>

<figure>
<img src="assets/modul/ui-hasil.png" alt="Rancangan halaman hasil deteksi">
<figcaption>Gambar 2.5 Ilustrasi rancangan halaman hasil. Kartu hasil memisahkan nama spesies, status konservasi, dan confidence agar pengguna tidak menyamakan ketiganya.</figcaption>
</figure>

<p>Halaman hasil memakai dua kolom pada layar lebar: foto di kiri, kartu hasil di kanan. Di bawahnya, peta dan tabel konflik muncul jika spesies berhasil diidentifikasi. Jika spesies tidak teridentifikasi, sistem tetap menampilkan foto dan pesan yang jelas, bukan halaman kosong. Warna merah dipakai untuk titik konflik dan peringatan; hijau untuk habitat dan tindakan utama; emas untuk metadata dan penekanan. Kombinasi ini konsisten dengan dokumen desain proyek dan membantu pengguna membaca peta tanpa harus menghafal legenda.</p>
