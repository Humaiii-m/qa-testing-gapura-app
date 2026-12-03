# Test Plan

## 1. Introduction

Dokumen Test Plan ini menjelaskan rencana pelaksanaan pengujian kualitas fungsional pada Gapura App.

Pengujian dilakukan untuk memeriksa apakah fungsi-fungsi aplikasi berjalan sesuai dengan perilaku yang diharapkan dari sisi pengguna.

Pengujian menggunakan metode Black Box Testing dengan teknik Equivalence Partitioning dan Boundary Value Analysis. Pelaksanaan pengujian dilakukan secara manual dan otomatis menggunakan Selenium WebDriver pada test case yang sesuai.

Dokumen ini disusun dengan mengadaptasi konsep test planning dan test strategy dari ISO/IEC/IEEE 29119-1:2022. Dokumen ini bukan pernyataan kepatuhan penuh terhadap standar tersebut.

## 2. Testing Objectives

Tujuan pengujian ini adalah:

1. Memeriksa kesesuaian fungsi utama Gapura App dengan perilaku yang diharapkan.
2. Menguji fungsi pencarian, filter, informasi toko, informasi produk, dan pengalihan pemesanan.
3. Menguji fungsi yang tersedia pada sisi pemilik toko (owner).
4. Mengidentifikasi kemungkinan kesalahan pada validasi input.
5. Menerapkan Equivalence Partitioning dan Boundary Value Analysis dalam perancangan test case.
6. Melaksanakan pengujian manual dan otomatis pada test case yang sesuai.
7. Membandingkan hasil pengujian manual dan Selenium.
8. Mendokumentasikan hasil, evidence, dan defect yang ditemukan.
9. Menyusun rekomendasi berdasarkan hasil pengujian.

## 3. Test Scope
### 4.1 In Scope

#### A. Public / Pengunjung
| No. | Feature | Testing Focus |
|---|---|---|
| 1 | Halaman utama | Akses dan tampilan halaman |
| 2 | Daftar UMKM | Pemunculan daftar toko |
| 3 | Pencarian UMKM | Pencarian dengan kata kunci yang tersedia dan tidak tersedia |
| 4 | Filter kategori | Kesesuaian hasil berdasarkan kategori |
| 5 | Detail toko | Penampilan informasi toko |
| 6 | Daftar produk | Penampilan produk pada toko |
| 7 | Detail produk | Penampilan informasi produk |
| 8 | Tombol pemesanan | Pengalihan ke WhatsApp |

#### B. Owner / Pemilik Toko

| No. | Feature | Testing Focus |
|---|---|---|
| 1 | Login | Respons terhadap input kredensial |
| 2 | Membuat toko | Pengiriman dan validasi data toko |
| 3 | Dashboard | Akses dan penampilan informasi dashboard |
| 4 | Melengkapi profil | Penyimpanan perubahan informasi toko |
| 5 | Status toko | Perubahan status buka/tutup |
| 6 | Menambahkan produk | Pengiriman dan validasi data produk |

Fitur edit dan hapus produk hanya dimasukkan apabila keberadaannya telah dikonfirmasi melalui eksplorasi aplikasi.

### 4.2 Out of Scope

1. Pemeriksaan source code internal.
2. Pengujian penetrasi keamanan secara mendalam.
3. Pengujian beban dan performa skala besar.
4. Pengujian server dan infrastruktur internal.
5. Pengujian proses transaksi dan pemenuhan pesanan di WhatsApp.
6. Pengujian fitur yang tidak tersedia atau tidak dapat diakses oleh tim.

## 5. Test Basis

Dasar penyusunan pengujian meliputi:

1. Hasil eksplorasi fitur Gapura App.
2. Informasi dan validasi yang ditampilkan pada antarmuka aplikasi.
3. Perilaku fungsi yang dapat diamati dari sisi pengguna.
4. Ruang lingkup penelitian yang telah ditetapkan.
5. Konsep software testing dari ISO/IEC/IEEE 29119-1:2022.
6. Referensi penelitian terkait Black Box Testing, EP, BVA, dan Selenium.

Apabila aturan validasi suatu input belum diketahui, expected result harus dikonfirmasi terlebih dahulu dan tidak boleh ditentukan berdasarkan asumsi.

