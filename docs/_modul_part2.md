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
├── app/
│   ├── Http/Controllers/
│   │   ├── DeteksiController.php
│   │   ├── PetaController.php
│   │   ├── SatwaController.php
│   │   └── PageController.php
│   └── Models/
│       ├── Species.php
│       ├── Detection.php
│       ├── ConflictIncident.php
│       └── HabitatOccurrence.php
├── database/
│   ├── migrations/
│   └── seeders/
├── resources/views/
│   ├── components/
│   │   ├── upload-dropzone.blade.php
│   │   ├── result-card.blade.php
│   │   └── map-container.blade.php
│   ├── layouts/app.blade.php
│   └── pages/
│       ├── home.blade.php
│       ├── deteksi/
│       ├── peta-biomassa.blade.php
│       └── satwa/
├── routes/web.php
├── scripts/
│   ├── detection_api/api.py
│   ├── detection_api/models/best_model.pth
│   ├── gee_service/main.py
│   ├── cluster_conflicts.py
│   └── classify_habitat.py
├── config/services.php
└── public/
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

<p>Endpoint <code>POST /predict</code> memeriksa tipe konten, membaca file ke memori, membuka gambar dengan PIL, dan menyimpannya sementara ke disk karena MegaDetector membutuhkan path. File sementara dihapus di blok <code>finally</code>, sehingga tetap dibersihkan meskipun pipeline gagal. respons akhir berisi nama file, jumlah deteksi, dan daftar deteksi.</p>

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
