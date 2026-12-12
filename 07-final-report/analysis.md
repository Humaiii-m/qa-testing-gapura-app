
# Testing Analysis

## 1. Testing Overview

Pengujian dilakukan terhadap aplikasi Gapura App, khususnya fitur katalog UMKM dan pengelolaan toko oleh Owner.

Proyek ini menggunakan metode Black Box Testing dengan pendekatan Functional Testing. Teknik perancangan data pengujian yang digunakan adalah Equivalence Partitioning (EP) dan Boundary Value Analysis (BVA).

Pelaksanaan pengujian mencakup:

- Manual Testing menggunakan Google Chrome pada sistem operasi Windows.
- Pengujian fitur Public, meliputi halaman UMKM, pencarian, filter kategori, detail toko, produk, dan pengalihan pemesanan ke WhatsApp.
- Pengujian fitur Owner, meliputi login, pembuatan toko, dashboard, pengelolaan profil, deskripsi toko, status toko, dan penambahan produk.
- Pencatatan hasil aktual, status pengujian, serta bukti screenshot.
- Pendokumentasian temuan yang memerlukan konfirmasi lebih lanjut.

Pengujian manual dilakukan oleh Humaidah dan Siti Kusumah pada periode 27 November sampai 5 Desember 2026.

Pengujian otomatis menggunakan Selenium telah direncanakan, tetapi seluruh test case Selenium dalam workbook masih berstatus Not Run.

## 2. Test Execution Summary

### 2.1 Manual Testing

Berdasarkan sheet Test Result pada workbook pengujian, terdapat 20 eksekusi manual dengan rincian berikut.

| Metric | Total |
|---|---:|
| Total Test Cases | 20 |
| Passed | 14 |
| Failed | 0 |
| Blocked | 0 |
| Needs Confirmation | 5 |
| Not Run | 1 |

### 2.2 Results by Testing Area

| Area | Total | Passed | Failed | Needs Confirmation | Not Run |
|---|---:|---:|---:|---:|---:|
| Public | 10 | 9 | 0 | 1 | 0 |
| Owner | 10 | 5 | 0 | 4 | 1 |
| Total | 20 | 14 | 0 | 5 | 1 |

Test case Public yang memerlukan konfirmasi adalah TC-PUB-005, yaitu pencarian dengan input kosong.

Pada area Owner, TC-OWN-001, TC-OWN-002, TC-OWN-003, dan TC-OWN-010 masih memerlukan konfirmasi. TC-OWN-005 belum dijalankan.

### 2.3 Selenium Automation Testing

Sebanyak 20 test case Selenium telah tercantum dalam workbook, terdiri dari 10 test case Public dan 10 test case Owner.

| Metric | Total |
|---|---:|
| Planned Selenium Test Cases | 20 |
| Passed | 0 |
| Failed | 0 |
| Not Run | 20 |

Hasil Selenium tidak dapat dibandingkan secara langsung dengan hasil manual karena pengujian otomatis belum dilaksanakan.

## 3. Defect Analysis

Berdasarkan dokumentasi Bug Report, terdapat dua temuan pada fitur pengelolaan profil toko Owner.

### 3.1 Defects by Severity

| Severity | Total | Findings |
|---|---:|---|
| Critical | 0 | - |
| High | 0 | - |
| Medium | 2 | BUG-001 dan BUG-002 |
| Low | 0 | - |

Klasifikasi Medium pada kedua temuan merupakan penilaian sementara dan masih dapat disesuaikan setelah investigasi lebih lanjut.

BUG-001 masih memerlukan konfirmasi terhadap requirement field Lokasi Google Maps sebelum dapat dipastikan sebagai defect.

BUG-002 menunjukkan masalah persistensi data pada field Link Shopee. URL yang valid tidak ditampilkan kembali setelah profil disimpan dan form dibuka ulang.

### 3.2 Defects by Feature

