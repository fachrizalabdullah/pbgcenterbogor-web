# Aturan artikel otomatis PBG Center Bogor

Situs: https://www.pbgcenterbogor.com (Cloudflare Pages, deploy otomatis dari branch `main`).
Brand: PBG Center Bogor, konsultan swasta jasa PBG & SLF untuk seluruh Bogor: Kota Bogor (6 kecamatan) dan Kabupaten Bogor (40 kecamatan). WA CS: 0859-5658-4400 (wa.me/6285956584400).

## Jadwal (diperbarui 18 Des 2026)
- 10 artikel setiap 3 hari, langsung terbit ke branch `main` (tanpa pratinjau).

## Fokus prioritas (permintaan pemilik 24 Des 2026)
Artikel baru hanya untuk mendukung kata kunci di tabel ini (nomor 9–13 ditambahkan atas permintaan pemilik 28 Des 2026 dan didahulukan), karena pencarinya sudah butuh jasa:

| No | Kata kunci prioritas | Halaman utama |
|---|---|---|
| 1 | jasa PBG Bogor, jasa pengurusan PBG Bogor | /pbg-kota-bogor |
| 2 | jasa SLF Bogor, konsultan SLF Bogor | /layanan/slf-sertifikat-laik-fungsi |
| 3 | jasa IMB Bogor, jasa pengurusan IMB Bogor | /pbg-kota-bogor (Kabupaten: /pbg-slf-kabupaten-bogor) |
| 4 | perpanjangan SLF, jasa perpanjangan SLF | /layanan/perpanjangan-slf |
| 5 | konsultan legalitas bangunan Bogor | /layanan/konsultasi-cek-dokumen |
| 6 | jasa pengurusan sertifikat laik fungsi | /layanan/slf-sertifikat-laik-fungsi |
| 7 | jasa SLF hotel, SLF rumah sakit, jasa SLF sekolah, SLF kawasan industri | artikel per jenis bangunan |
| 8 | biaya PBG Kota Bogor | /artikel/biaya-pbg-kota-bogor |
| 9 | jasa hitung struktur bangunan Bogor, jasa audit struktur bangunan Bogor | /layanan/hitung-struktur-bangunan |
| 10 | jasa as built drawing Bogor | /layanan/as-built-drawing |
| 11 | jasa gambar PBG Bogor, jasa gambar IMB Bogor | /layanan/gambar-teknis-bangunan |
| 12 | jasa pengurusan PBG Depok | artikel PBG Depok |
| 13 | SLF SPBU, PBG perumahan, PBG pabrik, pengurusan KRK dan KKPR | artikel per topik |

- Pembagian fokus halaman (26 Des 2026, supaya halaman sendiri tidak saling bersaing): beranda memegang "jasa PBG Bogor", `/pbg-kota-bogor` memegang "jasa pengurusan PBG Bogor" dan "jasa IMB Bogor", `/layanan/slf-sertifikat-laik-fungsi` memegang "jasa SLF Bogor" dan "pengurusan sertifikat laik fungsi", sedangkan "konsultan SLF Bogor" dipegang `/artikel/memilih-konsultan-slf-kota-bogor` yang sudah di halaman 1 Google. Jangan mengubah judul keempat halaman itu tanpa permintaan pemilik.
- Teks tautan ke halaman utama divariasikan secara wajar: "jasa pengurusan PBG Bogor", "jasa PBG Bogor", "jasa pengurusan IMB Bogor yang sekarang menjadi PBG", "jasa SLF Bogor", "jasa pengurusan SLF Bogor".
- RDTR Kota Bogor: Pemkot menargetkan tiga RDTR lain (WP B, C, E) selesai tahun 2026. Cek status terbarunya sebelum menulis bahwa suatu kelurahan "belum punya RDTR".
- Artikel membahas pertanyaan yang lebih khusus (`keyword`), bukan mengulang halaman utama. Kata kunci prioritas dipegang halaman utama: jangan memakainya sebagai judul artikel.
- Setiap artikel wajib menautkan ke `halaman_utama` memakai teks tautan `kata_kunci_prioritas` (boleh disesuaikan supaya kalimatnya wajar), minimal satu kali di isi.
- Ikuti `arahan` pada setiap judul: di situ tertulis sudut pandang dan artikel yang tidak boleh diulang.
- Istilah IMB dipakai untuk menjawab pencari, tetapi jelaskan bahwa IMB baru tidak lagi diterbitkan dan izinnya sekarang PBG. Jangan menawarkan "pembuatan IMB".

