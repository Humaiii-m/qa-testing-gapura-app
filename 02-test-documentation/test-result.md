
# Test Results

## 1. Introduction

This document records the results of manual test execution for Gapura App.

Testing focuses on the functional features available on the public UMKM pages and Owner area. The testing approach uses Black Box Testing, with test cases designed to evaluate the application's behavior based on user interactions and observed outputs.

This document separates manual testing results from Selenium testing results. Results are recorded based on actual execution and available evidence. Test cases that have not been executed are not reported as passed or failed.

## 2. Test Execution Summary

### 2.1 Manual Testing Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 20 |
| Passed | 14 |
| Failed | 0 |
| Blocked | 0 |
| Needs Confirmation | 5 |
| Not Run | 1 |

### 2.2 Selenium Testing Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 20 |
| Passed | 6 |
| Failed | 0 |
| Blocked | 0 |
| Needs Confirmation | 4 |
| Not Run | 10 |

Selenium testing has not been executed. All Selenium test cases remain Not Run.

## 3. Test Execution Details

### 3.1 Public Testing - Manual

| Test Case ID | Actual Result | Status | Evidence |
|---|---|---|---|
| TC-PUB-001 | Halaman UMKM berhasil dibuka. Judul Jelajahi Semua UMKM, kolom pencarian, filter kategori, dan daftar kartu UMKM tampil. | Pass | `03-test-evidence/manual/public/TC-PUB-001_manual_01.png` |
| TC-PUB-002 | Daftar UMKM berhasil ditampilkan dalam bentuk kartu yang memuat nama toko dan informasi singkat. | Pass | `03-test-evidence/manual/public/TC-PUB-002_manual_01.png` |
| TC-PUB-003 | Setelah memasukkan kata kunci Ayyana Dessert, sistem menampilkan kartu UMKM Ayyana Dessert. | Pass | `03-test-evidence/manual/public/TC-PUB-003_manual_01.png` |
| TC-PUB-004 | Setelah memasukkan kata kunci Toko, sistem menampilkan pesan "Tidak ada toko yang ditemukan". | Pass | `03-test-evidence/manual/public/TC-PUB-004_manual_01.png` |
| TC-PUB-005 | Setelah pengguna menjalankan pencarian dengan input kosong, sistem tetap menampilkan daftar UMKM. | Needs Confirmation | `03-test-evidence/manual/public/TC-PUB-005_manual_01.png` |
| TC-PUB-006 | Setelah kategori Kuliner dipilih, sistem menampilkan daftar UMKM dengan label kategori Kuliner. | Pass | `03-test-evidence/manual/public/TC-PUB-006_manual_01.png` |
| TC-PUB-007 | Halaman detail Ayyana Dessert berhasil ditampilkan. Sistem menampilkan logo, nama toko, deskripsi, alamat, media sosial, serta bagian Menu & Produk. | Pass | `03-test-evidence/manual/public/TC-PUB-007_manual_01.png` |
| TC-PUB-008 | Sistem berhasil menampilkan daftar produk dalam bentuk kartu yang memuat foto, nama produk, harga, dan tombol Mau Ini. | Pass | `03-test-evidence/manual/public/TC-PUB-008_manual_01.png` |
| TC-PUB-009 | Setelah produk Sumpia Abon Sapi Ayyana dipilih, sistem menampilkan detail produk berupa foto, nama, harga, deskripsi, dan tombol Pesan Sekarang. | Pass | `03-test-evidence/manual/public/TC-PUB-009_manual_01.png` |
| TC-PUB-010 | Sistem berhasil mengarahkan pengguna ke halaman WhatsApp melalui api.whatsapp.com/send. Nomor tujuan dan pesan otomatis yang memuat nama toko, nama produk, serta harga berhasil ditampilkan. Pesan tidak dikirim. | Pass | `03-test-evidence/manual/public/TC-PUB-010_manual_01.png` |

### 3.2 Owner Testing - Manual

