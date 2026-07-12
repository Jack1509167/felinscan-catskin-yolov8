# FelinScan — Deteksi Penyakit Kulit Kucing (YOLOv8)

Website Flask untuk mendeteksi indikasi penyakit kulit pada kucing dari foto,
menggunakan model deteksi objek **YOLOv8** (`best.pt`) dengan 6 kelas:

- Demodicosis
- Dermatitis
- Alergi Kutu (Flea Allergy)
- Infeksi Jamur (Fungus)
- Kurap (Ringworm)
- Skabies (Scabies)

## Struktur halaman

- **Beranda** (`/`) — hero, cara kerja, ringkasan 6 kondisi
- **Tentang** (`/tentang`) — penjelasan arsitektur YOLOv8, alur inferensi, dan basis pengetahuan lengkap tiap penyakit (gejala + perawatan awal)
- **Fitur** (`/fitur`) — dua cara memasukkan foto (**Unggah Foto** atau **Kamera Langsung**), atur ambang keyakinan, jalankan deteksi, lihat hasil dengan bounding box

### Tentang mode Kamera Langsung

Mode kamera menggunakan `getUserMedia` bawaan browser untuk membuka kamera
perangkat (diprioritaskan kamera belakang di HP), lalu foto yang diambil
dikonversi menjadi file dan dikirim ke server persis seperti mode unggah.
Tidak ada gambar yang terkirim sebelum tombol **Jalankan Deteksi** ditekan.

> **Penting:** browser hanya mengizinkan akses kamera pada `localhost`
> atau alamat **HTTPS**. Jika Anda mengakses website ini lewat alamat IP
> biasa (mis. `http://192.168.x.x:5000`) dari HP/perangkat lain, kamera
> mungkin diblokir browser — gunakan `localhost`, atau pasang sertifikat
> HTTPS (mis. lewat `flask run --cert=adhoc` atau reverse proxy) untuk
> mengaksesnya dari perangkat lain di jaringan yang sama.

## Cara menjalankan secara lokal

1. **Buat virtual environment (disarankan):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Pastikan file model ada** di root folder ini dengan nama `best.pt`
   (sudah disertakan).

4. **Jalankan server:**
   ```bash
   python app.py
   ```

5. Buka browser ke `http://localhost:5000`

> Percobaan pertama akan sedikit lebih lama karena model dimuat ke memori.
> Jika komputer memiliki GPU CUDA, `ultralytics` akan otomatis memanfaatkannya.

## Struktur folder

```
catskin/
├── app.py                  # Server Flask + logika inferensi YOLOv8
├── disease_data.py         # Data gejala & rekomendasi 6 penyakit
├── best.pt                 # Model YOLOv8 (disertakan)
├── requirements.txt
├── templates/
│   ├── base.html            # Layout + navbar/footer
│   ├── index.html           # Beranda
│   ├── about.html           # Tentang
│   ├── feature.html         # Fitur deteksi + hasil
│   └── icons/               # Ikon SVG tiap penyakit
└── static/
    ├── css/style.css        # Desain (tema klinik hijau sage + aksen amber)
    ├── js/main.js            # Pratinjau unggah, drag & drop, slider
    ├── uploads/               # Foto asli yang diunggah pengguna (runtime)
    └── results/               # Hasil gambar dengan bounding box (runtime)
```

## Hosting agar bisa diakses dari HP mana pun

Website ini adalah aplikasi Flask biasa (bukan situs statis) karena harus
menjalankan model YOLOv8 di server. Artinya perlu **hosting yang mendukung
backend Python**, bukan hosting statis seperti untuk HTML biasa. Beberapa
opsi termudah, dari yang paling gampang:

### 1. Hugging Face Spaces (gratis, paling gampang untuk demo ML)
1. Buat akun di huggingface.co → **New Space** → pilih SDK **Docker**.
2. Upload seluruh isi folder ini (termasuk `Dockerfile` dan `best.pt`) ke repo Space tersebut.
3. Space akan otomatis build dan memberi URL publik ber-HTTPS, misalnya `https://username-felinscan.hf.space`.
4. Selesai — bisa dibuka dan dipakai kameranya dari HP mana pun.

### 2. Render / Railway (gratis/berbayar murah, mendukung Docker & Procfile)
1. Push folder ini ke repository GitHub.
2. Di Render/Railway, pilih **New Web Service** dari repo tersebut — kedua
   platform ini otomatis mendeteksi `Dockerfile` (atau `Procfile`).
3. Deploy, lalu Anda akan mendapat URL publik ber-HTTPS otomatis.

### 3. VPS sendiri (DigitalOcean, AWS, dsb.)
1. `docker build -t felinscan .` lalu `docker run -p 80:7860 felinscan`,
   atau jalankan langsung dengan `gunicorn` (lihat `Procfile`).
2. Pasang HTTPS dengan reverse proxy (nginx + Let's Encrypt/Certbot) —
   **wajib** kalau ingin fitur kamera langsung berfungsi dari perangkat lain.

> **Kenapa harus HTTPS?** Browser hanya mengizinkan akses kamera
> (`getUserMedia`) di halaman `localhost` atau HTTPS. Tanpa HTTPS, semua
> fitur lain tetap jalan normal, hanya mode Kamera Langsung yang akan
> diblokir browser saat diakses dari perangkat lain.

> **Catatan resource:** `ultralytics`/`torch` cukup besar untuk diinstall
> (~1–2 GB image Docker). Pastikan paket hosting yang dipilih punya kuota
> memori minimal ±1 GB agar proses build & inferensi berjalan lancar.

## Catatan penting

FelinScan adalah alat bantu **skrining awal**, bukan pengganti diagnosis
dokter hewan. Akurasi deteksi bergantung pada kualitas dataset pelatihan
model, kualitas foto, pencahayaan, dan sudut pengambilan gambar.

## Mengganti gambar informasi

Halaman ini menggunakan ikon SVG kustom (bukan foto berhak cipta) sebagai
elemen informasi visual di kartu tiap penyakit. Jika Anda memiliki foto
klinis asli (dengan izin/lisensi yang sesuai) untuk tiap kondisi, Anda bisa
menambahkannya di `static/img/` dan menampilkannya di `templates/about.html`
atau `templates/index.html` menggantikan/menambah ikon yang ada.