## 6. Test Strategy

### 6.1 Testing Method

Metode yang digunakan adalah Black Box Testing. Pengujian dilakukan tanpa memeriksa kode program internal aplikasi.

### 6.2 Test Design Techniques

*A. Equivalence Partitioning (EP)*

Data input dikelompokkan menjadi kelas yang diperkirakan memiliki perilaku sama.

Contoh:
- Input valid.
- Input tidak valid.
- Input kosong, apabila relevan dengan aturan validasi.

*B. Boundary Value Analysis (BVA)*

Pengujian difokuskan pada nilai di sekitar batas minimum dan maksimum suatu input.

Contoh:
Apabila batas maksimal deskripsi toko telah dikonfirmasi sebesar 200 karakter, data uji dapat mencakup:
- 199 karakter.
- 200 karakter.
- 201 karakter.

Nilai tersebut baru digunakan sebagai pengujian batas setelah ketentuan 200 karakter dikonfirmasi.

### 6.3 Testing Approach

*A. Manual Testing*

Penguji menjalankan langkah test case secara langsung melalui browser dan mencatat actual result.

*B. Automation Testing*

Pengujian otomatis menggunakan Selenium WebDriver. Test case yang dipilih dijalankan menggunakan script dengan data uji dan expected result yang sama dengan pengujian manual.

Tidak semua test case harus diotomatisasi. Test case dipilih berdasarkan kestabilan elemen antarmuka, kelayakan otomatisasi, dan ketersediaan akses.

### 6.4 Test Levels and Test Types

| Category | Application |
|---|---|
| Test Level | System Testing pada fungsi yang dapat diakses dari aplikasi |
| Test Type | Functional Testing |
| Test Method | Black Box Testing |
| Test Technique | EP dan BVA |
| Execution Approach | Manual dan Automated Testing |

## 7. Test Environment

| Component | Environment |
|---|---|
| Application | Gapura App |
| Application URL | https://gapuraapp.com/umkm |
| Operating System | Windows |
| Device | Laptop / Desktop |
| Browser | Google Chrome |
| Internet | Koneksi internet aktif |
| Automation Tool | Selenium WebDriver |
| Programming Language | Java, apabila digunakan pada implementasi Selenium |
| Repository | GitHub |

Versi browser, Java, Selenium, WebDriver, dan spesifikasi perangkat dicatat kembali pada saat environment final disiapkan.

## 8. Test Data

Data uji disiapkan berdasarkan kebutuhan masing-masing fitur.

Jenis data yang digunakan meliputi:

1. Data valid.
2. Data tidak valid.
3. Data kosong, jika sesuai dengan aturan input.
4. Data di sekitar batas minimum dan maksimum.
5. Kata kunci pencarian yang menghasilkan data.
6. Kata kunci pencarian yang tidak menghasilkan data.
7. Data akun pengujian yang sah dan diizinkan untuk digunakan.

Data akun dan informasi pribadi tidak boleh dipublikasikan di repository.

## 9. Entry Criteria

Pengujian dapat dimulai apabila:

1. Ruang lingkup pengujian telah disepakati.
2. Fitur yang akan diuji telah diidentifikasi.
3. Test scenario telah disusun.
4. Test case dan expected result telah direview.
5. Data uji telah disiapkan.
6. Aplikasi dapat diakses.
7. Environment pengujian telah disiapkan.
8. Akses akun pengujian tersedia untuk fitur owner yang memerlukannya.

## 10. Exit Criteria

Siklus pengujian dapat dinyatakan selesai apabila:

1. Test case yang telah disetujui sudah dijalankan atau memiliki alasan status belum dijalankan.
2. Actual result dan status setiap test case telah dicatat.
3. Evidence tersedia untuk hasil pengujian yang relevan.
4. Defect yang ditemukan telah didokumentasikan.
5. Hasil manual dan Selenium telah dibandingkan untuk test case yang dijalankan dengan kedua pendekatan.
6. Perbedaan hasil telah ditinjau.
7. Analisis dan rekomendasi telah disusun.
8. Dokumentasi akhir telah direview oleh QA Lead.

Kriteria ini merupakan target penyelesaian proyek, bukan klaim bahwa seluruh hasil pengujian pasti lulus.