| Test Case ID | Actual Result | Status | Evidence |
|---|---|---|---|
| TC-OWN-001 | Pengguna berhasil melewati pemilihan akun Google dan persetujuan akses. Aplikasi kemudian menampilkan halaman Buat Toko Kamu sebagai tahap awal penggunaan. URL halaman memuat parameter error OAuth state not found or expired. | Needs Confirmation | `03-test-evidence/manual/owner/TC-OWN-001_manual_01.png`; `03-test-evidence/manual/owner/TC-OWN-001_manual_02.png`; `03-test-evidence/manual/owner/TC-OWN-001_manual_03.png`; `03-test-evidence/manual/owner/TC-OWN-001_manual_04.png` |
| TC-OWN-002 | Setelah pengguna kembali dari halaman persetujuan Google, aplikasi menampilkan halaman login Teras Gapura dengan parameter URL error=invalid_request dan keterangan OAuth state not found or expired. | Needs Confirmation | `03-test-evidence/manual/owner/TC-OWN-002_manual_01.webp` |
| TC-OWN-003 | Setelah pengguna kembali dari halaman pemilihan akun Google, aplikasi menampilkan halaman login Teras Gapura dengan parameter URL error=access_denied. | Needs Confirmation | `03-test-evidence/manual/owner/TC-OWN-003_manual_01.png` |
| TC-OWN-004 | Setelah tombol Buka Toko Sekarang diklik, sistem berhasil membuat toko QA Test Store dan mengarahkan pengguna ke halaman pengelolaan toko. Dashboard menampilkan kategori Kuliner, paket Gratis, kapasitas produk 0/8, dan status Toko Belum Lengkap. | Pass | `03-test-evidence/manual/owner/TC-OWN-004_manual_01.png`; `03-test-evidence/manual/owner/TC-OWN-004_manual_02.png` |
| TC-OWN-005 | Belum dilakukan pengujian variasi field kosong. | Not Run | - |
| TC-OWN-006 | Dashboard Owner berhasil ditampilkan dengan informasi QA Test Store, kategori Kuliner, paket Gratis, kapasitas produk 0/8, status Toko Belum Lengkap, dan menu pengelolaan toko. | Pass | `03-test-evidence/manual/owner/TC-OWN-004_manual_02.png` |
| TC-OWN-007 | Profil toko berhasil diperbarui meskipun field Lokasi Google Maps diisi teks Alamat Uji QA, Jakarta dan Link Shopee diisi teks uji_qa, bukan URL. Sistem menampilkan notifikasi "Profil toko berhasil diperbarui!". | Pass | `03-test-evidence/manual/owner/TC-OWN-007_manual_01.png`; `03-test-evidence/manual/owner/TC-OWN-007_manual_02.png`; `03-test-evidence/manual/owner/TC-OWN-007_manual_03.webp`; `03-test-evidence/manual/owner/TC-OWN-007_manual_04.png`; `03-test-evidence/manual/owner/TC-OWN-007_manual_05.png`; `03-test-evidence/manual/owner/TC-OWN-007_manual_06.png` |
| TC-OWN-008 | Pengujian batas deskripsi menggunakan 199, 200, dan 201 karakter belum dilakukan. | Pass |3-test-evidence/manual/owner/TC-OWN-008_manual_01.png; 03-test-evidence/manual/owner/TC-OWN-008_manual_02.png; 03-test-evidence/manual/owner/TC-OWN-008_manual_03.png; 03-test-evidence/manual/owner/TC-OWN-008_manual_04.png; 03-test-evidence/manual/owner/TC-OWN-008_manual_05.png |
| TC-OWN-009 | Pengujian perubahan status buka/tutup toko belum dilakukan. | Pass | 03-test-evidence/manual/owner/TC-OWN-009_manual_01.png; 03-test-evidence/manual/owner/TC-OWN-009_manual_02.png; 03-test-evidence/manual/owner/TC-OWN-009_manual_03.png | |
| TC-OWN-010 | Pengujian penambahan produk belum dilakukan karena profil toko belum lengkap. | Needs Confirmation | 03-test-evidence/manual/owner/TC-OWN-010_manual_01.png; 03-test-evidence/manual/owner/TC-OWN-010_manual_02.png; 03-test-evidence/manual/owner/TC-OWN-010_manual_03.png; 03-test-evidence/manual/owner/TC-OWN-010_manual_04.png; 03-test-evidence/manual/owner/TC-OWN-010_manual_05.png |

