# Test Scenarios - Gapura App
## 1. Public Features

| Scenario ID | Feature | Test Scenario | Priority |
|---|---|---|---|
| TS-PUB-001 | Halaman utama | Memastikan halaman utama dapat diakses | High |
| TS-PUB-002 | Daftar UMKM | Memastikan daftar UMKM ditampilkan | High |
| TS-PUB-003 | Pencarian | Mencari UMKM menggunakan kata kunci yang tersedia | High |
| TS-PUB-004 | Pencarian | Mencari UMKM menggunakan kata kunci yang tidak tersedia | Medium |
| TS-PUB-005 | Pencarian | Melakukan pencarian dengan input kosong | Low |
| TS-PUB-006 | Filter kategori | Memilih kategori yang memiliki data UMKM | High |
| TS-PUB-007 | Filter kategori | Memilih kategori yang tidak memiliki hasil, apabila tersedia | Medium |
| TS-PUB-008 | Detail toko | Membuka halaman detail toko | High |
| TS-PUB-009 | Daftar produk | Memastikan produk toko ditampilkan | High |
| TS-PUB-010 | Detail produk | Membuka detail produk | Medium |
| TS-PUB-011 | Pemesanan | Memastikan tombol pemesanan mengarahkan pengguna ke WhatsApp | High |

## 2. Owner Features

| Scenario ID | Feature | Test Scenario | Priority |
|---|---|---|---|
| TS-OWN-001 | Login | Login menggunakan kredensial valid | High |
| TS-OWN-002 | Login | Login menggunakan kredensial tidak valid | High |
| TS-OWN-003 | Login | Login dengan salah satu input kosong | Medium |
| TS-OWN-004 | Membuat toko | Mengirim data toko yang valid | High |
| TS-OWN-005 | Membuat toko | Mengirim data toko dengan input wajib kosong | High |
| TS-OWN-006 | Dashboard | Mengakses dashboard setelah login | High |
| TS-OWN-007 | Profil toko | Menyimpan perubahan profil toko | High |
| TS-OWN-008 | Profil toko | Menguji deskripsi pada batas karakter yang ditentukan | Medium |
| TS-OWN-009 | Status toko | Mengubah status toko menjadi buka atau tutup | Medium |
| TS-OWN-010 | Produk | Menambahkan produk dengan data valid | High |
| TS-OWN-011 | Produk | Menguji validasi input produk | Medium |

## 3. Notes

1. Skenario hanya dijalankan apabila fitur tersedia dan dapat diakses.
2. Expected result harus ditentukan berdasarkan ketentuan atau perilaku aplikasi yang telah dikonfirmasi.
3. Skenario yang memerlukan akun owner menggunakan akun pengujian yang diizinkan.
4. Batas karakter deskripsi toko perlu dikonfirmasi sebelum test case BVA difinalisasi.
5. Skenario yang belum dapat diuji diberi status Not Run atau Blocked pada dokumen hasil.
