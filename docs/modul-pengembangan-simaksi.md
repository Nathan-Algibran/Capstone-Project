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

<p><strong>Tabel 2.1 Alur logika unggah dan deteksi.</strong></p>

<table>
<thead><tr><th>Tahap</th><th>Proses</th><th>Cabang gagal / alternatif</th></tr></thead>
<tbody>
<tr><td>1</td><td>Pengguna membuka <code>/deteksi</code> dan memilih atau menyeret foto.</td><td>Jika tidak ada file, tombol analisis tetap nonaktif.</td></tr>
<tr><td>2</td><td>Laravel memvalidasi <code>required</code>, <code>image</code>, <code>mimes</code>, dan <code>max:10240</code>.</td><td>Jika gagal, pengguna kembali ke form dengan pesan error; file tidak dikirim ke API.</td></tr>
<tr><td>3</td><td>File disimpan ke <code>storage/app/public/detections</code>.</td><td>Jika penyimpanan gagal, request berhenti dan error dicatat.</td></tr>
<tr><td>4</td><td>Laravel mengirim file ke Detection API melalui <code>POST /predict</code>.</td><td>Jika API mati atau timeout 30 detik, Laravel mencatat log dan mengembalikan <code>null</code>.</td></tr>
<tr><td>5</td><td>MegaDetector mendeteksi objek, lalu filter <code>class_id = 0</code> dan <code>confidence ≥ 0,1</code>.</td><td>Jika tidak ada deteksi, <code>num_detections = 0</code> dan spesies menjadi kosong.</td></tr>
<tr><td>6</td><td>ResNet-50 mengklasifikasi foto utuh dan menghasilkan confidence.</td><td>Jika confidence &lt; 0,5, label menjadi <code>tidak_teridentifikasi</code>.</td></tr>
<tr><td>7</td><td>Laravel memilih deteksi dengan <code>classification_confidence</code> tertinggi dan mencocokkannya dengan tabel spesies.</td><td>Jika tidak ada label valid, <code>species_id</code> tetap kosong.</td></tr>
<tr><td>8</td><td>Record <code>Detection</code> disimpan dan pengguna diarahkan ke halaman hasil.</td><td>Halaman hasil tetap tampil meski GEE tidak tersedia; overlay tutupan lahan dinonaktifkan.</td></tr>
</tbody>
</table>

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

<p><strong>Tabel 2.2 Dampak integrasi layanan terhadap tabel basis data.</strong></p>

<table>
<thead><tr><th>Sumber data</th><th>Tabel tujuan</th><th>Kolom kunci</th><th>Perilaku jika gagal</th></tr></thead>
<tbody>
<tr><td>Detection API</td><td><code>detections</code></td><td><code>species_id</code>, <code>confidence</code>, <code>foto_url</code></td><td>Record tetap dibuat; <code>species_id</code> kosong dan halaman menampilkan status tidak teridentifikasi.</td></tr>
<tr><td>GEE Service</td><td><code>detections</code>, <code>conflict_incidents</code></td><td><code>land_class_id</code>, <code>land_class_label</code></td><td>Kolom kelas lahan dibiarkan kosong; peta tetap tampil tanpa layer MapBiomas.</td></tr>
<tr><td>GBIF</td><td><code>habitat_occurrences</code></td><td><code>species_id</code>, <code>lat</code>, <code>lng</code>, <code>year</code></td><td>Layer habitat tidak dimuat; peta konflik tetap dapat digunakan.</td></tr>
<tr><td>DBSCAN</td><td><code>conflict_incidents</code></td><td><code>cluster_id</code></td><td>Titik yang tidak masuk klaster diberi <code>-1</code> sebagai noise.</td></tr>
</tbody>
</table>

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

<p><strong>Tabel 2.3 Keputusan desain halaman deteksi.</strong></p>

<table>
<thead><tr><th>Elemen</th><th>Keputusan</th><th>Alasan</th></tr></thead>
<tbody>
<tr><td>Dropzone</td><td>Menerima klik, seret-lepas, dan input keyboard</td><td>Tiga cara memilih file tanpa memaksa satu perangkat interaksi.</td></tr>
<tr><td>Tombol analisis</td><td>Nonaktif sampai file valid dipilih</td><td>Mencegah request kosong dan memberi umpan balik status.</td></tr>
<tr><td>Pengaturan model</td><td>Tidak ditampilkan ke pengguna</td><td>Ambang dan arsitektur adalah keputusan pengembang, bukan pilihan pengguna.</td></tr>
</tbody>
</table>

<figure>
<img src="assets/modul/ui-hasil.png" alt="Rancangan halaman hasil deteksi">
<figcaption>Gambar 2.5 Ilustrasi rancangan halaman hasil. Kartu hasil memisahkan nama spesies, status konservasi, dan confidence agar pengguna tidak menyamakan ketiganya.</figcaption>
</figure>

<p>Halaman hasil memakai dua kolom pada layar lebar: foto di kiri, kartu hasil di kanan. Di bawahnya, peta dan tabel konflik muncul jika spesies berhasil diidentifikasi. Jika spesies tidak teridentifikasi, sistem tetap menampilkan foto dan pesan yang jelas, bukan halaman kosong. Warna merah dipakai untuk titik konflik dan peringatan; hijau untuk habitat dan tindakan utama; emas untuk metadata dan penekanan. Kombinasi ini konsisten dengan dokumen desain proyek dan membantu pengguna membaca peta tanpa harus menghafal legenda.</p>

<p><strong>Tabel 2.4 Keputusan desain halaman hasil.</strong></p>

<table>
<thead><tr><th>Elemen</th><th>Keputusan</th><th>Alasan</th></tr></thead>
<tbody>
<tr><td>Confidence</td><td>Angka dan bar terpisah dari status konservasi</td><td>Keyakinan model bukan status ancaman spesies.</td></tr>
<tr><td>Status konservasi</td><td>Badge dengan warna dan label IUCN</td><td>Informasi konservasi tetap terbaca tanpa menutupi hasil model.</td></tr>
<tr><td>Peta</td><td>Layer habitat, konflik, dan batas klaster</td><td>Memberi konteks spasial pada hasil yang bersifat lokal.</td></tr>
<tr><td>Kasus unknown</td><td>Pesan jelas dan foto tetap ditampilkan</td><td>Kegagalan klasifikasi tidak boleh menghasilkan halaman kosong.</td></tr>
</tbody>
</table>

<h1 class="module-title">MODUL 3<br><span>PERSIAPAN LINGKUNGAN PENGEMBANGAN</span></h1>

<h2>3.1 Instalasi Perangkat Lunak Dasar</h2>

<p>SIMAKSI membutuhkan tiga ekosistem yang berbeda: PHP untuk Laravel, Node.js untuk build front-end, dan Python untuk layanan model serta geospasial. Sebelum menulis kode, pastikan ketiganya dapat dipanggil dari terminal. Modul ini memakai Windows sebagai contoh, tetapi perintah dasarnya sama di Linux dan macOS.</p>

<table>
<thead><tr><th>Perangkat</th><th>Versi yang dipakai</th><th>Cara memeriksa</th></tr></thead>
<tbody>
<tr><td>PHP</td><td>8.3 atau lebih baru; repositori ini diuji pada PHP 8.4</td><td><code>php -v</code></td></tr>
<tr><td>Composer</td><td>2.x</td><td><code>composer --version</code></td></tr>
<tr><td>Node.js dan npm</td><td>Node 18+; repositori memakai Vite 8</td><td><code>node -v</code>, <code>npm -v</code></td></tr>
<tr><td>MySQL</td><td>8.0</td><td><code>mysql --version</code></td></tr>
<tr><td>Python</td><td>3.10+; disarankan 3.12 untuk layanan GEE</td><td><code>py -3.12 --version</code> atau <code>python --version</code></td></tr>
<tr><td>Git</td><td>2.x</td><td><code>git --version</code></td></tr>
</tbody>
</table>

<p>Langkah pertama adalah mengambil repositori dan masuk ke foldernya. Jika repositori sudah ada, lewati langkah clone.</p>

<pre><code class="language-bash">git clone https://github.com/Nathan-Algibran/Capstone-Project.git
cd Capstone-Project
</code></pre>

<p>Setelah itu, pasang dependensi PHP dan JavaScript. Perintah <code>composer install</code> membaca <code>composer.lock</code> sehingga versi paket konsisten dengan yang dipakai proyek. Perintah <code>npm install</code> membaca <code>package-lock.json</code>.</p>

<pre><code class="language-bash">composer install
npm install
</code></pre>

<p>Untuk layanan Python, sebaiknya gunakan virtual environment agar paket tidak bercampur dengan proyek lain. Repositori ini memiliki dua layanan Python: <code>scripts/detection_api</code> dan <code>scripts/gee_service</code>. Keduanya dapat memakai environment terpisah karena dependensinya berbeda. Layanan deteksi membutuhkan PyTorch dan PytorchWildlife yang berukuran besar; layanan GEE membutuhkan <code>earthengine-api</code>, <code>google-auth</code>, dan dependensi geospasial.</p>

<h2>3.2 Pembuatan Virtual Environment</h2>

<p>Virtual environment adalah folder terisolasi yang berisi interpreter Python dan paket-paketnya. Dengan cara ini, versi <code>torch</code> yang dipakai SIMAKSI tidak mengganggu proyek lain, dan sebaliknya.</p>

<h3>Layanan deteksi</h3>
<pre><code class="language-bash">cd scripts/detection_api
py -3.12 -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux / macOS
python -m pip install --upgrade pip
</code></pre>

<h3>Layanan GEE</h3>
<pre><code class="language-bash">cd scripts/gee_service
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
</code></pre>

<p>Jika menggunakan GPU NVIDIA, pasang PyTorch dengan indeks CUDA yang sesuai. Jika tidak, versi CPU sudah cukup untuk pengembangan. Jangan menyalin folder <code>.venv</code> antar-komputer; buat ulang di setiap mesin. File <code>.venv</code> juga sebaiknya masuk <code>.gitignore</code> agar tidak ikut terunggah.</p>

<h2>3.3 Manajemen Dependensi</h2>

<p>Ada tiga kelompok dependensi yang harus dipahami. Kelompok PHP diatur oleh <code>composer.json</code> dan <code>composer.lock</code>. Kelompok JavaScript diatur oleh <code>package.json</code> dan <code>package-lock.json</code>. Kelompok Python diatur oleh <code>requirements.txt</code> untuk GEE dan perintah pip untuk layanan deteksi. Repositori layanan deteksi belum menyertakan <code>requirements.txt</code>; dependensi dapat dipasang dengan perintah berikut.</p>

<pre><code class="language-bash">pip install fastapi "uvicorn[standard]" python-multipart ^
  torch torchvision PytorchWildlife pillow pydantic
</code></pre>

<p>Untuk layanan GEE, dependensi sudah tercantum dalam <code>scripts/gee_service/requirements.txt</code>. Isinya mencakup FastAPI, Uvicorn, <code>python-dotenv</code>, <code>earthengine-api</code>, <code>google-auth</code>, serta paket geospasial. Jika instalasi <code>rasterio</code> gagal di Windows, gunakan wheel yang sesuai dengan versi Python, atau jalankan layanan GEE di lingkungan Linux/WSL.</p>