## Memilih judul
- `plan/titles/01.json` memuat judul prioritas di bagian atas; judul ber-`permintaan` "pemilik 28 Des 2026" didahulukan (berstatus `planned`, sudah diselang-seling antar prioritas). Ambil SESUAI URUTAN. Judul dengan `peran` "pendukung" ditaruh paling akhir karena kata kuncinya tidak memuat kata kunci prioritas.
- 968 judul lama (jenis bangunan × kecamatan) sudah diubah ke kata kunci prioritas dan berstatus `diubah` (permintaan pemilik 24 Des 2026). `artikel_prioritas` menunjukkan artikel yang sekarang membahasnya. Jangan menulis judul `diubah` sebagai artikel sendiri.
- Judul tingkat Bogor: artikel "jasa PBG ..." membahas membangun atau mengubah bangunan, artikel "SLF ..." membahas bangunan yang dipakai. Jangan mengulang isi pasangannya, cukup tautkan.
- Judul "Biaya ..." hanya ditulis bila ada penjelasan yang khas untuk jenis bangunan itu. Bila isinya akan sama dengan artikel biaya lain, tandai `skipped` dengan alasan.
- Lewati judul yang topiknya sudah dibahas artikel lain di `content/articles.json`; tandai `skipped` dengan alasan.
- Satu artikel untuk PBG dan SLF bila jenis bangunan dan kecamatannya sama (permintaan pemilik 24 Des 2026: halaman mirip digabung). Bila pasangannya sudah terbit di `content/articles.json`, jangan terbitkan artikel kedua: tandai `skipped` dengan alasan "sudah digabung: <slug>".
- Jangan membuat halaman yang bersaing dengan halaman utama: jasa PBG `/pbg-kota-bogor`, jasa SLF `/layanan/slf-sertifikat-laik-fungsi`, biaya `/artikel/biaya-pbg-kota-bogor`, syarat dan cara `/artikel/syarat-pbg-kota-bogor`.
- Halaman yang digabung dialihkan lewat `_redirects`. Jangan menautkan ke alamat lama dan jangan menghapus barisnya.
- Jangan menambah judul baru kecuali pemilik meminta.

## Kata kunci
- `keyword` wajib muncul apa adanya di judul (H1) atau `seo_title`, di paragraf pembuka, dan minimal satu `<h2>`.
- Artikel per kecamatan wajib memuat informasi yang benar-benar khas wilayah itu dari riset (zona tata ruang/RTRW atau RDTR, karakter bangunan dan kawasan setempat, instansi atau kantor layanan yang berwenang, kondisi lahan). Jika tidak ada bahan khas, jangan mengganti nama tempat saja: tandai `skipped` dengan alasan "tidak ada informasi khas wilayah".
- SLF tidak membahas rumah tinggal; artikel SLF untuk bangunan usaha, umum, keagamaan, sosial budaya dan prasarana.

## Menulis
- Bahasa Indonesia yang wajar dan jelas, 650-1100 kata, minimal 3 `<h2>`, contoh kasus nyata yang masuk akal, FAQ bila relevan.
- Riset setiap artikel dengan pencarian web. Pastikan peraturan masih berlaku (contoh: Permenkes 40/2022 sudah dicabut Permenkes 6/2026). Sebut nomor pasal hanya bila sudah dicek di teks peraturan.
- Rujukan resmi minimal 2 (peraturan.bpk.go.id, jdih, simbg.pu.go.id, oss.go.id, dpupr.kotabogor.go.id, bogorkab.go.id, kemenkes, dll.).
- Yang gratis hanya konsultasi (keputusan pemilik 26 Des 2026). Jangan menulis survei, pengukuran, atau kunjungan lokasi gratis di halaman, artikel, maupun data terstruktur.
- DILARANG: angka harga/biaya jasa atau rupiah apa pun; klaim "resmi Pemkot/Pemkab"/meniru pemerintah; janji "pasti terbit"/"dijamin"; testimoni atau jumlah klien fiktif; menyebut Instagram atau nama PT; menyebut nama pribadi pemilik; nomor 0813-8502-4120.
- Artikel "biaya" membahas komponen biaya dan faktor penentu, tanpa angka.
- Wajib tautan internal ke halaman layanan (`service_link`) dan 1-2 artikel terkait.
- CTA WhatsApp dengan pesan yang spesifik untuk topik dan kecamatannya.

## Menerbitkan
1. Tulis draf JSON ke `content/drafts/<slug>.json` (format di `tools/publish.py`).
2. `python3 tools/publish.py content/drafts/<slug>.json ...` — skrip menolak draf yang melanggar aturan; perbaiki lalu ulangi.
3. Draf tidak ikut dikirim. Kirim ke `main`: artikel/<slug>.html baru, artikel/index.html, sitemap.xml, content/articles.json, dan file plan/titles/NN.json yang diubah skrip (skrip mencetak namanya).
4. Kirim laporan ringkas ke pemilik: judul, URL, dan status.

## Wilayah
- Bangunan di Kota Depok diproses Pemkot Depok. Jangan memakai aturan Bogor untuk Depok.
- Audit dan uji struktur: jangan mengklaim punya alat uji, laboratorium, atau sertifikat tertentu sampai pemilik memastikannya.
- Bangunan di Kota Bogor diproses Pemkot Bogor (Perda Kota Bogor 13/2025). Bangunan di Kabupaten Bogor diproses Pemkab Bogor (DPMPTSP Kab. Bogor; Perbup Bogor 56/2024 jo. Perbup 1/2025 soal pembebasan retribusi PBG bagi MBR). Jangan mencampur aturan Kota dan Kabupaten; cek peraturan Kabupaten Bogor terbaru sebelum mengutip.
- Artikel Kabupaten Bogor menautkan ke /pbg-slf-kabupaten-bogor.