| Feature | Bug ID | Finding |
|---|---|---|
| Lokasi Google Maps | BUG-001 | Field menerima input teks yang bukan URL dan tetap menyimpannya. |
| Link Shopee | BUG-002 | URL Shopee yang dimasukkan tidak tersimpan setelah form dibuka ulang. |

Kedua temuan berkaitan dengan pengelolaan informasi profil toko pada area Owner dan berasal dari TC-OWN-007.

TC-OWN-007 tetap berstatus Pass pada hasil pengujian. Temuan tersebut dicatat secara terpisah untuk investigasi lebih lanjut.

## 4. Testing Technique Analysis

### 4.1 Equivalence Partitioning

Equivalence Partitioning digunakan dengan membagi data input ke dalam kelompok berdasarkan karakteristik dan kemungkinan perilaku sistem.

Pada proyek ini, pembagian kelas data yang terdokumentasi antara lain:

| Feature | Equivalence Class | Test Data | Observed Result |
|---|---|---|---|
| Pencarian UMKM | Kata kunci cocok | Ayyana Dessert | Sistem menampilkan toko yang sesuai. |
| Pencarian UMKM | Kata kunci tidak cocok | Toko | Sistem menampilkan pesan "Tidak ada toko yang ditemukan". |
| Pencarian UMKM | Input kosong | Kosong | Daftar UMKM tetap tampil setelah Enter; memerlukan konfirmasi. |
| Pembuatan toko | Input valid | QA Test Store | Toko berhasil dibuat. |
| Pembuatan toko | Format slug | qa-test-store | Link toko berhasil dibentuk oleh aplikasi. |
| Kategori | Pilihan tersedia | Kuliner | Kategori berhasil ditampilkan. |
| Deskripsi toko | Input valid | Teks deskripsi 47 karakter | Sistem menerima deskripsi dan penghitung menunjukkan 47/200. |
| Link Shopee | Input bukan URL | uji_qa | Notifikasi berhasil muncul, tetapi data tidak tersimpan setelah form dibuka ulang. |
| Link Shopee | Format URL | https://shopee.co.id/ | URL tidak tersimpan setelah form dibuka ulang. |

Hasil pengujian menunjukkan bahwa data yang berbeda dapat menghasilkan perilaku yang berbeda pada fitur pencarian dan pengelolaan profil.

Pada pencarian, kata kunci yang cocok menghasilkan toko yang sesuai, sedangkan kata kunci yang tidak cocok menghasilkan pesan kondisi kosong.

Pada pengelolaan profil, pengujian Link Shopee menunjukkan bahwa notifikasi keberhasilan penyimpanan belum tentu menjamin data benar-benar tersimpan dan dapat ditampilkan kembali.

### 4.2 Boundary Value Analysis

Boundary Value Analysis digunakan untuk memeriksa perilaku input pada nilai yang berada di sekitar batas maksimum deskripsi toko.

Batas yang diuji adalah 200 karakter, dengan tiga variasi:

| Test Case ID | Field | Boundary Position | Test Data | Status di Test Result |
|---|---|---|---|---|
| TC-OWN-008 | Deskripsi Toko | Boundary - 1 | 199 karakter | Pass |
| TC-OWN-008 | Deskripsi Toko | Boundary | 200 karakter | Pass |
| TC-OWN-008 | Deskripsi Toko | Boundary + 1 | 201 karakter | Pass |

Pengujian dilakukan oleh Siti Kusumah pada 5 Desember 2026.

Berdasarkan Test Result, TC-OWN-008 tercatat Pass untuk rangkaian pengujian tersebut. Namun, rincian perilaku aktual masing-masing variasi belum didokumentasikan secara lengkap karena kolom Actual Result masih berisi placeholder.

Oleh karena itu, belum dapat disimpulkan dari dokumentasi yang tersedia apakah input 201 karakter ditolak, dibatasi, atau ditangani dengan cara lain.

## 5. Comparison with Expected Results

Perbandingan dilakukan dengan melihat expected result dan actual result yang tercatat dalam workbook.

### 5.1 Public Features

