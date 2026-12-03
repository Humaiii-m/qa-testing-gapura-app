# Test Cases - Gapura App

## 1. Test Case Information

| Item | Description |
|---|---|
| Project | Gapura App Functional Testing |
| Testing Method | Black Box Testing |
| Test Design Technique | EP dan BVA |
| Execution Approach | Manual dan Automation |
| Reference | Test Scenario |

## 2. Public Feature Test Cases

### TC-PUB-001 — Akses Halaman Utama

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-001 |
| Feature | Halaman utama |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Browser dapat digunakan dan koneksi internet tersedia |
| Test Data | URL Gapura App |

*Steps:*
1. Buka Google Chrome.
2. Masukkan URL https://gapuraapp.com/umkm.
3. Tekan Enter.
4. Amati halaman yang ditampilkan.

*Expected Result:*
Halaman Gapura App berhasil dibuka dan elemen utama halaman dapat ditampilkan tanpa kesalahan yang menghalangi akses.

### TC-PUB-002 — Daftar UMKM Ditampilkan

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-002 |
| Feature | Daftar UMKM |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Halaman daftar UMKM dapat diakses |
| Test Data | Data UMKM yang tersedia pada aplikasi |

*Steps:*
1. Buka halaman daftar UMKM.
2. Amati daftar toko yang ditampilkan.
3. Periksa informasi utama setiap toko yang terlihat.

*Expected Result:*
Daftar UMKM ditampilkan dan informasi yang terlihat dapat dibaca serta sesuai dengan data yang ditampilkan aplikasi.

### TC-PUB-003 — Pencarian UMKM dengan Kata Kunci Valid

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-003 |
| Feature | Pencarian UMKM |
| Priority | High |
| Technique | EP |
| Preconditions | Halaman daftar UMKM terbuka dan tersedia toko yang diketahui namanya |
| Test Data | Nama toko yang benar-benar tersedia |

*Steps:*
1. Buka halaman daftar UMKM.
2. Masukkan nama toko yang tersedia ke kolom pencarian.
3. Jalankan pencarian.
4. Amati hasil yang ditampilkan.

*Expected Result:*
Hasil pencarian menampilkan toko yang sesuai dengan kata kunci yang dimasukkan.

### TC-PUB-004 — Pencarian UMKM dengan Kata Kunci Tidak Ditemukan

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-004 |
| Feature | Pencarian UMKM |
| Priority | Medium |
| Technique | EP |
| Preconditions | Halaman daftar UMKM terbuka |
| Test Data | Kata kunci yang dipastikan tidak cocok dengan nama toko yang tersedia |

*Steps:*
1. Buka halaman daftar UMKM.
2. Masukkan kata kunci yang tidak cocok dengan data toko.
3. Jalankan pencarian.
4. Amati hasilnya.

*Expected Result:*
Aplikasi tidak menampilkan toko yang tidak sesuai dengan kata kunci dan memberikan respons yang sesuai untuk kondisi tidak ditemukan.

### TC-PUB-005 — Pencarian dengan Input Kosong

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-005 |
| Feature | Pencarian UMKM |
| Priority | Low |
| Technique | EP |
| Preconditions | Halaman daftar UMKM terbuka |
| Test Data | Kosong |

*Steps:*
1. Buka halaman daftar UMKM.
2. Pastikan kolom pencarian kosong.
3. Jalankan pencarian jika tombol atau mekanismenya tersedia.
4. Amati hasilnya.

*Expected Result:*
Respons aplikasi sesuai dengan perilaku yang ditetapkan untuk pencarian kosong, misalnya menampilkan daftar awal atau tidak menjalankan pencarian.

### TC-PUB-006 — Filter Kategori UMKM

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-006 |
| Feature | Filter kategori |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Halaman daftar UMKM terbuka dan kategori yang dipilih memiliki data |
| Test Data | Kategori yang tersedia pada aplikasi |

*Steps:*
1. Buka halaman daftar UMKM.
2. Pilih salah satu kategori.
3. Amati hasil daftar toko.
4. Periksa kategori dari toko yang ditampilkan.

*Expected Result:*
Daftar UMKM menampilkan data yang sesuai dengan kategori yang dipilih.

### TC-PUB-007 — Membuka Detail Toko

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-008 |
| Feature | Detail toko |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Minimal satu toko tersedia |
| Test Data | Salah satu toko yang tersedia |

*Steps:*
1. Buka daftar UMKM.
2. Pilih salah satu toko.
3. Buka halaman detail toko.
4. Amati informasi toko.

*Expected Result:*
Halaman detail toko dapat dibuka dan informasi toko ditampilkan sesuai data yang tersedia.

### TC-PUB-008 — Melihat Daftar Produk

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-009 |
| Feature | Daftar produk |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Toko yang dipilih memiliki produk |
| Test Data | Toko dengan produk tersedia |

