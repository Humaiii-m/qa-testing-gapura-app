
# Conclusion

## 1. Summary

Proyek ini melaksanakan pengujian kualitas fungsional aplikasi Gapura App menggunakan metode Black Box Testing dengan teknik Equivalence Partitioning dan Boundary Value Analysis.

Pengujian difokuskan pada dua area utama, yaitu fitur Public dan Owner.

Fitur Public mencakup halaman UMKM, daftar toko, pencarian, filter kategori, detail toko, daftar produk, detail produk, dan pengalihan pemesanan ke WhatsApp.

Fitur Owner mencakup autentikasi, pembuatan toko, dashboard, pengelolaan profil, deskripsi toko, status toko, dan penambahan produk.

Pelaksanaan pengujian manual didokumentasikan melalui test case, test data, test result, bug report, dan screenshot evidence.

## 2. Testing Results

Berdasarkan workbook hasil pengujian, sebanyak 20 test case manual telah dicatat dengan hasil sebagai berikut:

| Status | Total |
|---|---:|
| Passed | 14 |
| Failed | 0 |
| Needs Confirmation | 5 |
| Blocked | 0 |
| Not Run | 1 |
| Total | 20 |

Sebanyak 14 test case tercatat Pass, 5 test case memerlukan konfirmasi lebih lanjut, dan 1 test case belum dijalankan.

Pada pengujian Selenium, terdapat 20 test case yang direncanakan, tetapi seluruhnya masih berstatus Not Run.

Dengan demikian, hasil proyek pada tahap ini terutama menggambarkan pelaksanaan pengujian manual dan belum dapat digunakan untuk menyimpulkan perbandingan efektivitas manual testing dengan Selenium automation testing.

## 3. Main Findings

Beberapa temuan utama dari pengujian adalah:

1. Fitur Public yang diuji, seperti daftar UMKM, pencarian dengan kata kunci yang cocok maupun tidak cocok, filter kategori, detail toko, daftar produk, detail produk, dan pengalihan WhatsApp, tercatat berhasil dijalankan.

2. Pada TC-PUB-005, daftar UMKM tetap ditampilkan ketika pencarian dijalankan dengan input kosong. Perilaku ini masih memerlukan konfirmasi terhadap aturan sistem.

3. Pada proses autentikasi Owner, pengujian Google Sign-In menunjukkan kondisi URL yang mengandung parameter error OAuth. Beberapa skenario autentikasi masih memerlukan konfirmasi.

4. Proses pembuatan toko dan akses dashboard berhasil dilakukan menggunakan akun pengujian.

5. Pada pengelolaan profil toko, ditemukan dua temuan yang didokumentasikan sebagai BUG-001 dan BUG-002. BUG-001 berkaitan dengan penerimaan input bukan URL pada field Lokasi Google Maps dan masih memerlukan konfirmasi requirement. BUG-002 berkaitan dengan URL Shopee yang tidak tersimpan setelah form dibuka ulang.

6. TC-OWN-008 tercatat Pass untuk pengujian batas deskripsi 199, 200, dan 201 karakter. Namun, rincian actual result setiap variasi masih perlu dilengkapi.

7. TC-OWN-009 juga tercatat Pass, tetapi rincian perubahan status sebelum dan sesudah penyimpanan masih perlu dilengkapi.

8. TC-OWN-005 belum dijalankan karena diperlukan akun uji baru atau mekanisme untuk mengulang proses pembuatan toko.

## 4. Recommendations

Berdasarkan hasil pengujian, beberapa rekomendasi perbaikan dan tindak lanjut adalah:

1. Melakukan investigasi terhadap penyimpanan URL Shopee agar data yang valid dapat tersimpan dan ditampilkan kembali.
2. Mengonfirmasi kebutuhan validasi format URL pada field Lokasi Google Maps.
3. Memastikan validasi input dan notifikasi penyimpanan memberikan informasi yang sesuai dengan kondisi aktual.
4. Memeriksa kembali penanganan input kosong pada fitur pencarian.
5. Memeriksa proses autentikasi Google dan penanganan OAuth state.
6. Melengkapi hasil aktual pengujian BVA pada TC-OWN-008.
7. Melengkapi dokumentasi pengujian perubahan status toko pada TC-OWN-009.
8. Melakukan pengujian lanjutan pada TC-OWN-005 dan mengonfirmasi hasil TC-OWN-010.
9. Melaksanakan pengujian otomatis menggunakan Selenium agar dapat dilakukan analisis perbandingan dengan pengujian manual.

## 5. Limitations

Pelaksanaan proyek memiliki beberapa keterbatasan, yaitu:

1. Pengujian dilakukan dari sisi pengguna menggunakan pendekatan Black Box Testing tanpa pemeriksaan source code internal aplikasi.
2. Pengujian manual telah dilakukan, tetapi pengujian otomatis menggunakan Selenium belum dijalankan.
3. Beberapa test case masih memerlukan konfirmasi terhadap requirement dan perilaku sistem.
4. TC-OWN-005 belum dapat dijalankan karena keterbatasan akun atau kondisi pengujian ulang proses pembuatan toko.
5. Dokumentasi actual result pada TC-OWN-008 dan TC-OWN-009 belum lengkap.
6. Temuan BUG-001 masih memerlukan konfirmasi terhadap requirement field Lokasi Google Maps.
7. Informasi hasil wawancara praktisi belum tersedia dalam bahan analisis yang digunakan.
8. Pengujian hanya mencakup fungsi yang dapat diamati dari sisi pengguna dan tidak mencakup pengujian keamanan mendalam, performa skala besar, maupun pemeriksaan infrastruktur internal.

## 6. Final Statement

Berdasarkan pengujian yang telah dilaksanakan, aplikasi Gapura App menunjukkan bahwa sebagian besar fungsi yang diuji secara manual dapat dijalankan sesuai dengan hasil yang diharapkan.

Meskipun demikian, masih terdapat beberapa kondisi yang memerlukan konfirmasi dan investigasi lebih lanjut, khususnya pada proses autentikasi Owner, validasi dan penyimpanan informasi profil toko, serta kelengkapan dokumentasi beberapa test case.

Penggunaan teknik Equivalence Partitioning membantu mengelompokkan data pengujian berdasarkan karakteristik input, sedangkan Boundary Value Analysis digunakan untuk menguji variasi nilai di sekitar batas maksimum deskripsi toko.

Dengan adanya dokumentasi hasil pengujian, evidence, dan temuan yang telah disusun, proyek ini memberikan gambaran mengenai kondisi fungsional aplikasi berdasarkan pengujian yang telah dilakukan.

Namun, kesimpulan akhir mengenai kualitas pengujian secara keseluruhan masih perlu didukung oleh penyelesaian test case yang belum dijalankan, pelaksanaan Selenium Automation Testing, konfirmasi requirement, dan kelengkapan dokumentasi hasil aktual.