## 11. Risk Management

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-01 | Aplikasi tidak dapat diakses | Pengujian tertunda | Periksa kembali akses dan catat waktu kendala |
| R-02 | Akses akun owner terbatas | Fitur owner tidak dapat diuji | Koordinasikan penggunaan akun pengujian |
| R-03 | Aturan validasi tidak diketahui | Expected result tidak akurat | Konfirmasi melalui eksplorasi atau informasi yang tersedia |
| R-04 | Perubahan antarmuka aplikasi | Script Selenium gagal | Periksa locator dan perbarui script |
| R-05 | Koneksi internet tidak stabil | Hasil pengujian terganggu | Catat kondisi koneksi dan ulangi jika diperlukan |
| R-06 | Data uji tidak konsisten | Perbandingan tidak adil | Gunakan test data yang sama untuk manual dan otomatis |
| R-07 | Waktu pengerjaan terbatas | Sebagian test case tidak selesai | Prioritaskan fungsi utama dan validasi input berisiko |

## 12. Test Deliverables

| No. | Deliverable | Document / Location |
|---|---|---|
| 1 | Test Plan | test-plan.md |
| 2 | Test Scenario | test-scenario.md |
| 3 | Test Case | test-case.md |
| 4 | Test Result | test-result.md |
| 5 | Test Evidence | 03-test-evidence/ |
| 6 | Bug Report | 04-bug-report/ |
| 7 | Selenium Test Script | Folder automation yang disepakati |
| 8 | Test Completion Report | Folder 07-final-report/ |

## 13. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| QA Lead | Mengelola perencanaan, ruang lingkup, jadwal, review, dan konsistensi dokumentasi |
| Research & Literature | Menyediakan referensi dan landasan teori |
| Test Design / Analyst | Menyusun scenario, test case, dan test data |
| Test Execution / Functional Tester | Melaksanakan pengujian manual dan otomatis serta mendokumentasikan hasil |

Seluruh anggota berkontribusi dalam review, analisis, dan penyusunan laporan akhir.

## 14. Schedule

Pelaksanaan mengikuti jadwal proyek empat minggu yang telah disepakati.

| Period | Activity | Output |
|---|---|---|
| Week 1 | Research dan Test Planning | Referensi dan Test Plan |
| Week 2 | Test Design dan Environment Setup | Scenario, Test Case, Test Data, Environment |
| Week 3 | Manual dan Automation Execution | Test Result, Evidence, Bug Report |
| Week 4 | Analysis dan Finalization | Perbandingan, rekomendasi, laporan akhir |

Tanggal aktual mengikuti testing-schedule.md.

## 15. Test Metrics

Metrik yang akan digunakan setelah pengujian:

*A. Test Execution Rate*

Jumlah test case yang telah dieksekusi dibagi total test case yang direncanakan, dikalikan 100%.

*B. Pass Rate*

Jumlah test case berstatus Pass dibagi jumlah test case yang telah dieksekusi, dikalikan 100%.

*C. Fail Rate*

Jumlah test case berstatus Fail dibagi jumlah test case yang telah dieksekusi, dikalikan 100%.

*D. Execution Time*

Waktu yang dibutuhkan untuk menjalankan test case secara manual dan otomatis.

*E. Result Consistency*

Perbandingan kesesuaian hasil manual dan Selenium pada test case yang sama.

Status Blocked dan Not Run dilaporkan secara terpisah dan tidak dihitung sebagai Pass.

## 16. References

1. ISO/IEC/IEEE. (2022). ISO/IEC/IEEE 29119-1:2022 — Software and Systems Engineering — Software Testing — Part 1: General Concepts. Second Edition.
2. ISO/IEC/IEEE. (2026). ISO/IEC/IEEE 12207:2026 — Systems and Software Engineering — Software Life Cycle Processes. Second Edition.
3. ISO/IEC. (2024). ISO/IEC 25002:2024 — Systems and Software Engineering — SQuaRE — Quality Model Overview and Usage. First Edition.
4. Referensi jurnal terkait Black Box Testing, Equivalence Partitioning, Boundary Value Analysis, dan Selenium yang didokumentasikan pada journal-references.md.