*Steps:*
1. Buka detail toko.
2. Amati bagian daftar produk.
3. Pilih salah satu produk jika tersedia.

*Expected Result:*
Produk yang dimiliki toko ditampilkan dan dapat dipilih untuk melihat detailnya.

### TC-PUB-009 — Membuka Detail Produk

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-010 |
| Feature | Detail produk |
| Priority | Medium |
| Technique | Functional Testing |
| Preconditions | Toko memiliki produk |
| Test Data | Salah satu produk yang tersedia |

*Steps:*
1. Buka detail toko.
2. Pilih salah satu produk.
3. Amati halaman atau informasi detail produk.

*Expected Result:*
Informasi detail produk ditampilkan sesuai data produk yang dipilih.

### TC-PUB-010 — Tombol Pemesanan Mengarah ke WhatsApp

| Field | Description |
|---|---|
| Scenario ID | TS-PUB-011 |
| Feature | Tombol pemesanan |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Toko atau produk memiliki tombol pemesanan dan nomor WhatsApp yang tersedia |
| Test Data | Toko atau produk yang memiliki tombol pemesanan |

*Steps:*
1. Buka detail toko atau produk.
2. Klik tombol pemesanan.
3. Amati halaman atau aplikasi yang terbuka.
4. Periksa tujuan pengalihan jika dapat diamati.

*Expected Result:*
Pengguna diarahkan ke tujuan WhatsApp yang sesuai dengan informasi pemesanan toko.

Pengujian berhenti pada fungsi pengalihan. Proses transaksi di WhatsApp tidak termasuk ruang lingkup.

## 3. Owner Feature Test Cases

### TC-OWN-001 — Login dengan Kredensial Valid

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-001 |
| Feature | Login |
| Priority | High |
| Technique | EP |
| Preconditions | Akun pengujian valid dan diizinkan untuk digunakan |
| Test Data | Username/email dan password valid |

*Steps:*
1. Buka halaman login owner.
2. Masukkan username/email yang valid.
3. Masukkan password yang valid.
4. Klik tombol login.
5. Amati respons aplikasi.

*Expected Result:*
Pengguna berhasil masuk dan diarahkan ke halaman yang sesuai, seperti dashboard.

Catatan: Jangan menyimpan password atau kredensial asli dalam repository.

### TC-OWN-002 — Login dengan Kredensial Tidak Valid

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-002 |
| Feature | Login |
| Priority | High |
| Technique | EP |
| Preconditions | Halaman login dapat diakses |
| Test Data | Username/email atau password yang tidak valid |

*Steps:*
1. Buka halaman login owner.
2. Masukkan kredensial yang tidak valid.
3. Klik tombol login.
4. Amati respons aplikasi.

*Expected Result:*
Aplikasi menolak proses login dan memberikan respons yang sesuai. Pengguna tidak diarahkan ke dashboard.

### TC-OWN-003 — Login dengan Input Kosong

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-003 |
| Feature | Login |
| Priority | Medium |
| Technique | EP |
| Preconditions | Halaman login dapat diakses |
| Test Data | Username/email kosong dan/atau password kosong |

*Steps:*
1. Buka halaman login.
2. Biarkan salah satu atau seluruh input kosong.
3. Klik tombol login.
4. Amati respons aplikasi.

*Expected Result:*
Aplikasi menangani input kosong sesuai aturan validasi dan tidak memberikan akses login yang tidak sah.

### TC-OWN-004 — Membuat Toko dengan Data Valid

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-004 |
| Feature | Membuat toko |
| Priority | High |
| Technique | EP |
| Preconditions | Halaman pembuatan toko dapat diakses |
| Test Data | Nama toko, link toko, kategori, dan nomor WhatsApp yang valid |

*Steps:*
1. Buka halaman pembuatan toko.
2. Isi nama toko.
3. Isi link toko.
4. Pilih kategori.
5. Masukkan nomor WhatsApp.
6. Kirim formulir.
7. Amati respons aplikasi.

*Expected Result:*
Data toko diterima dan diproses sesuai ketentuan aplikasi.

### TC-OWN-005 — Membuat Toko dengan Input Wajib Kosong

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-005 |
| Feature | Membuat toko |
| Priority | High |
| Technique | EP |
| Preconditions | Halaman pembuatan toko dapat diakses |
| Test Data | Salah satu field wajib dibiarkan kosong |

*Steps:*
1. Buka halaman pembuatan toko.
2. Isi data selain satu field wajib yang dipilih.
3. Biarkan field tersebut kosong.
4. Kirim formulir.
5. Amati respons aplikasi.

*Expected Result:*
Aplikasi menangani input wajib yang kosong sesuai aturan validasi dan tidak menyimpan data yang tidak memenuhi ketentuan.