Secara umum, hasil pengujian Public menunjukkan bahwa fitur utama yang diuji dapat dijalankan sesuai dengan hasil yang diharapkan.

Temuan yang memerlukan perhatian adalah TC-PUB-005. Ketika kolom pencarian dikosongkan dan tombol Enter ditekan, daftar UMKM tetap ditampilkan. Perilaku tersebut masih memerlukan konfirmasi terhadap aturan pencarian yang seharusnya.

### 5.2 Owner Features

Pada area Owner, proses pembuatan toko dan akses dashboard berhasil dilakukan.

Pada TC-OWN-007, sistem menampilkan notifikasi bahwa profil berhasil diperbarui. Namun, pengujian lanjutan menemukan bahwa URL Shopee yang valid tidak tersimpan setelah form dibuka ulang.

Hal ini menunjukkan pentingnya memeriksa persistensi data, bukan hanya mengandalkan notifikasi keberhasilan.

TC-OWN-001 sampai TC-OWN-003 juga memerlukan konfirmasi karena proses autentikasi menggunakan Google menampilkan kondisi URL yang mengandung parameter error OAuth atau perubahan halaman setelah pengguna kembali dari proses autentikasi.

Pada TC-OWN-010, proses penambahan produk melibatkan penyelesaian profil toko terlebih dahulu karena aplikasi menampilkan pemberitahuan bahwa toko belum lengkap.

### 5.3 Documentation Limitations

Terdapat beberapa hasil yang masih membutuhkan kelengkapan dokumentasi:

1. TC-OWN-008 belum mencantumkan actual result untuk setiap variasi 199, 200, dan 201 karakter.
2. TC-OWN-009 belum mencantumkan kondisi aktual sebelum dan sesudah perubahan status toko.
3. TC-OWN-010 memerlukan konfirmasi terhadap hasil pengujian dan alur penambahan produk.
4. TC-OWN-005 belum dijalankan.
5. Seluruh test case Selenium belum dijalankan.

## 6. Interview Findings

Bagian ini digunakan untuk menghubungkan hasil pengujian dengan informasi dari praktisi atau narasumber yang diwawancarai.

Data wawancara belum tersedia dalam workbook yang digunakan sebagai dasar analisis ini.

Oleh karena itu, belum dapat disimpulkan adanya hubungan antara hasil pengujian dan pendapat praktisi.

Bagian ini perlu dilengkapi setelah transkrip, catatan, atau ringkasan wawancara tersedia.

## 7. Recommendations

Berdasarkan hasil pengujian dan temuan yang telah didokumentasikan, rekomendasi yang dapat diberikan adalah:

1. Melakukan investigasi pada field Link Shopee untuk memastikan URL yang valid dapat disimpan dan ditampilkan kembali setelah form dibuka ulang.
2. Mengonfirmasi requirement field Lokasi Google Maps dan menentukan apakah validasi format URL wajib diterapkan.
3. Memastikan notifikasi keberhasilan penyimpanan hanya ditampilkan ketika proses penyimpanan data benar-benar berhasil.
4. Mengonfirmasi perilaku pencarian ketika pengguna memasukkan input kosong.
5. Memeriksa kembali proses autentikasi Google, khususnya penanganan OAuth state dan kondisi ketika pengguna membatalkan atau kembali dari proses autentikasi.
6. Melengkapi dokumentasi actual result TC-OWN-008 untuk setiap variasi BVA.
7. Melengkapi dokumentasi actual result TC-OWN-009 berdasarkan hasil pengamatan tester.
8. Mengonfirmasi dan mendokumentasikan hasil pengujian TC-OWN-010.
9. Melaksanakan pengujian TC-OWN-005 dengan akun uji yang sesuai.
10. Melanjutkan Selenium Automation Testing agar hasil pengujian manual dan otomatis dapat dibandingkan menggunakan test case yang sama.

Rekomendasi tersebut disusun berdasarkan hasil observasi dan dokumentasi yang tersedia, bukan berdasarkan pemeriksaan source code internal aplikasi.