<table>
<thead><tr><th>Berkas</th><th>Isi penting</th><th>Catatan</th></tr></thead>
<tbody>
<tr><td><code>composer.json</code></td><td>Laravel 13, PHP 8.3+, PHPUnit 12</td><td>Jalankan <code>composer install</code>, bukan mengubah versi manual</td></tr>
<tr><td><code>package.json</code></td><td>Vite 8, Tailwind CSS 4, Laravel Vite Plugin</td><td>Jalankan <code>npm install</code> lalu <code>npm run dev</code></td></tr>
<tr><td><code>scripts/gee_service/requirements.txt</code></td><td>FastAPI, Uvicorn, Earth Engine, rasterio</td><td>Gunakan virtual environment terpisah</td></tr>
<tr><td><code>scripts/detection_api/models/best_model.pth</code></td><td>Checkpoint 14 kelas, sekitar 90 MB</td><td>Tidak disimpan di Git; unduh dan letakkan di folder <code>models/</code></td></tr>
</tbody>
</table>

<p>Checkpoint model adalah artefak biner yang harus diperlakukan sebagai bagian dari konfigurasi, bukan kode. Jika file hilang, layanan deteksi akan berhenti saat startup dengan pesan <code>File model tidak ditemukan</code>. Simpan salinan di tempat aman dan catat hash-nya. Pada pemeriksaan terakhir, SHA-256 checkpoint adalah <code>74c596876a726e8fdbcab17c62f975cef56d4e0947ee20bed549e4a9eb0befdf</code>.</p>

<h2>3.4 Konfigurasi Awal Laravel dan Struktur Folder</h2>

<p>Laravel membutuhkan file <code>.env</code> yang berisi kunci aplikasi, koneksi basis data, dan URL layanan. Mulai dari contoh yang disediakan, lalu sesuaikan nilainya.</p>

<pre><code class="language-bash">copy .env.example .env
php artisan key:generate
</code></pre>

<p>Buat database MySQL bernama <code>SIMAKSI</code>, lalu sesuaikan konfigurasi berikut. Nilai port layanan harus sama dengan port yang benar-benar dijalankan. Di repositori ini, <code>.env</code> memakai Detection API pada port 8002, sedangkan README menyebut 8001. Perbedaan ini bukan masalah selama Laravel dan layanan memakai port yang sama.</p>

<pre><code class="language-env">APP_NAME=SIMAKSI
APP_ENV=local
APP_DEBUG=true
APP_URL=http://localhost:8000

DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=SIMAKSI
DB_USERNAME=root
DB_PASSWORD=

DETECTION_API_URL=http://127.0.0.1:8002
GEE_API_URL=http://127.0.0.1:8003
</code></pre>

<p>Setelah konfigurasi database benar, jalankan migrasi dan seeder. Seeder mengisi 14 spesies, data konflik, dan titik habitat. Jika database sudah berisi data dan Anda tidak ingin menghapusnya, jangan memakai <code>migrate:fresh</code>. Gunakan <code>migrate</code> untuk menjalankan migrasi yang belum diterapkan.</p>

<pre><code class="language-bash">php artisan migrate --seed
php artisan storage:link
</code></pre>

<p><code>storage:link</code> membuat tautan dari <code>public/storage</code> ke <code>storage/app/public</code>. Tanpa tautan ini, foto yang tersimpan tidak dapat diakses oleh halaman hasil. Jika tautan sudah ada dan ingin dibuat ulang, hapus tautan lama terlebih dahulu, lalu jalankan perintah yang sama.</p>

