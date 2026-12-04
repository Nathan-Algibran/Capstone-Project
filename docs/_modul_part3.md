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
<img src="assets/modul/confusion-matrix-test.png" alt="Confusion matrix split test">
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
<p>Sebagai uji asap di luar domain camera trap, 14 foto stok diuji. Hanya 5 yang benar (35,71%), 3 menjadi unknown, dan 4 merupakan kesalahan berkeyakinan tinggi. Rata-rata confidence 0,8070. Hasil ini tidak boleh dipakai untuk menyimpulkan akurasi lapangan; foto stok memiliki komposisi, pencahayaan, dan latar yang berbeda dari camera trap.Justru hasil ini menunjukkan bahwa model sensitif terhadap domain dan tidak boleh digunakan pada jenis gambar yang jauh dari data latih tanpa evaluasi ulang.</p>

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