### TC-OWN-006 — Menyimpan Perubahan Profil Toko

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-007 |
| Feature | Profil toko |
| Priority | High |
| Technique | Functional Testing |
| Preconditions | Owner berhasil login dan memiliki akses ke profil toko |
| Test Data | Perubahan data profil yang valid |

*Steps:*
1. Login menggunakan akun pengujian.
2. Buka menu profil toko.
3. Ubah salah satu informasi yang dapat diedit.
4. Simpan perubahan.
5. Periksa informasi setelah penyimpanan.

*Expected Result:*
Perubahan berhasil disimpan dan informasi yang ditampilkan sesuai dengan data baru.

### TC-OWN-007 — Menguji Batas Karakter Deskripsi Toko

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-008 |
| Feature | Deskripsi toko |
| Priority | Medium |
| Technique | BVA |
| Preconditions | Owner berhasil login dan dapat mengedit profil |
| Test Data | 199, 200, dan 201 karakter, setelah batas maksimal 200 dikonfirmasi |

*Steps:*
1. Buka menu edit profil toko.
2. Masukkan deskripsi sepanjang 199 karakter.
3. Simpan dan amati respons.
4. Ulangi dengan deskripsi sepanjang 200 karakter.
5. Ulangi dengan deskripsi sepanjang 201 karakter.
6. Catat hasil masing-masing pengujian.

*Expected Result:*
Jika batas maksimum 200 karakter telah dikonfirmasi:
- 199 karakter: diterima.
- 200 karakter: diterima.
- 201 karakter: ditolak atau dibatasi sesuai mekanisme aplikasi.

### TC-OWN-008 — Mengubah Status Toko

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-009 |
| Feature | Status toko |
| Priority | Medium |
| Technique | Functional Testing |
| Preconditions | Owner berhasil login |
| Test Data | Status buka dan tutup |

*Steps:*
1. Buka dashboard atau menu profil toko.
2. Ubah status toko menjadi buka.
3. Simpan perubahan jika diperlukan.
4. Periksa status yang ditampilkan.
5. Ulangi dengan status tutup.

*Expected Result:*
Status toko berubah sesuai pilihan dan perubahan ditampilkan secara konsisten.

### TC-OWN-009 — Menambahkan Produk dengan Data Valid

| Field | Description |
|---|---|
| Scenario ID | TS-OWN-010 |
| Feature | Menambahkan produk |
| Priority | High |
| Technique | EP |
| Preconditions | Owner berhasil login dan menu tambah produk tersedia |
| Test Data | Data produk valid sesuai field yang tersedia |

*Steps:*
1. Buka menu pengelolaan produk.
2. Pilih tambah produk.
3. Isi seluruh field yang diwajibkan.
4. Kirim formulir.
5. Periksa hasil penyimpanan.

*Expected Result:*
Produk berhasil ditambahkan dan ditampilkan sesuai ketentuan aplikasi.

## 4. Test Case Execution Record

Hasil pengujian tidak diisi pada tahap perancangan.

| Test Case ID | Actual Result | Manual Status | Selenium Status | Evidence |
|---|---|---|---|---|
| TC-PUB-001 | - | Not Run | Not Run | - |
| TC-PUB-002 | - | Not Run | Not Run | - |
| TC-PUB-003 | - | Not Run | Not Run | - |
| TC-PUB-004 | - | Not Run | Not Run | - |
| TC-PUB-005 | - | Not Run | Not Run | - |
| TC-PUB-006 | - | Not Run | Not Run | - |
| TC-PUB-007 | - | Not Run | Not Run | - |
| TC-PUB-008 | - | Not Run | Not Run | - |
| TC-PUB-009 | - | Not Run | Not Run | - |
| TC-PUB-010 | - | Not Run | Not Run | - |
| TC-OWN-001 | - | Not Run | Not Run | - |
| TC-OWN-002 | - | Not Run | Not Run | - |
| TC-OWN-003 | - | Not Run | Not Run | - |
| TC-OWN-004 | - | Not Run | Not Run | - |
| TC-OWN-005 | - | Not Run | Not Run | - |
| TC-OWN-006 | - | Not Run | Not Run | - |
| TC-OWN-007 | - | Not Run | Not Run | - |
| TC-OWN-008 | - | Not Run | Not Run | - |
| TC-OWN-009 | - | Not Run | Not Run | - |

## 5. Notes

1. Test case harus direview sebelum dieksekusi.
2. Data uji yang sama digunakan untuk manual dan Selenium apabila test case tersebut dipilih untuk otomatisasi.
3. Actual result diisi berdasarkan hasil nyata.
4. Status Pass, Fail, Blocked, dan Not Run harus digunakan secara konsisten.
5. Jika expected result belum dapat dipastikan, test case harus diklarifikasi sebelum dinyatakan siap diuji.