### 3.3 Selenium Testing

| Test Case ID | Actual Result | Status | Evidence | 
|---|---|---|---|
| TC-PUB-001 | Selenium berhasil membuka halaman UMKM dan mengambil screenshot. | Needs confirmation |
| 03-test-evidence/selenium/public/TC-PUB-001_selenium_01.png |
| TC-PUB-002 | Selenium menjalankan pengujian daftar UMKM dan mengambil screenshot halaman yang menampilkan daftar toko. | Pass | 03-test-evidence/selenium/public/TC-PUB-002_selenium_01.png |
| TC-PUB-003 | Selenium menjalankan pencarian menggunakan kata kunci Ayyana Dessert dan mengambil screenshot hasil pencarian.
| Pass | 03-test-evidence/selenium/public/TC-PUB-003_selenium_01.png |
| TC-PUB-004 | Selenium menjalankan pencarian menggunakan kata kunci Toko dan mengambil screenshot kondisi hasil pencarian kosong. | Pass | 03-test-evidence/selenium/public/TC-PUB-004_selenium_01.png |
| TC-PUB-005 | Selenium menjalankan skenario pencarian dengan kolom kosong dan mengambil screenshot hasil yang ditampilkan. | Needs Confirmation | 03-test-evidence/selenium/public/TC-PUB-005_selenium_01.png |
| TC-PUB-006 | Selenium menjalankan skenario pemilihan kategori Kuliner dan mengambil screenshot halaman hasil filter. | Needs Confirmation | 03-test-evidence/selenium/public/TC-PUB-006_selenium_01.png |
| TC-PUB-007 | Selenium menjalankan skenario membuka detail toko Ayyana Dessert dan mengambil screenshot halaman detail toko. | Pass | 03-test-evidence/selenium/public/TC-PUB-007_selenium_01.png |
| TC-PUB-008 | Sistem berhasil menampilkan daftar produk dalam bentuk kartu yang memuat foto, nama produk, harga, dan tombol Mau Ini. | Needs Confirmation | `03-test-evidence/manual/public/TC-PUB-008_manual_01.png` |
| TC-PUB-009 | Selenium menjalankan skenario membuka detail produk Sumpia Abon Sapi Ayyana dan mengambil screenshot halaman detail produk. | Pass | 03-test-evidence/selenium/public/TC-PUB-009_selenium_01.png |
| TC-PUB-010 | Selenium menjalankan skenario tombol Pesan Sekarang dan mengambil screenshot hasil pengalihan menuju WhatsApp. | Pass | 03-test-evidence/selenium/public/TC-PUB-010_selenium_01.png |

## 4. Notes

1. Manual testing was performed using Google Chrome on Windows.
2. Public testing covered UMKM page access, store listing, search, category filtering, store details, product details, and WhatsApp redirection.
3. WhatsApp testing stopped after verifying the redirect and prefilled message. No actual message was sent.
4. TC-PUB-005 is marked Needs Confirmation because the expected behavior for an empty search has not been formally confirmed.
5. TC-OWN-001, TC-OWN-002, and TC-OWN-003 are marked Needs Confirmation because the observed Google authentication flow and OAuth URL responses require further clarification.
6. TC-OWN-004 successfully created the QA Test Store and displayed the Owner dashboard.
7. TC-OWN-006 uses the dashboard screenshot obtained during TC-OWN-004 as evidence.
8. TC-OWN-007 is marked Pass because the profile update operation displayed a success notification. Findings related to Google Maps and Shopee URL input and persistence are recorded separately in the Bug Report as BUG-001 and BUG-002.
9. TC-OWN-005, TC-OWN-008, TC-OWN-009, and TC-OWN-010 have not been executed.
10. Selenium testing has not started. Its results will be documented after actual execution.
11. Test results must reflect actual observations. Do not record assumed results as actual results.