<h3>Struktur folder yang perlu dikenal</h3>
<pre><code class="language-text">SIMAKSI/
|-- app/
|   |-- Http/Controllers/
|   |   |-- DeteksiController.php
|   |   |-- PetaController.php
|   |   |-- SatwaController.php
|   |   `-- PageController.php
|   `-- Models/
|       |-- Species.php
|       |-- Detection.php
|       |-- ConflictIncident.php
|       `-- HabitatOccurrence.php
|-- database/
|   |-- migrations/
|   `-- seeders/
|-- resources/views/
|   |-- components/
|   |   |-- upload-dropzone.blade.php
|   |   |-- result-card.blade.php
|   |   `-- map-container.blade.php
|   |-- layouts/app.blade.php
|   `-- pages/
|       |-- home.blade.php
|       |-- deteksi/
|       |-- peta-biomassa.blade.php
|       `-- satwa/
|-- routes/web.php
|-- scripts/
|   |-- detection_api/api.py
|   |-- detection_api/models/best_model.pth
|   |-- gee_service/main.py
|   |-- cluster_conflicts.py
|   `-- classify_habitat.py
|-- config/services.php
`-- public/
</code></pre>

<p>Struktur ini mengikuti pemisahan tanggung jawab. Controller tidak berisi logika model; ia memanggil layanan. Komponen Blade tidak mengakses basis data secara langsung; data dikirim oleh controller. Script Python berdiri sendiri dan dapat dijalankan dari terminal. Jika menambah fitur baru, pertahankan pola ini agar kode tidak menjadi sulit diuji.</p>

<h2>3.5 Menjalankan Tiga Layanan</h2>

<p>SIMAKSI membutuhkan tiga proses yang berjalan bersamaan. Buka tiga terminal, aktifkan virtual environment yang sesuai, lalu jalankan perintah berikut dari folder yang benar.</p>

<table>
<thead><tr><th>Terminal</th><th>Folder</th><th>Perintah</th><th>Alamat</th></tr></thead>
<tbody>
<tr><td>1</td><td>Root proyek</td><td><code>php artisan serve</code></td><td><code>http://localhost:8000</code></td></tr>
<tr><td>2</td><td><code>scripts/detection_api</code></td><td><code>python -m uvicorn api:app --port 8002</code></td><td><code>http://127.0.0.1:8002/docs</code></td></tr>
<tr><td>3</td><td><code>scripts/gee_service</code></td><td><code>python -m uvicorn main:app --port 8003</code></td><td><code>http://127.0.0.1:8003/docs</code></td></tr>
</tbody>
</table>

<p>Urutan menyalakan layanan tidak terlalu penting, tetapi Detection API harus dijalankan dari folder <code>scripts/detection_api</code> karena kode memakai path relatif <code>models/best_model.pth</code>. Jika dijalankan dari root proyek, model tidak akan ditemukan. GEE Service juga membaca file service account dari folder <code>scripts/gee_service</code>; pastikan file JSON berada di sana dan namanya sesuai <code>GEE_SERVICE_ACCOUNT_KEY</code>.</p>

<p>Untuk memeriksa apakah layanan hidup, buka endpoint root. Detection API mengembalikan status, pesan, dan daftar kelas. GEE Service mengembalikan nama layanan, asset MapBiomas, dan daftar endpoint. Jika keduanya merespons, buka <code>/deteksi</code> di aplikasi Laravel dan unggah satu foto. Jika halaman hasil menampilkan “tidak teridentifikasi”, periksa log Laravel dan terminal Detection API sebelum menyimpulkan model salah.</p>

<pre><code class="language-bash">curl http://127.0.0.1:8002/
curl http://127.0.0.1:8003/
</code></pre>

<h3>Masalah umum saat menjalankan layanan</h3>
<table>
<thead><tr><th>Gejala</th><th>Penyebab yang mungkin</th><th>Tindakan</th></tr></thead>
<tbody>
<tr><td><code>File model tidak ditemukan</code></td><td>Uvicorn dijalankan dari folder yang salah</td><td>Masuk ke <code>scripts/detection_api</code> sebelum menjalankan</td></tr>
<tr><td><code>ModuleNotFoundError: torch</code></td><td>Virtual environment belum aktif atau paket belum dipasang</td><td>Aktifkan <code>.venv</code>, lalu pasang ulang dependensi</td></tr>
<tr><td>Laravel menampilkan “tidak teridentifikasi”</td><td>Detection API mati, timeout, atau mengembalikan error</td><td>Cek <code>storage/logs/laravel.log</code> dan terminal API</td></tr>
<tr><td>Peta tidak menampilkan overlay</td><td>GEE Service mati atau kredensial salah</td><td>Cek <code>/tile-url</code>, file service account, dan <code>GEE_PROJECT_ID</code></td></tr>
<tr><td>Foto tidak muncul di halaman hasil</td><td><code>storage:link</code> belum dijalankan</td><td>Jalankan <code>php artisan storage:link</code></td></tr>
<tr><td>Koneksi MySQL ditolak</td><td>MySQL belum berjalan atau kredensial salah</td><td>Nyalakan MySQL dan periksa <code>DB_*</code> di <code>.env</code></td></tr>
</tbody>
</table>

<h2>Ringkasan Modul 3</h2>

<ul>
<li>Tiga runtime harus tersedia sebelum proyek dijalankan: PHP 8.3+ dengan Composer, Node.js 18+ dengan npm, dan Python 3.10+.</li>
<li>Detection API dan GEE Service memakai virtual environment terpisah karena dependensinya berbeda; jangan mencampur PyTorch dengan paket GEE.</li>
<li>Konfigurasi Laravel bergantung pada <code>.env</code>, basis data MySQL, dan <code>php artisan storage:link</code> agar foto dapat diakses halaman hasil.</li>
<li>Tiga layanan berjalan pada port 8000 (Laravel), 8002 (Detection API), dan 8003 (GEE Service); Detection API harus dijalankan dari folder <code>scripts/detection_api</code>.</li>
<li>Kesiapan lingkungan ditandai oleh checkpoint model, file service account GEE, koneksi MySQL, dan tautan storage yang valid.</li>
</ul>

<h1 class="module-title">MODUL 4<br><span>IMPLEMENTASI BACK-END DAN LAYANAN AI</span></h1>

<h2>4.1 Implementasi Controller Deteksi</h2>

<p><code>DeteksiController</code> adalah titik masuk unggahan. Tugasnya bukan menjalankan model, tetapi memastikan input valid, menyimpan file, memanggil layanan, memilih hasil, dan menyimpan record. Dengan pemisahan ini, controller tetap pendek dan mudah diuji.</p>

<p>Validasi dilakukan dengan aturan Laravel: <code>required</code>, <code>image</code>, <code>mimes:jpeg,jpg,png</code>, dan <code>max:10240</code>. Aturan <code>image</code> memeriksa isi file, bukan hanya ekstensi. Batas 10 MB dipilih agar unggahan camera trap resolusi tinggi masih diterima tanpa membebani memori server secara berlebihan.</p>

<pre><code class="language-php">public function upload(Request $request)
{
    $request-&gt;validate([
        'foto' =&gt; 'required|image|mimes:jpeg,jpg,png|max:10240',
    ]);

    $file = $request-&gt;file('foto');
    $path = $file-&gt;store('detections', 'public');

    $apiResult = $this-&gt;callDetectionApi($file);

    $species = null;
    $confidence = null;

    if ($apiResult !== null &amp;&amp; count($apiResult['detections']) &gt; 0) {
        $bestDetection = collect($apiResult['detections'])
            -&gt;where('species', '!=', 'tidak_teridentifikasi')
            -&gt;sortByDesc('classification_confidence')
            -&gt;first();

        if ($bestDetection) {
            $species = $this-&gt;findSpeciesByModelClass($bestDetection['species']);
            $confidence = $bestDetection['classification_confidence'];

            if ($species) {
                $species-&gt;increment('jumlah_terdeteksi');
            }
        }
    }

    $detection = Detection::create([
        'species_id' =&gt; $species?->id,
        'foto_url' =&gt; $path,
        'confidence' =&gt; $confidence,
        'lokasi_lat' =&gt; null,
        'lokasi_lng' =&gt; null,
        'lokasi_nama' =&gt; null,
    ]);

    return redirect()-&gt;route('deteksi.hasil', $detection-&gt;id);
}
</code></pre>

<p>Ada tiga keputusan penting di kode ini. Pertama, file disimpan sebelum API dipanggil. Jika API gagal, foto tetap tersedia dan record tetap dibuat. Kedua, Laravel memilih satu deteksi terbaik, bukan menampilkan semua deteksi. Untuk camera trap yang umumnya berisi satu individu, ini menyederhanakan antarmuka. Ketiga, label <code>tidak_teridentifikasi</code> tidak dianggap sebagai spesies, sehingga <code>species_id</code> tetap kosong.</p>

<p>Fungsi <code>callDetectionApi</code> mengirim file dengan <code>Http::timeout(30)</code> dan <code>attach</code>. Jika respons sukses, JSON dikembalikan. Jika gagal, kesalahan dicatat dan fungsi mengembalikan <code>null</code>. Pola ini sengaja dipilih agar kegagalan layanan model tidak menghasilkan halaman error 500 yang membingungkan pengguna.</p>

<pre><code class="language-php">private function callDetectionApi($file): ?array
{
    $apiUrl = config('services.detection_api.url');

    try {
        $response = Http::timeout(30)
            -&gt;attach(
                'file',
                file_get_contents($file-&gt;getRealPath()),
                $file-&gt;getClientOriginalName()
            )
            -&gt;post($apiUrl . '/predict');

        if ($response-&gt;successful()) {
            return $response-&gt;json();
        }

        Log::warning('Detection API mengembalikan status gagal', [
            'status' =&gt; $response-&gt;status(),
            'body' =&gt; $response-&gt;body(),
        ]);
    } catch (\Exception $e) {
        Log::error('Gagal menghubungi Detection API: ' . $e-&gt;getMessage());
    }

    return null;
}
</code></pre>

<p>Pencocokan nama kelas memakai normalisasi sederhana. Garis bawah diganti spasi, huruf diubah menjadi kecil, lalu dicocokkan dengan awalan nama ilmiah di database. Contoh: <code>panthera_tigris</code> menjadi <code>panthera tigris</code>, lalu cocok dengan <code>Panthera tigris sumatrae</code>. Pendekatan ini mengakomodasi nama subspesies, tetapi bisa salah jika ada dua spesies yang berbagi awalan. Untuk 14 kelas saat ini, risiko tersebut rendah, tetapi perlu diuji jika daftar spesies bertambah.</p>

<pre><code class="language-php">private function findSpeciesByModelClass(string $modelClassName): ?Species
{
    $normalized = strtolower(str_replace('_', ' ', $modelClassName));

    return Species::whereRaw('LOWER(nama_ilmiah) LIKE ?', [$normalized . '%'])-&gt;first();
}
</code></pre>

<h2>4.2 Pipeline MegaDetector dan ResNet-50</h2>

<p>Layanan deteksi adalah FastAPI yang memuat dua model saat modul diimpor. Model dimuat sekali, bukan setiap request, karena memuat checkpoint 90 MB dan menginisialisasi MegaDetector membutuhkan waktu. Konsekuensinya, startup pertama lebih lambat, tetapi request berikutnya lebih cepat.</p>

<p>Konfigurasi utama ada di bagian atas <code>api.py</code>. Path classifier relatif terhadap working directory, versi MegaDetector adalah <code>MDV6-yolov9-e</code>, ambang deteksi 0,1, ambang unknown 0,5, dan ukuran input classifier 224.</p>

<pre><code class="language-python">CLASSIFIER_PATH = os.path.join("models", "best_model.pth")
DETECTION_VERSION = "MDV6-yolov9-e"
DETECTION_CONFIDENCE_THRESHOLD = 0.1
UNKNOWN_CONFIDENCE_THRESHOLD = 0.5
CLASSIFIER_INPUT_SIZE = 224
</code></pre>

<p>Classifier dibangun dari ResNet-50 tanpa bobot pra-latih, lalu lapisan terakhir diganti menjadi <code>Linear(2048, 14)</code>. Bobot dimuat dari checkpoint dengan <code>load_state_dict</code>, model dipindahkan ke device, dan <code>eval()</code> dipanggil. Mode <code>eval()</code> penting karena mematikan dropout dan mengganti perilaku batch normalization menjadi mode inferensi.</p>

<pre><code class="language-python">checkpoint = torch.load(CLASSIFIER_PATH, map_location=device)
class_names = checkpoint["class_names"]

classifier = models.resnet50(weights=None)
classifier.fc = nn.Linear(classifier.fc.in_features, len(class_names))
classifier.load_state_dict(checkpoint["model_state_dict"])
classifier = classifier.to(device)
classifier.eval()
</code></pre>

<p>Transformasi gambar harus sama dengan konfigurasi saat evaluasi. <code>Resize(256)</code> mempertahankan rasio aspek dan membuat sisi terpendek 256 piksel. <code>CenterCrop(224)</code> mengambil area tengah 224×224. Normalisasi memakai mean dan std ImageNet karena backbone ResNet-50 dilatih pada ImageNet.</p>

<pre><code class="language-python">classify_transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(CLASSIFIER_INPUT_SIZE),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225],
    ),
])
</code></pre>

<p>Fungsi <code>classify_crop</code> sebenarnya menerima gambar utuh, meskipun namanya menyiratkan crop. Nama ini dipertahankan agar kompatibel dengan kode lama. Gambar dikonversi ke RGB, ditambah dimensi batch, dipindahkan ke device, lalu dilewatkan ke classifier tanpa gradien. Softmax menghasilkan probabilitas; nilai maksimum dan indeksnya diambil. Jika confidence di bawah 0,5, fungsi mengembalikan label <code>tidak_teridentifikasi</code>.</p>

<pre><code class="language-python">def classify_crop(pil_image_crop: Image.Image):
    tensor = classify_transform(
        pil_image_crop.convert("RGB")
    ).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = classifier(tensor)
        probs = torch.softmax(outputs, dim=1)
        confidence, pred_idx = torch.max(probs, dim=1)

    confidence_value = confidence.item()

    if confidence_value &lt; UNKNOWN_CONFIDENCE_THRESHOLD:
        return "tidak_teridentifikasi", confidence_value

    return class_names[pred_idx.item()], confidence_value
</code></pre>

<p><code>run_pipeline</code> menjalankan MegaDetector pada path file, mengambil daftar deteksi, lalu menyaring. Jika tidak ada deteksi, fungsi mengembalikan list kosong. Jika ada, classifier dijalankan pada foto utuh, dan setiap deteksi yang lolos filter digabungkan dengan label yang sama. Inilah sebabnya semua deteksi dalam satu foto memiliki <code>species</code> dan <code>classification_confidence</code> yang sama.</p>

<pre><code class="language-python">def run_pipeline(pil_image: Image.Image, temp_path: str):
    result = detection_model.single_image_detection(temp_path)
    detections = result.get("detections", None)

    final_results = []
    if detections is None or len(detections.xyxy) == 0:
        return final_results

    species, cls_confidence = classify_crop(pil_image)

    for i in range(len(detections.xyxy)):
        class_id = int(detections.class_id[i])
        det_confidence = float(detections.confidence[i])

        if class_id != 0 or det_confidence &lt; DETECTION_CONFIDENCE_THRESHOLD:
            continue

        x1, y1, x2, y2 = detections.xyxy[i]

        final_results.append({
            "bbox": [int(x1), int(y1), int(x2), int(y2)],
            "detection_confidence": round(det_confidence, 4),
            "species": species,
            "classification_confidence": round(cls_confidence, 4),
        })

    return final_results
</code></pre>

<p>Endpoint <code>POST /predict</code> memeriksa tipe konten, membaca file ke memori, membuka gambar dengan PIL, dan menyimpannya sementara ke disk karena MegaDetector membutuhkan path. File sementara dihapus di blok <code>finally</code>, sehingga tetap dibersihkan meskipun pipeline gagal. Respons akhir berisi nama file, jumlah deteksi, dan daftar deteksi.</p>

<pre><code class="language-python">@app.post("/predict", response_model=PredictResponse)
async def predict(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File harus berupa gambar.")

    contents = await file.read()

    try:
        pil_image = Image.open(io.BytesIO(contents)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Gagal membaca gambar.")

    temp_path = f"_temp_{file.filename}"
    pil_image.save(temp_path)

    try:
        detections = run_pipeline(pil_image, temp_path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

    return {
        "filename": file.filename,
        "num_detections": len(detections),
        "detections": detections,
    }
</code></pre>

<p>Ada beberapa catatan implementasi yang perlu disampaikan secara terbuka. Pertama, layanan tidak membatasi ukuran file; batas 10 MB saat ini hanya ada di Laravel. Jika endpoint API diekspos langsung, pengguna dapat mengirim file sangat besar. Kedua, nama file dipakai untuk membuat path sementara; nama yang mengandung karakter path dapat menimbulkan risiko. Ketiga, orientasi EXIF tidak dinormalisasi, sehingga foto yang diputar oleh kamera dapat masuk ke classifier dalam orientasi salah. Keempat, CORS mengizinkan semua origin. Untuk pengembangan lokal ini dapat diterima, tetapi produksi harus membatasi origin dan ukuran unggahan.</p>

<h2>4.3 Layanan GEE dan Klasifikasi Tutupan Lahan</h2>

<p>GEE Service adalah FastAPI yang mengautentikasi ke Google Earth Engine menggunakan service account. Layanan ini menyajikan tile MapBiomas untuk Leaflet dan kelas tutupan lahan untuk satu atau banyak titik. Asset yang dipakai adalah MapBiomas Indonesia Collection 4.</p>

<pre><code class="language-python">MAPBIOMAS_ASSET = (
    "projects/mapbiomas-public/assets/indonesia/"
    "lulc/collection4/mapbiomas_indonesia_collection4_coverage_v2"
)

SUMATRA_BOUNDS = [95.0, -6.0, 109.0, 6.0]
</code></pre>

<p>Legenda kelas memetakan <code>class_id</code> ke label, warna, dan tipe. Tipe <code>habitat</code> dipakai untuk hutan, mangrove, lahan basah, padang rumput, badan air, dan area non-vegetasi tertentu. Tipe <code>konflik</code> dipakai untuk perkebunan, pertanian, pertambangan, area perkotaan, dan hutan tanaman. Pemetaan ini adalah keputusan desain, bukan hukum ekologis: satu kelas lahan bisa bernilai berbeda tergantung konteks spesies dan wilayah.</p>

<pre><code class="language-python">MAPBIOMAS_CLASSES = {
    3:  {"label": "Formasi Hutan", "color": "#1f8d49", "tipe": "habitat"},
    5:  {"label": "Mangrove", "color": "#04381d", "tipe": "habitat"},
    9:  {"label": "Hutan Tanaman (HTI)", "color": "#7a5900", "tipe": "konflik"},
    24: {"label": "Area Perkotaan", "color": "#d4271e", "tipe": "konflik"},
    35: {"label": "Kelapa Sawit", "color": "#c71585", "tipe": "konflik"},
    33: {"label": "Badan Air", "color": "#2532e4", "tipe": "habitat"},
}
</code></pre>

<p>Untuk tile, layanan memilih band <code>classification_{year}</code>, memotong citra ke bounding box Sumatra, me-remap nilai kelas menjadi indeks berurutan, lalu meminta <code>getMapId</code>. URL tile disimpan di cache selama satu jam. Cache penting karena pembuatan tile membutuhkan waktu dan kuota GEE.</p>

<pre><code class="language-python">mapbiomas = ee.Image(MAPBIOMAS_ASSET)
band_name = f"classification_{year}"
classification = mapbiomas.select(band_name)

sumatra_geom = ee.Geometry.Rectangle(SUMATRA_BOUNDS)
clipped = classification.clip(sumatra_geom)

class_values = sorted(MAPBIOMAS_CLASSES.keys())
class_colors = [MAPBIOMAS_CLASSES[v]["color"] for v in class_values]
sequential = list(range(len(class_values)))

remapped = clipped.remap(class_values, sequential).toUint8()
map_id_dict = remapped.getMapId({
    "min": 0,
    "max": len(class_values) - 1,
    "palette": class_colors,
})
tile_url = map_id_dict["tile_fetcher"].url_format
</code></pre>

<p>Untuk satu titik, layanan memakai <code>reduceRegion</code> dengan <code>ee.Reducer.first()</code> pada skala 30 meter. Hasilnya adalah nilai kelas di piksel yang mencakup titik tersebut. Jika kelas tidak dikenal, layanan mengembalikan label “Tidak Diketahui” dan tipe <code>unknown</code>. Jika titik di luar cakupan, endpoint mengembalikan <code>class_id: null</code> dan label “Di luar cakupan”.</p>

<p>Script <code>classify_habitat.py</code> memakai layanan ini untuk mengisi kolom <code>land_class_id</code> dan <code>land_class_label</code> pada tabel <code>detections</code> dan <code>conflict_incidents</code>. Untuk konflik, tahun MapBiomas diambil dari kolom <code>tanggal</code> jika berada di antara 1990 dan 2024. Jika tahun konflik lebih besar dari 2024, script memakai 2024 sebagai fallback. Untuk deteksi, script memakai tahun yang diberikan pengguna, default 2022.</p>

<pre><code class="language-python">if tahun_insiden and MIN_MAPBIOMAS_YEAR &lt;= tahun_insiden &lt;= MAX_MAPBIOMAS_YEAR:
    year = tahun_insiden
elif tahun_insiden and tahun_insiden &gt; MAX_MAPBIOMAS_YEAR:
    year = MAX_MAPBIOMAS_YEAR
else:
    year = fallback_year

result = get_pixel_class(gee_url, float(lat), float(lng), year)
class_id = result.get("class_id")
label = result.get("label", "Tidak Diketahui")
tipe = result.get("tipe", "unknown")
</code></pre>

<p>Script memberi jeda 0,5 detik antar titik agar tidak membebani GEE. Ini penting karena kuota Earth Engine bukan tak terbatas. Untuk data besar, sebaiknya gunakan endpoint batch maksimal 50 titik atau proses bertahap, lalu simpan hasilnya agar tidak mengulang panggilan.</p>

<h2>4.4 Clustering Konflik dengan DBSCAN</h2>

<p>DBSCAN mengelompokkan titik berdasarkan kepadatan. Berbeda dari K-Means, DBSCAN tidak membutuhkan jumlah cluster di awal dan dapat menandai titik yang tidak cukup padat sebagai noise. Untuk konflik manusia-satwa, sifat ini berguna karena tidak semua kejadian berada dalam kelompok yang rapat.</p>

<p>Script <code>cluster_conflicts.py</code> mengambil semua titik konflik yang memiliki koordinat, mengubah koordinat ke radian, mengubah <code>eps</code> dari kilometer ke radian, lalu menjalankan <code>DBSCAN</code> dengan <code>metric="haversine"</code>. Metrik Haversine menghitung jarak di permukaan bola, sehingga lebih tepat untuk koordinat lintang/bujur dibanding jarak Euclidean.</p>

<pre><code class="language-python">coords = np.array([[float(r[1]), float(r[2])] for r in rows])
coords_rad = np.radians(coords)
eps_rad = args.eps_km / EARTH_RADIUS_KM

clustering = DBSCAN(
    eps=eps_rad,
    min_samples=args.min_samples,
    metric="haversine",
)
labels = clustering.fit_predict(coords_rad)
</code></pre>

<p>Nilai default <code>eps</code> adalah 2 km dan <code>min_samples</code> adalah 3. Artinya, sebuah titik menjadi bagian dari cluster jika memiliki setidaknya dua tetangga dalam radius 2 km. Nilai ini dapat diubah melalui argumen <code>--eps-km</code> dan <code>--min-samples</code>. Hasil label disimpan ke kolom <code>cluster_id</code>; noise diberi nilai <code>-1</code>.</p>

<pre><code class="language-bash">python scripts/cluster_conflicts.py --eps-km 2.0 --min-samples 3
</code></pre>

<p>Untuk menampilkan cluster di peta, <code>PetaController</code> menghitung pusat cluster sebagai rata-rata koordinat dan radius sebagai jarak terjauh dari pusat ke titik anggota, ditambah padding 20%. Radius minimal 500 meter agar cluster kecil tetap terlihat. Perhitungan jarak memakai Haversine dalam meter. Lingkaran cluster kemudian digambar dengan <code>L.circle</code> dan diberi popup jumlah kejadian.</p>

<pre><code class="language-php">$centerLat = $lats-&gt;avg();
$centerLng = $lngs-&gt;avg();

$maxDist = 0;
foreach ($group as $c) {
    $dist = $this-&gt;haversineDistance(
        $centerLat, $centerLng,
        (float) $c-&gt;lokasi_lat, (float) $c-&gt;lokasi_lng
    );
    $maxDist = max($maxDist, $dist);
}

$radius = max(500, $maxDist * 1.2);
</code></pre>

<p>Perlu dicatat bahwa clustering dilakukan pada tabel <code>conflict_incidents</code>, bukan pada hasil deteksi foto. Deteksi foto tidak memiliki koordinat kecuali diisi manual atau melalui metadata. Karena itu, peta konflik dan peta deteksi adalah dua hal yang berbeda: konflik berasal dari data sekunder, sedangkan deteksi berasal dari foto yang diunggah. Integrasi penuh antara keduanya membutuhkan metadata lokasi yang dapat dipercaya.</p>

<h2>4.5 Integrasi Penyimpanan dan Penanganan Kegagalan</h2>

<p>SIMAKSI memakai pola yang konsisten: kegagalan layanan tambahan tidak boleh menghapus pekerjaan pengguna. Jika Detection API gagal, foto tetap disimpan, record deteksi tetap dibuat, dan halaman hasil menampilkan “tidak teridentifikasi”. Jika GEE gagal, peta tetap menampilkan titik konflik dan habitat tanpa overlay tutupan lahan. Jika legenda GEE gagal, controller memakai legenda minimal yang ditulis di kode.</p>

<p>Cache dipakai di dua tempat. <code>PetaController::fetchGeeTileUrl</code> menyimpan hasil sukses selama 50 menit dengan kunci <code>gee_tile_url_{year}</code>. Hasil gagal tidak di-cache agar pengguna dapat mencoba lagi setelah layanan diperbaiki. Legenda di-cache 24 jam karena jarang berubah. Di sisi GEE Service, tile URL di-cache satu jam. Dua lapis cache ini mengurangi panggilan ke Earth Engine, tetapi juga berarti perubahan di GEE tidak langsung terlihat sampai cache kedaluwarsa.</p>

<p>Logging adalah bagian dari penanganan kegagalan. Laravel mencatat status dan body respons API yang gagal, serta exception koneksi. Detection API mencetak device yang dipakai saat startup dan daftar kelas. GEE Service mencatat inisialisasi Earth Engine dan kegagalan tile. Saat debugging, urutan pemeriksaan yang disarankan adalah: log Laravel, terminal Detection API, terminal GEE Service, lalu basis data.</p>

<table>
<thead><tr><th>Kegagalan</th><th>Dampak</th><th>Perilaku sistem</th></tr></thead>
<tbody>
<tr><td>Detection API mati</td><td>Tidak ada prediksi spesies</td><td>Foto tetap disimpan; hasil “tidak teridentifikasi”; log error</td></tr>
<tr><td>Detection API timeout</td><td>Request tertunda 30 detik</td><td>Laravel menangkap exception; record tetap dibuat</td></tr>
<tr><td>Model checkpoint hilang</td><td>Detection API gagal start</td><td>Pesan FileNotFoundError saat startup; perbaiki path model</td></tr>
<tr><td>GEE Service mati</td><td>Overlay tutupan lahan tidak muncul</td><td>Peta tetap tampil; <code>geeData.available = false</code></td></tr>
<tr><td>Kredensial GEE salah</td><td>Tile dan pixel class gagal</td><td>Error 500 dari GEE Service; Laravel mencatat warning</td></tr>
<tr><td>MySQL mati</td><td>Aplikasi tidak dapat menyimpan/membaca data</td><td>Halaman error; perbaiki koneksi sebelum menguji fitur lain</td></tr>
</tbody>
</table>

<p>Pola ini bukan berarti sistem “tahan segalanya”. Jika basis data mati, aplikasi tetap gagal karena data inti tidak dapat disimpan. Yang dijaga adalah kegagalan layanan tambahan agar tidak memperburuk pengalaman pengguna. Untuk produksi, tambahkan health check, retry dengan backoff, antrean job untuk inferensi berat, dan batas ukuran unggahan di sisi API.</p>

<h2>Ringkasan Modul 4</h2>

<ul>
<li><code>DeteksiController</code> memvalidasi input, menyimpan foto, memanggil Detection API, memilih deteksi dengan confidence tertinggi, lalu menyimpan record.</li>
<li>MegaDetector menyaring objek dengan <code>class_id = 0</code> dan confidence ≥ 0,1; ResNet-50 mengklasifikasi foto utuh dengan ambang unknown 0,5.</li>
<li>GEE Service menyediakan tile MapBiomas dan kelas tutupan lahan; DBSCAN mengelompokkan konflik dengan metrik Haversine.</li>
<li>Kegagalan layanan tambahan ditangani secara graceful: record tetap dibuat, halaman tetap tampil, dan error dicatat di log.</li>
<li>Untuk produksi, layanan masih memerlukan batas ukuran unggahan, sanitasi nama file, normalisasi EXIF, autentikasi, dan health check.</li>
</ul>

<h1 class="module-title">MODUL 5<br><span>IMPLEMENTASI FRONT-END</span></h1>

<h2>5.1 Struktur Layout dan Komponen Blade</h2>

<p>Front-end SIMAKSI dibangun dengan Blade, Tailwind CSS, Alpine.js, dan Leaflet. Tidak ada framework JavaScript berat seperti React atau Vue. Pendekatan ini cocok untuk aplikasi yang halaman-dominan, karena Laravel sudah menangani routing dan data, sementara JavaScript hanya dipakai untuk interaksi lokal seperti dropzone, peta, dan toggle layer.</p>

<p>Layout utama berada di <code>resources/views/layouts/app.blade.php</code>. Layout ini memuat metadata, font, aset Vite, navbar, konten, dan footer. Setiap halaman memakai <code>@extends('layouts.app')</code> dan mengisi <code>@section('content')</code>. Komponen yang dipakai berulang ditempatkan di <code>resources/views/components</code>, misalnya <code>upload-dropzone</code>, <code>result-card</code>, <code>map-container</code>, <code>species-card</code>, dan <code>section-heading</code>.</p>

<pre><code class="language-php">@extends('layouts.app')

@section('title', 'Deteksi Satwa')
@section('meta_description', 'Upload foto camera trap untuk mendeteksi spesies.')

@section('content')
    &lt;section class="bg-forest-900 pt-24 pb-16"&gt;
        &lt;h1&gt;Deteksi Satwa Liar&lt;/h1&gt;
    &lt;/section&gt;

    &lt;section class="py-12 bg-cream-50"&gt;
        &lt;x-upload-dropzone /&gt;
    &lt;/section&gt;
@endsection
</code></pre>

<p>Komponen Blade memakai <code>@props</code> untuk menerima data dengan nilai default. Contoh <code>map-container</code> menerima <code>mapId</code>, <code>center</code>, <code>zoom</code>, <code>height</code>, <code>markers</code>, <code>habitatMarkers</code>, <code>geeData</code>, <code>geeLegend</code>, dan <code>clusterCircles</code>. Dengan default ini, komponen dapat dipakai di halaman hasil deteksi maupun halaman peta tanpa duplikasi kode.</p>

<h2>5.2 Halaman Unggah Foto</h2>

<p>Halaman <code>/deteksi</code> memiliki satu komponen utama: <code>upload-dropzone</code>. Komponen ini menangani klik, seret-lepas, pratinjau, validasi sisi klien, dan status tombol. Formulir mengirim <code>POST</code> ke <code>/deteksi/upload</code> dengan <code>enctype="multipart/form-data"</code> dan token CSRF.</p>

<pre><code class="language-html">&lt;form method="POST" action="{{ url('/deteksi/upload') }}"
      enctype="multipart/form-data" id="upload-form"&gt;
    @csrf

    &lt;div id="dropzone" role="button" tabindex="0"
         aria-label="Upload foto camera trap"&gt;
        &lt;input type="file" name="foto" id="file-input"
               accept="image/jpeg,image/jpg,image/png"
               class="hidden" required&gt;
    &lt;/div&gt;

    @error('foto')
        &lt;div role="alert"&gt;{{ $message }}&lt;/div&gt;
    @enderror

    &lt;button type="submit" id="submit-btn" disabled&gt;
        &lt;span id="btn-text"&gt;Analisis Foto&lt;/span&gt;
    &lt;/button&gt;
&lt;/form&gt;
</code></pre>

<p>JavaScript menambahkan perilaku yang tidak diberikan elemen HTML biasa. Klik pada dropzone membuka dialog file. Tombol Enter atau Spasi juga membuka dialog, sehingga pengguna keyboard tidak terjebak. Event <code>dragenter</code>, <code>dragover</code>, <code>dragleave</code>, dan <code>drop</code> menampilkan overlay “Lepaskan file di sini”. Setelah file dipilih, pratinjau gambar, nama file, dan ukuran file ditampilkan.</p>

<pre><code class="language-javascript">dropzone.addEventListener('click', function () {
    fileInput.click();
});

dropzone.addEventListener('keydown', function (event) {
    if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        fileInput.click();
    }
});

fileInput.addEventListener('change', function () {
    if (fileInput.files.length &gt; 0) {
        const file = fileInput.files[0];
        previewImg.src = URL.createObjectURL(file);
        previewName.textContent = file.name;
        submitBtn.disabled = false;
    }
});
</code></pre>

<p>Validasi sisi klien berguna untuk memberi umpan balik cepat, tetapi bukan pengganti validasi server. Pengguna dapat memodifikasi JavaScript atau mengirim request langsung. Karena itu, <code>DeteksiController</code> tetap memvalidasi tipe, ekstensi, dan ukuran file. Prinsipnya: JavaScript memperbaiki pengalaman, server menjaga keamanan dan integritas data.</p>

<p>Saat formulir dikirim, tombol berubah menjadi status memuat dan tidak dapat diklik lagi. Ini mencegah pengiriman ganda. Jika pengguna ingin mengganti foto, tombol “Ganti Foto” mereset input dan pratinjau. Pesan error dari Laravel ditampilkan di bawah dropzone dengan <code>role="alert"</code> agar pembaca layar dapat membacanya.</p>

<h2>5.3 Halaman Hasil Deteksi</h2>

<p>Halaman hasil berada di <code>/deteksi/hasil/{id}</code>. Controller mengambil record <code>Detection</code> beserta relasi <code>species</code>, lalu mengirim data konflik, statistik, pusat habitat, tile GEE, dan legenda. Halaman ini terdiri dari tiga bagian: foto dan kartu hasil, peta habitat, dan tabel konflik.</p>

<p>Kartu hasil memakai komponen <code>result-card</code> yang menerima nama umum, nama ilmiah, confidence, status konservasi, dan slug. Jika spesies tidak ditemukan, halaman menampilkan pesan “Spesies Tidak Terdeteksi” dengan penjelasan bahwa sistem tidak dapat mengidentifikasi spesies pada foto tersebut. Pesan ini penting agar pengguna tidak mengira sistem rusak.</p>

<pre><code class="language-html">@if ($detection-&gt;species)
    &lt;x-result-card
        :nama="$detection-&gt;species-&gt;nama_umum"
        :nama-ilmiah="$detection-&gt;species-&gt;nama_ilmiah"
        :confidence="$detection-&gt;confidence"
        :status="$detection-&gt;species-&gt;status_konservasi"
        :slug="$detection-&gt;species-&gt;slug"
    /&gt;
@else
    &lt;div class="text-center"&gt;
        &lt;h3&gt;Spesies Tidak Terdeteksi&lt;/h3&gt;
        &lt;p&gt;Sistem tidak dapat mengidentifikasi spesies pada foto ini.&lt;/p&gt;
    &lt;/div&gt;
@endif
</code></pre>

<p>Confidence ditampilkan sebagai persentase dan progress bar. Pengguna perlu melihat angka ini karena model tidak selalu benar. Namun, confidence bukan probabilitas bahwa prediksi benar dalam arti kalibrasi sempurna; ia adalah output softmax. Pada data uji, kalibrasi cukup baik (ECE 0,024), tetapi tetap ada kesalahan berkeyakinan tinggi. Karena itu, antarmuka sebaiknya tidak menampilkan “99% akurat”, melainkan “keyakinan model 99%”.</p>

<p>Bagian peta menampilkan habitat spesies dan titik konflik. Pusat peta diambil dari <code>getHabitatCenter</code> berdasarkan slug spesies, dengan fallback ke Sumatra. Jika spesies tidak ditemukan, bagian peta dan tabel konflik tidak ditampilkan. Jika ada konflik, tiga kartu ringkasan menampilkan total kejadian, lokasi paling sering, dan kejadian terakhir. Tabel di bawahnya menampilkan lokasi, tanggal, deskripsi, dan sumber.</p>

<h2>5.4 Peta Interaktif Leaflet</h2>

<p>Komponen <code>map-container</code> adalah inti visualisasi spasial. Ia membuat peta Leaflet, menambahkan layer OpenStreetMap, layer MapBiomas jika tersedia, marker konflik, marker habitat, dan lingkaran cluster. Peta juga memiliki legenda, slider transparansi, dan tombol toggle layer.</p>

<pre><code class="language-javascript">var map = L.map('{{ $mapId }}').setView(
    [{{ $center['lat'] }}, {{ $center['lng'] }}],
    {{ $zoom }}
);

var osmLayer = L.tileLayer(
    'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
    { maxZoom: 18 }
).addTo(map);

@if ($geeData['available'] ?? false)
    var mapbiomasLayer = L.tileLayer('{!! $geeData['tile_url'] !!}', {
        attribution: '{{ $geeData['attribution'] }}',
        maxZoom: 18,
        opacity: 0.7,
    }).addTo(map);
@endif
</code></pre>

<p>Marker konflik memakai <code>L.divIcon</code> berwarna merah, sedangkan marker habitat berwarna hijau. Popup konflik menampilkan nama lokasi, tanggal, deskripsi, kelas tutupan lahan, dan sumber. Popup habitat menampilkan nama spesies, basis observasi, lokalitas, dan tahun. Warna dan ukuran marker dibuat konsisten agar pengguna dapat membedakan dua jenis titik tanpa membuka popup.</p>

<pre><code class="language-javascript">var conflictIcon = L.divIcon({
    html: '&lt;div style="background:#C1502E;width:12px;height:12px;' +
          'border-radius:50%;border:2px solid #fff;"&gt;&lt;/div&gt;',
    className: '',
    iconSize: [12, 12],
    iconAnchor: [6, 6],
});

markers.forEach(function (m) {
    L.marker([m.lat, m.lng], { icon: conflictIcon })
        .bindPopup(
            '&lt;strong&gt;' + m.nama + '&lt;/strong&gt;&lt;br&gt;' +
            m.tanggal + '&lt;br&gt;' + (m.deskripsi || '')
        )
        .addTo(map);
});
</code></pre>

<p>Cluster DBSCAN digambar sebagai <code>L.circle</code> dengan garis putus-putus dan isi transparan. Radius yang dikirim dari controller sudah dalam meter. Popup menampilkan nomor cluster, jumlah kejadian, dan radius dalam kilometer. Jika tidak ada cluster, bagian ini dilewati. Jika ada marker konflik, peta memanggil <code>fitBounds</code> agar semua titik terlihat, dengan padding 30%.</p>

<pre><code class="language-javascript">clusters.forEach(function (cl) {
    L.circle([cl.center_lat, cl.center_lng], {
        radius: cl.radius,
        color: '#C1502E',
        weight: 2,
        opacity: 0.6,
        fillColor: '#C1502E',
        fillOpacity: 0.1,
        dashArray: '6, 4',
    }).bindPopup(
        'Zona Konflik #' + cl.cluster_id + '&lt;br&gt;' +
        cl.count + ' kejadian dalam radius ' +
        Math.round(cl.radius / 1000 * 10) / 10 + ' km'
    ).addTo(map);
});
</code></pre>

<p>Layer MapBiomas dapat dimatikan tanpa menghapus peta. Tombol toggle memanggil <code>map.removeLayer</code> atau <code>map.addLayer</code>. Slider transparansi memanggil <code>setOpacity</code>. Legenda ditampilkan dalam panel yang dapat dibuka-tutup; kelas dengan tipe <code>unknown</code> tidak ditampilkan. Fitur ini penting karena overlay tutupan lahan bisa menutupi marker jika opasitasnya terlalu tinggi.</p>

<p>Ketika GEE tidak tersedia, komponen tidak menambahkan layer MapBiomas. Halaman peta menampilkan pemberitahuan “Layer MapBiomas Tidak Tersedia” dan menjelaskan cara menjalankan layanan. Ini lebih baik daripada peta kosong atau error JavaScript yang tidak terjelaskan.</p>

<h2>5.5 Ekspor CSV dan Cetak PDF</h2>

<p>Halaman peta menyediakan ekspor CSV melalui route <code>/peta-biomassa/export-csv</code>. Controller memfilter konflik berdasarkan spesies dan tahun, lalu mengalirkan CSV langsung ke browser. Header respons memakai <code>Content-Type: text/csv; charset=UTF-8</code> dan <code>Content-Disposition: attachment</code>. BOM UTF-8 ditambahkan agar karakter Indonesia tampil benar di Excel.</p>

<pre><code class="language-php">$filename = "konflik_satwa_{$year}.csv";

return response()-&gt;stream(function () use ($conflicts) {
    $file = fopen('php://output', 'w');
    fprintf($file, chr(0xEF) . chr(0xBB) . chr(0xBF));

    fputcsv($file, ['No', 'Spesies', 'Lokasi', 'Tanggal', 'Sumber']);

    foreach ($conflicts as $index =&gt; $conflict) {
        fputcsv($file, [
            $index + 1,
            $conflict-&gt;species?-&gt;nama_umum ?? '-',
            $conflict-&gt;lokasi_nama,
            $conflict-&gt;tanggal-&gt;format('Y-m-d'),
            $conflict-&gt;sumber,
        ]);
    }

    fclose($file);
}, 200, [
    'Content-Type' =&gt; 'text/csv; charset=UTF-8',
    'Content-Disposition' =&gt; "attachment; filename=\"{$filename}\"",
]);
</code></pre>

<p>Untuk cetak PDF, halaman hasil memiliki route <code>/deteksi/hasil/{id}/cetak</code> yang membuka layout khusus cetak. Layout ini menyembunyikan navigasi, menyesuaikan ukuran kertas A4, dan menata foto, hasil klasifikasi, statistik konflik, serta tabel dalam format yang mudah dibaca. Pengguna menyimpan PDF melalui dialog cetak browser. Pendekatan ini dipilih karena tidak memerlukan library PDF tambahan dan tetap menghasilkan dokumen yang rapi.</p>

<h2>5.6 Halaman Direktori Spesies</h2>

<p>Halaman <code>/satwa</code> menampilkan daftar 14 spesies dengan pencarian dan filter status konservasi. <code>SatwaController</code> memakai query Eloquent: pencarian pada <code>nama_umum</code> dan <code>nama_ilmiah</code>, filter pada <code>status_konservasi</code>, lalu urut berdasarkan nama umum. Halaman detail <code>/satwa/{slug}</code> menampilkan deskripsi, habitat, ancaman utama, status konservasi, jumlah deteksi sistem, dan jumlah kejadian konflik.</p>

<p>Direktori spesies bukan sekadar katalog. Halaman ini menghubungkan hasil deteksi dengan pengetahuan konservasi. Setelah melihat foto harimau, pengguna dapat membuka profil untuk memahami mengapa spesies itu kritis, di mana habitatnya, dan apa ancaman utamanya. Tautan dari kartu hasil ke profil spesies membuat alur “deteksi → pemahaman → tindakan” tetap dekat.</p>

<h2>Ringkasan Modul 5</h2>

<ul>
<li>Layout Blade dan komponen <code>upload-dropzone</code>, <code>result-card</code>, <code>map-container</code>, serta <code>species-card</code> memisahkan tampilan dari logika controller.</li>
<li>Dropzone mendukung klik, seret-lepas, dan keyboard; validasi klien hanya memperbaiki pengalaman, bukan menggantikan validasi server.</li>
<li>Halaman hasil memisahkan nama spesies, confidence, dan status konservasi agar pengguna tidak menyamakan ketiganya.</li>
<li>Peta Leaflet menampilkan habitat, konflik, dan klaster DBSCAN; jika GEE gagal, layer MapBiomas dilewati tanpa membuat peta kosong.</li>
<li>Ekspor CSV, cetak PDF, dan direktori spesies menghubungkan hasil deteksi dengan tindakan konservasi.</li>
</ul>

<h1 class="module-title">MODUL 6<br><span>PENGUJIAN DAN EVALUASI</span></h1>

<h2>6.1 Pengujian Fungsional Black-Box</h2>

<p>Black-box testing memperlakukan sistem sebagai kotak tertutup. Penguji hanya melihat input dan output, bukan bobot model atau detail internal jaringan saraf. Untuk SIMAKSI, pengujian dibagi menjadi empat lapisan: kontrak API, perilaku classifier, alur end-to-end, dan artefak dataset. Pembagian ini penting karena satu angka akurasi tidak dapat menjawab semua pertanyaan.</p>

<table>
<thead><tr><th>Lapisan</th><th>Jumlah test</th><th>Pertanyaan yang dijawab</th></tr></thead>
<tbody>
<tr><td>Kontrak API</td><td>17</td><td>Apakah API menerima file yang benar, menolak yang salah, dan mengembalikan bentuk respons yang konsisten?</td></tr>
<tr><td>Classifier</td><td>22</td><td>Apakah model memuat 14 kelas, memakai transformasi yang benar, dan menghasilkan prediksi yang masuk akal?</td></tr>
<tr><td>End-to-end</td><td>4</td><td>Apakah alur Laravel → Detection API → hasil berjalan melalui subprocess?</td></tr>
<tr><td>Artefak dataset</td><td>14</td><td>Apakah split, duplikat, dan subset lokasi sesuai dengan klaim laporan?</td></tr>
</tbody>
</table>

<p>Totalnya 57 test black-box baru. Pada pemeriksaan terakhir, seluruh suite proyek mencatat <strong>130 test lulus</strong> dengan satu peringatan. Perintah <code>pytest -m blackbox</code> menjalankan 53 test (tanpa e2e); <code>pytest -m dataset</code> menjalankan 14 test; <code>pytest -m e2e</code> menjalankan 4 test. Test e2e dijalankan terpisah karena membutuhkan subprocess dan model asli, sehingga lebih lambat.</p>

<h3>Contoh skenario kontrak API</h3>
<table>
<thead><tr><th>Skenario</th><th>Input</th><th>Hasil yang diharapkan</th></tr></thead>
<tbody>
<tr><td>File gambar valid</td><td>JPG/PNG dengan tipe <code>image/*</code></td><td>200, <code>num_detections</code> dan <code>detections</code> ada</td></tr>
<tr><td>Bukan gambar</td><td>File teks</td><td>400, pesan “File harus berupa gambar”</td></tr>
<tr><td>Gambar rusak</td><td>Byte acak dengan nama .jpg</td><td>400, pesan “Gagal membaca gambar”</td></tr>
<tr><td>Tidak ada hewan</td><td>Foto lanskap tanpa satwa</td><td>200, <code>num_detections = 0</code></td></tr>
<tr><td>Confidence rendah</td><td>Foto ambigu</td><td>Spesies <code>tidak_teridentifikasi</code></td></tr>
<tr><td>Respons</td><td>Request valid</td><td>Field <code>bbox</code>, <code>detection_confidence</code>, <code>species</code>, <code>classification_confidence</code></td></tr>
</tbody>
</table>

<p>Pengujian kontrak tidak membuktikan model akurat. Ia hanya membuktikan bahwa layanan berperilaku sesuai kesepakatan: menerima input yang benar, menolak input yang salah, dan mengembalikan struktur yang dapat dibaca Laravel. Ini adalah lapisan pertama yang harus lulus sebelum orang berbicara tentang akurasi.</p>

<h3>Pengujian end-to-end</h3>
<p>Empat test e2e menjalankan subprocess dan mengirim foto nyata ke layanan. Hasil smoke test menunjukkan tiga hal yang perlu dicatat. Foto harimau berhasil dikenali sebagai <code>panthera_tigris</code> dengan confidence 0,9997. Foto gajah salah dikenali sebagai <code>capricornis_sumatraensis</code> dengan confidence 0,9644. Foto beruk berisi tiga deteksi, semuanya diberi label <code>macaca_nemestrina</code> dengan confidence 0,9996.</p>

<p>Hasil ini menunjukkan bahwa pipeline berjalan, tetapi juga menunjukkan bahaya confidence tinggi pada prediksi salah. Gajah dan kambing hutan memiliki bentuk tubuh dan latar yang bisa mirip pada sudut tertentu; model tidak hanya salah, tetapi salah dengan yakin. Karena itu, antarmuka harus menyediakan jalur koreksi manusia, dan hasil model tidak boleh dianggap sebagai keputusan final.</p>

<h2>6.2 Pengujian Validasi Model</h2>

<p>Evaluasi model dilakukan pada split test dataset WCS sebanyak 2.347 gambar. Penting untuk ditegaskan: ini adalah split test, bukan data latih. Dataset memiliki 14 kelas dengan jumlah tidak seimbang. Kelas <code>macaca_nemestrina</code> memiliki 545 gambar, sedangkan <code>paguma_larvata</code> hanya 36 gambar. Ketidakseimbangan ini memengaruhi metrik per kelas dan membuat akurasi total perlu dibaca bersama macro F1.</p>

<table>
<thead><tr><th>Split</th><th>Jumlah gambar</th><th>Baris CSV</th><th>Gambar hilang</th></tr></thead>
<tbody>
<tr><td>Train</td><td>10.870</td><td>10.911</td><td>41</td></tr>
<tr><td>Validation</td><td>2.326</td><td>2.333</td><td>7</td></tr>
<tr><td>Test</td><td>2.347</td><td>2.354</td><td>7</td></tr>
</tbody>
</table>

<p>Evaluasi memakai <code>model.eval()</code>, tanpa augmentasi, dan threshold unknown 0,5. Tidak ada augmentasi karena tujuan evaluasi adalah mengukur performa pada gambar apa adanya, bukan memperbaiki hasil dengan variasi buatan. Threshold 0,5 berarti prediksi dengan confidence di bawah 0,5 diubah menjadi <code>tidak_teridentifikasi</code>; prediksi di atas atau sama dengan 0,5 dianggap sebagai jawaban model.</p>

<p>Pada split validation, akurasi adalah 0,8581. Angka ini cocok dengan metadata checkpoint <code>val_acc = 0,8581255374</code>, yang menunjukkan bahwa pipeline evaluasi membaca checkpoint dan data yang sama. Pada split test, akurasi adalah <strong>0,8700</strong> dengan 95% confidence interval 0,8558–0,8830. Macro F1 adalah 0,8316 dengan 95% CI 0,8093–0,8506. Weighted F1 adalah 0,8733. Top-3 accuracy adalah 0,9634, artinya kelas yang benar muncul di tiga prediksi teratas pada 96,34% gambar.</p>

<h2>6.3 Evaluasi Performa Model</h2>

<table>
<thead><tr><th>Metrik</th><th>Nilai</th><th>Cara membaca</th></tr></thead>
<tbody>
<tr><td>Accuracy</td><td>0,8700</td><td>87,00% gambar test diprediksi benar</td></tr>
<tr><td>95% CI accuracy</td><td>0,8558–0,8830</td><td>Rentang ketidakpastian karena sampel terbatas</td></tr>
<tr><td>Macro precision</td><td>0,7988</td><td>Rata-rata presisi per kelas, tanpa mempertimbangkan jumlah sampel</td></tr>
<tr><td>Macro recall</td><td>0,8778</td><td>Rata-rata recall per kelas</td></tr>
<tr><td>Macro F1</td><td>0,8316</td><td>Keseimbangan presisi dan recall per kelas</td></tr>
<tr><td>Weighted F1</td><td>0,8733</td><td>F1 yang mempertimbangkan jumlah sampel per kelas</td></tr>
<tr><td>Top-3 accuracy</td><td>0,9634</td><td>Kelas benar ada di tiga prediksi teratas</td></tr>
<tr><td>Unknown rate</td><td>9,03%</td><td>212 dari 2.347 gambar ditolak karena confidence &lt; 0,5</td></tr>
<tr><td>Coverage</td><td>90,97%</td><td>Gambar yang tidak ditolak</td></tr>
<tr><td>Selective accuracy</td><td>0,9143</td><td>Akurasi pada gambar yang tidak ditolak</td></tr>
<tr><td>Accuracy at threshold</td><td>0,8317</td><td>Akurasi jika gambar unknown dihitung salah</td></tr>
<tr><td>High-confidence errors</td><td>51</td><td>Kesalahan meskipun model sangat yakin</td></tr>
<tr><td>ECE 10-bin</td><td>0,0242</td><td>Selisih rata-rata antara confidence dan akurasi; makin kecil makin baik</td></tr>
<tr><td>Brier multiclass</td><td>0,1877</td><td>Skor kesalahan probabilitas; makin kecil makin baik</td></tr>
</tbody>
</table>

<p>Angka 0,8700 terlihat tinggi, tetapi harus dibaca dengan dua konteks. Pertama, ini adalah akurasi pada split test yang dibagi secara acak per spesies, bukan pada lokasi yang belum pernah dilihat model. Kedua, ada 9,03% gambar yang ditolak sebagai unknown. Jika gambar unknown dihitung salah, akurasi turun menjadi 0,8317. Jika hanya gambar yang dijawab yang dihitung, akurasi naik menjadi 0,9143. Ketiga angka ini bukan kontradiksi; mereka menjawab pertanyaan yang berbeda.</p>

<figure>
<img src="assets/modul/confusion-matrix-test.png" alt="Confusion matrix split test" class="confusion">
<figcaption>Gambar 6.1 Confusion matrix split test. Diagonal utama menunjukkan prediksi benar; sel di luar diagonal menunjukkan kebingungan antar-kelas.</figcaption>
</figure>

<p>Confusion matrix menunjukkan pola yang masuk akal secara visual. Kelas dengan bentuk tubuh khas dan banyak sampel, seperti <em>Argusianus argus</em>, <em>Hystrix brachyura</em>, dan <em>Muntiacus muntjak</em>, memiliki F1 di atas 0,90. Kelas yang sering tertukar adalah <em>Macaca nemestrina</em> dengan <em>Sus scrofa</em> dan <em>Macaca fascicularis</em>. Primata yang bergerak cepat, sering terhalang dedaunan, dan muncul dalam kelompok memang sulit dibedakan dari babi hutan pada foto malam yang buram.</p>

<figure>
<img src="assets/modul/per-kelas-f1.png" alt="F1-score per kelas">
<figcaption>Gambar 6.2 F1-score per kelas pada split test. Warna emas menandai kelas dengan F1 di bawah 80%.</figcaption>
</figure>

<h3>Kebingungan teratas</h3>
<table>
<thead><tr><th>Seharusnya</th><th>Diprediksi sebagai</th><th>Jumlah</th></tr></thead>
<tbody>
<tr><td><em>Macaca nemestrina</em></td><td><em>Sus scrofa</em></td><td>42</td></tr>
<tr><td><em>Macaca nemestrina</em></td><td><em>Macaca fascicularis</em></td><td>41</td></tr>
<tr><td><em>Muntiacus muntjak</em></td><td><em>Sus scrofa</em></td><td>17</td></tr>
<tr><td><em>Muntiacus muntjak</em></td><td><em>Rusa unicolor</em></td><td>13</td></tr>
<tr><td><em>Sus scrofa</em></td><td><em>Macaca nemestrina</em></td><td>9</td></tr>
<tr><td><em>Muntiacus muntjak</em></td><td><em>Martes flavigula</em></td><td>9</td></tr>
<tr><td><em>Macaca nemestrina</em></td><td><em>Argusianus argus</em></td><td>9</td></tr>
<tr><td><em>Argusianus argus</em></td><td><em>Sus scrofa</em></td><td>8</td></tr>
</tbody>
</table>

<p>Kebingungan ini bukan sekadar masalah model. Ia menunjukkan bahwa label dan kualitas gambar perlu diperiksa. Beberapa gambar mungkin berisi lebih dari satu spesies, sehingga label tunggal tidak cukup. Beberapa gambar mungkin gelap atau buram sehingga bahkan pengamat manusia sulit menentukan spesies. Tanpa audit label dan tanpa bounding box ground truth, kita tidak dapat memastikan berapa banyak “kesalahan” model yang sebenarnya adalah kesalahan label.</p>

<p>Kalibrasi model cukup baik: ECE 0,0242 berarti rata-rata confidence tidak jauh dari akurasi. Namun, kalibrasi rata-rata tidak menghapus kesalahan individu. Ada 51 kesalahan berkeyakinan tinggi. Untuk penggunaan konservasi, kesalahan seperti ini lebih berbahaya daripada kesalahan berkeyakinan rendah, karena pengguna cenderung mempercayai angka 0,99. Antarmuka harus mendorong verifikasi manusia untuk keputusan penting.</p>

<h2>6.4 Analisis Error dan Batasan</h2>

<p>Bagian ini adalah bagian yang paling penting untuk kejujuran ilmiah. Model dengan akurasi 87% pada data uji belum tentu siap digunakan di lokasi baru. Ada beberapa bukti yang harus dibaca bersama angka akurasi.</p>

<h3>Split data tidak bersih secara spasial</h3>
<p>Split dibuat secara acak per spesies dengan <code>random.seed(42)</code> dan proporsi 70/15/15. Split tidak dikelompokkan berdasarkan situs, lokasi, atau urutan foto. Akibatnya, 5 dari 5 kode situs muncul di train dan test, 534 dari 554 lokasi test juga ada di train, dan 1.812 dari 2.354 baris test (76,98%) berbagi lokasi dan tanggal dengan train. Hanya 22 gambar test (0,93%) yang berasal dari lokasi yang tidak muncul di train. Artinya, angka 0,8700 terutama mengukur kemampuan model pada lokasi yang sudah dikenal, bukan generalisasi ke situs baru.</p>

<h3>Duplikat eksak</h3>
<p>Audit SHA-256 menemukan 41 grup duplikat eksak yang melibatkan 89 file. Dua puluh lima grup memiliki label yang bertentangan dan melibatkan 54 file. Ada 18 file test yang identik dengan file train; 10 di antaranya memiliki label berbeda. Pada 18 file duplikat, model benar pada 9 file (50,00%). Pada duplikat dengan label sama, model benar 6 dari 8 (75,00%). Pada duplikat dengan label berbeda, model benar 3 dari 10 (30,00%). Sebagai pembanding, gambar non-duplikat mencapai 2.033 dari 2.329 (87,29%).</p>

<p>Duplikat tidak “menggelembungkan” skor secara otomatis; justru kelompok dengan label bertentangan menurunkan performa. Namun, keberadaan duplikat menunjukkan bahwa split tidak bersih dan sebagian label perlu diperbaiki. Untuk klaim generalisasi, duplikat harus dihapus atau dikelompokkan sebelum split dibuat.</p>

<h3>Subset lokasi tak terlihat</h3>
<p>Hanya 22 gambar test yang berasal dari lokasi yang tidak muncul di train. Pada subset ini, model benar 18 gambar (81,82%, Wilson 95% CI 61,48–92,69). Subset mencakup 9 kelas, dengan 2 gambar unknown dan selective accuracy 0,90. Dua kesalahan yang tercatat adalah tapir diprediksi rusa (0,9922) dan tapir diprediksi gajah (0,6613). Angka 81,82% terlihat menjanjikan, tetapi ukuran sampelnya sangat kecil. Subset ini bersifat eksploratif, bukan estimasi generalisasi yang stabil.</p>

<h3>Foto stok di luar domain</h3>
<p>Sebagai uji asap di luar domain camera trap, 14 foto stok diuji. Hanya 5 yang benar (35,71%), 3 menjadi unknown, dan 4 merupakan kesalahan berkeyakinan tinggi. Rata-rata confidence 0,8070. Hasil ini tidak boleh dipakai untuk menyimpulkan akurasi lapangan; foto stok memiliki komposisi, pencahayaan, dan latar yang berbeda dari camera trap. Justru hasil ini menunjukkan bahwa model sensitif terhadap domain dan tidak boleh digunakan pada jenis gambar yang jauh dari data latih tanpa evaluasi ulang.</p>

<h3>Detektor belum diukur secara terpisah</h3>
<p>Belum ada ground truth bounding box dan belum ada dataset gambar kosong yang cukup. Akibatnya, precision, recall, dan false positive rate MegaDetector tidak dapat dihitung. Pengujian end-to-end hanya memastikan pipeline berjalan, bukan bahwa detektor menemukan semua hewan. Jika MegaDetector melewatkan hewan, classifier tidak akan pernah mendapat kesempatan memprediksi spesies. Jika MegaDetector mendeteksi objek palsu, classifier tetap memberi label pada foto yang sama. Evaluasi detektor adalah pekerjaan terpisah yang harus dilakukan.</p>

<h3>Klasifikasi memakai foto utuh</h3>
<p>Karena classifier menerima foto utuh, satu foto dengan beberapa individu atau beberapa spesies hanya menghasilkan satu label. Semua deteksi dalam satu foto juga memakai label yang sama. Untuk camera trap yang umumnya berisi satu individu, ini kompromi yang dapat diterima. Untuk foto dengan induk dan anak, kelompok primata, atau beberapa spesies yang melintas, hasilnya bisa menyesatkan. Solusi jangka panjang adalah melatih classifier pada crop yang benar atau menambahkan model multi-label.</p>

<h3>Batasan teknis layanan</h3>
<ul>
<li>Detection API harus dijalankan dari folder <code>scripts/detection_api</code> karena path model relatif. Ini mudah menimbulkan error saat deployment.</li>
<li>Tidak ada batas ukuran file di API. Batas 10 MB hanya ada di Laravel, sehingga endpoint API yang diekspos langsung dapat disalahgunakan.</li>
<li>Nama file dipakai untuk path sementara; nama yang mengandung karakter path perlu disanitasi.</li>
<li>Orientasi EXIF tidak dinormalisasi, sehingga foto yang diputar kamera dapat masuk ke classifier dalam orientasi salah.</li>
<li>CORS mengizinkan semua origin. Untuk produksi, batasi origin dan tambahkan autentikasi/rate limiting.</li>
<li>Tidak ada mekanisme koreksi manual. Jika model salah, pengguna tidak dapat mengganti label dari antarmuka.</li>
<li>Tujuh gambar test tidak ada di unduhan lokal, sehingga evaluasi dilakukan pada 2.347 gambar yang tersedia, bukan 2.354 baris CSV.</li>
<li>Akurasi training tidak tersedia di checkpoint, sehingga klaim overfitting tidak dapat dibuat secara penuh.</li>
</ul>

<h2>6.5 Kesimpulan dan Rekomendasi</h2>

<p>SIMAKSI berhasil membangun alur end-to-end yang dapat dijalankan: pengguna mengunggah foto, Laravel memvalidasi dan menyimpan, Detection API menjalankan MegaDetector dan ResNet-50, hasil disimpan, dan halaman hasil menampilkan spesies, confidence, peta, serta konteks konflik. Pengujian kontrak API, classifier, e2e, dan artefak dataset seluruhnya lulus pada pemeriksaan terakhir. Ini adalah bukti bahwa sistem bekerja secara fungsional, bukan bukti bahwa model siap untuk semua kondisi lapangan.</p>

<p>Pada data uji internal, akurasi 0,8700 dan macro F1 0,8316 menunjukkan performa yang baik untuk 14 kelas dengan distribusi tidak seimbang. Threshold 0,5 menolak 9,03% gambar, dan pada gambar yang dijawab, akurasi naik menjadi 0,9143. Kalibrasi cukup baik (ECE 0,0242), tetapi masih ada 51 kesalahan berkeyakinan tinggi. Foto stok di luar domain hanya benar 5 dari 14, dan subset lokasi tak terlihat hanya 22 gambar. Semua angka ini harus dibaca bersama, bukan dipilih yang paling menguntungkan.</p>

<h3>Rekomendasi prioritas</h3>
<ol>
<li><strong>Buat split berbasis situs/lokasi.</strong> Kelompokkan gambar berdasarkan situs, lokasi, atau sequence sebelum membagi train/validation/test. Ini akan menghasilkan estimasi generalisasi yang lebih jujur.</li>
<li><strong>Audit dan deduplikasi dataset.</strong> Hapus duplikat eksak, periksa label yang bertentangan, dan dokumentasikan keputusan pelabelan. Jika satu gambar berisi beberapa spesies, gunakan label multi-label atau bounding box per individu.</li>
<li><strong>Ukur detektor secara terpisah.</strong> Siapkan ground truth bounding box dan gambar kosong. Hitung precision, recall, F1, dan false positive rate MegaDetector pada ambang yang berbeda.</li>
<li><strong>Uji classifier pada crop dan foto utuh.</strong> Bandingkan performa keduanya. Jika crop lebih baik, latih ulang classifier dengan crop; jika tidak, pertahankan foto utuh dan dokumentasikan alasannya.</li>
<li><strong>Perbaiki ketahanan layanan.</strong> Tambahkan batas ukuran di API, sanitasi nama file, <code>ImageOps.exif_transpose</code>, autentikasi, rate limiting, dan path model absolut atau berbasis konfigurasi.</li>
<li><strong>Tambahkan koreksi manusia.</strong> Sediakan tombol “koreksi label” dan simpan label koreksi untuk evaluasi serta retraining. Ini juga menghasilkan data berlabel dari penggunaan nyata.</li>
<li><strong>Kalibrasi dan pantau.</strong> Simpan confidence, label prediksi, dan koreksi pengguna. Pantau drift dan kesalahan berkeyakinan tinggi. Gunakan hasil ini untuk menyesuaikan threshold per kelas.</li>
<li><strong>Perluas evaluasi.</strong> Uji pada foto malam, hujan, kabut, individu sebagian tertutup, dan spesies langka. Evaluasi per spesies dan per kondisi, bukan hanya agregat.</li>
</ol>

<p>Dengan perbaikan ini, SIMAKSI dapat bergerak dari prototipe yang berfungsi menjadi alat konservasi yang dapat dipercaya. Tanpa perbaikan ini, angka 87% tetap berguna sebagai bukti kelayakan teknis, tetapi belum cukup untuk mengambil keputusan lapangan secara mandiri.</p>

<h1 class="module-title">DAFTAR PUSTAKA</h1>

<ol class="references">
<li>Beery, S., Morris, D., &amp; Yang, S. (2019). Efficient Pipeline for Camera Trap Image Review. <em>arXiv preprint arXiv:1907.06772</em>.</li>
<li>He, K., Zhang, X., Ren, S., &amp; Sun, J. (2016). Deep Residual Learning for Image Recognition. <em>Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)</em>, 770–778.</li>
<li>Ester, M., Kriegel, H.-P., Sander, J., &amp; Xu, X. (1996). A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise. <em>Proceedings of the Second International Conference on Knowledge Discovery and Data Mining (KDD)</em>, 226–231.</li>
<li>Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., &amp; Moore, R. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. <em>Remote Sensing of Environment</em>, 202, 18–27.</li>
<li>MapBiomas Indonesia. (2024). <em>MapBiomas Indonesia Collection 4: Land Use and Land Cover</em>. Diakses dari asset publik Google Earth Engine.</li>
<li>PytorchWildlife. (2024). <em>MegaDetectorV6 dan utilitas deteksi satwa liar</em>. Dokumentasi proyek PytorchWildlife.</li>
<li>Laravel. (2026). <em>Laravel 13 Documentation</em>. https://laravel.com/docs</li>
<li>FastAPI. (2026). <em>FastAPI Documentation</em>. https://fastapi.tiangolo.com/</li>
<li>PyTorch. (2026). <em>PyTorch Documentation: torchvision models and transforms</em>. https://pytorch.org/vision/</li>
<li>Leaflet. (2026). <em>Leaflet 1.9 Documentation</em>. https://leafletjs.com/</li>
<li>IUCN. (2026). <em>The IUCN Red List of Threatened Species</em>. https://www.iucnredlist.org/</li>
<li>Wildlife Conservation Society. (2024). <em>Camera trap image dataset dan metadata spesies</em>. Digunakan sebagai sumber data evaluasi internal.</li>
</ol>

<h1 class="module-title">LAMPIRAN A<br><span>DAFTAR ENDPOINT DAN KONFIGURASI</span></h1>

<h2>A.1 Endpoint aplikasi Laravel</h2>
<table>
<thead><tr><th>Metode</th><th>Path</th><th>Fungsi</th></tr></thead>
<tbody>
<tr><td>GET</td><td><code>/</code></td><td>Beranda dan statistik ringkas</td></tr>
<tr><td>GET</td><td><code>/satwa</code></td><td>Direktori spesies dengan pencarian dan filter</td></tr>
<tr><td>GET</td><td><code>/satwa/{species}</code></td><td>Profil spesies berdasarkan slug</td></tr>
<tr><td>GET</td><td><code>/deteksi</code></td><td>Halaman unggah foto</td></tr>
<tr><td>POST</td><td><code>/deteksi/upload</code></td><td>Validasi, simpan, panggil API, buat record</td></tr>
<tr><td>GET</td><td><code>/deteksi/hasil/{id}</code></td><td>Hasil deteksi, peta, dan tabel konflik</td></tr>
<tr><td>GET</td><td><code>/deteksi/hasil/{id}/cetak</code></td><td>Halaman cetak ramah PDF</td></tr>
<tr><td>GET</td><td><code>/peta-biomassa</code></td><td>Peta konflik, habitat, dan tutupan lahan</td></tr>
<tr><td>GET</td><td><code>/peta-biomassa/export-csv</code></td><td>Ekspor konflik ke CSV</td></tr>
<tr><td>GET</td><td><code>/tentang</code>, <code>/kontak</code></td><td>Halaman statis</td></tr>
</tbody>
</table>

<h2>A.2 Endpoint Detection API</h2>
<table>
<thead><tr><th>Metode</th><th>Path</th><th>Input</th><th>Output</th></tr></thead>
<tbody>
<tr><td>GET</td><td><code>/</code></td><td>—</td><td>Status, pesan, daftar kelas</td></tr>
<tr><td>POST</td><td><code>/predict</code></td><td><code>multipart/form-data</code>, field <code>file</code></td><td><code>filename</code>, <code>num_detections</code>, <code>detections[]</code></td></tr>
</tbody>
</table>

<h2>A.3 Endpoint GEE Service</h2>
<table>
<thead><tr><th>Metode</th><th>Path</th><th>Parameter</th><th>Fungsi</th></tr></thead>
<tbody>
<tr><td>GET</td><td><code>/</code></td><td>—</td><td>Status layanan</td></tr>
<tr><td>GET</td><td><code>/tile-url</code></td><td><code>year</code> (1990–2024)</td><td>URL tile MapBiomas</td></tr>
<tr><td>GET</td><td><code>/pixel-class</code></td><td><code>lat</code>, <code>lng</code>, <code>year</code></td><td>Kelas tutupan lahan satu titik</td></tr>
<tr><td>GET</td><td><code>/pixel-class-batch</code></td><td><code>coords</code> (maks. 50 titik), <code>year</code></td><td>Kelas banyak titik</td></tr>
<tr><td>GET</td><td><code>/legend</code></td><td>—</td><td>Legenda kelas dan warna</td></tr>
<tr><td>GET</td><td><code>/available-years</code></td><td>—</td><td>Daftar tahun 1990–2024</td></tr>
</tbody>
</table>

<h2>A.4 Variabel lingkungan penting</h2>
<table>
<thead><tr><th>Variabel</th><th>Contoh</th><th>Keterangan</th></tr></thead>
<tbody>
<tr><td><code>APP_URL</code></td><td><code>http://localhost:8000</code></td><td>URL aplikasi Laravel</td></tr>
<tr><td><code>DB_DATABASE</code></td><td><code>SIMAKSI</code></td><td>Nama database MySQL</td></tr>
<tr><td><code>DETECTION_API_URL</code></td><td><code>http://127.0.0.1:8002</code></td><td>URL Detection API; samakan dengan port Uvicorn</td></tr>
<tr><td><code>GEE_API_URL</code></td><td><code>http://127.0.0.1:8003</code></td><td>URL GEE Service</td></tr>
<tr><td><code>GEE_PROJECT_ID</code></td><td><code>your-gcp-project-id</code></td><td>Project Google Cloud yang terdaftar di Earth Engine</td></tr>
<tr><td><code>GEE_SERVICE_ACCOUNT_KEY</code></td><td><code>service-account-key.json</code></td><td>Nama file JSON service account</td></tr>
</tbody>
</table>

<h2>A.5 Perintah menjalankan dan menguji</h2>
<pre><code class="language-bash"># Laravel
php artisan serve

# Detection API
cd scripts/detection_api
python -m uvicorn api:app --port 8002

# GEE Service
cd scripts/gee_service
python -m uvicorn main:app --port 8003

# Clustering konflik
python scripts/cluster_conflicts.py --eps-km 2.0 --min-samples 3

# Klasifikasi tutupan lahan
python scripts/classify_habitat.py --year 2024 --gee-url http://127.0.0.1:8003

# Test
py -3.14 -m pytest -q
py -3.14 -m pytest -q -m blackbox
py -3.14 -m pytest -q -m dataset
py -3.14 -m pytest -q -m e2e
</code></pre>

<h1 class="module-title">LAMPIRAN B<br><span>CHECKLIST PENGUJIAN DAN SERAH TERIMA</span></h1>

<h2>B.1 Checklist lingkungan</h2>
<ul class="checklist">
<li>PHP, Composer, Node.js, npm, MySQL, dan Python dapat dipanggil dari terminal.</li>
<li>Database <code>SIMAKSI</code> dibuat dan migrasi/seeder berhasil.</li>
<li><code>php artisan storage:link</code> sudah dijalankan.</li>
<li>Checkpoint <code>models/best_model.pth</code> ada dan hash-nya sesuai.</li>
<li>File service account GEE ada di folder <code>scripts/gee_service</code>.</li>
<li>Tiga layanan hidup: Laravel 8000, Detection API 8002, GEE Service 8003.</li>
<li>Endpoint <code>/</code> Detection API dan GEE Service merespons.</li>
</ul>

<h2>B.2 Checklist fungsional</h2>
<ul class="checklist">
<li>Unggah JPG valid menampilkan halaman hasil.</li>
<li>Unggah PNG valid menampilkan halaman hasil.</li>
<li>Unggah file teks ditolak dengan pesan validasi.</li>
<li>Unggah file &gt; 10 MB ditolak.</li>
<li>Foto tanpa hewan menghasilkan “tidak teridentifikasi”.</li>
<li>Foto dengan hewan menghasilkan spesies dan confidence.</li>
<li>Jika Detection API dimatikan, aplikasi tidak menampilkan error 500.</li>
<li>Jika GEE Service dimatikan, peta tetap tampil tanpa overlay.</li>
<li>Peta menampilkan marker konflik, marker habitat, dan cluster.</li>
<li>Filter spesies dan tahun mengubah data peta.</li>
<li>Ekspor CSV mengunduh file dengan karakter Indonesia yang benar.</li>
<li>Halaman cetak dapat disimpan sebagai PDF A4.</li>
<li>Pencarian dan filter direktori spesies berfungsi.</li>
</ul>

<h2>B.3 Checklist kualitas dan etika</h2>
<ul class="checklist">
<li>Laporan menyebut akurasi sebagai akurasi split test internal, bukan akurasi lapangan.</li>
<li>Laporan membedakan validation dan test.</li>
<li>Laporan menyebut jumlah gambar yang hilang dan duplikat.</li>
<li>Laporan menyebut bahwa split tidak dikelompokkan berdasarkan situs.</li>
<li>Laporan menyebut bahwa detektor belum diukur dengan ground truth bbox.</li>
<li>Laporan menyebut bahwa foto stok bukan bukti akurasi lapangan.</li>
<li>Laporan menyebut keterbatasan confidence tinggi yang salah.</li>
<li>Rekomendasi menyertakan koreksi manusia dan evaluasi lokasi baru.</li>
</ul>

<div class="end-note">
<p><strong>Catatan akhir.</strong> Modul ini menjelaskan sistem yang benar-benar ada di repositori SIMAKSI. Angka performa diambil dari evaluasi yang tersimpan di <code>docs/assets/dataset-eval</code>. Jika kode, dataset, atau checkpoint berubah, angka dan klaim di Modul 6 harus diperbarui bersama. Dokumen yang baik bukan dokumen yang paling banyak memuji sistem, tetapi dokumen yang membuat pembaca tahu apa yang sudah terbukti dan apa yang belum.</p>
</div>
