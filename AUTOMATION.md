# Aturan artikel otomatis PBG Center Bogor

Situs: https://www.pbgcenterbogor.com (Cloudflare Pages, deploy otomatis dari branch `main`).
Brand: PBG Center Bogor, konsultan swasta jasa PBG & SLF, fokus Kota Bogor. WA CS: 0859-5658-4400 (wa.me/6285956584400).

## Jadwal
- Sampai 8 Januari 2027: 3 artikel per proses (setiap 3 hari).
- Mulai 9 Januari 2027: 5 artikel per proses.
- Sampai 23 Desember 2026 (masa uji 2 minggu): artikel masuk branch `preview` dulu. Pemilik membalas "terbitkan" untuk menggabungkan ke `main`. Setelah itu langsung ke `main`.

## Memilih judul
- Ambil judul berstatus `planned` dari `plan/titles.json`, bergiliran antar `cluster` (slf-bogor, pbg-bogor, slf-hotel, slf-rumah-sakit, slf-bangunan-gedung, harga-pbg, harga-slf).
- Lewati judul yang topiknya sudah dibahas artikel lain di `content/articles.json` (hindari kanibalisasi). Tandai `skipped` dengan alasan.
- Jika judul `planned` tersisa < 15, tambahkan 100 judul baru yang benar-benar berbeda (kota/kab Bogor, fungsi bangunan, tahap proses). Target total sekitar 1000. Jangan memaksakan judul yang mirip.

## Menulis
- Bahasa Indonesia yang wajar dan jelas, 650-1100 kata, minimal 3 `<h2>`, contoh kasus nyata yang masuk akal, FAQ bila relevan.
- Riset setiap artikel dengan pencarian web. Pastikan peraturan masih berlaku (contoh: Permenkes 40/2022 sudah dicabut Permenkes 6/2026). Sebut nomor pasal hanya bila sudah dicek di teks peraturan.
- Rujukan resmi minimal 2 (peraturan.bpk.go.id, jdih, simbg.pu.go.id, oss.go.id, dpupr.kotabogor.go.id, kemenkes, dll.).
- DILARANG: angka harga/biaya jasa atau rupiah apa pun; klaim "resmi Pemkot"/meniru pemerintah; janji "pasti terbit"/"dijamin"; testimoni atau jumlah klien fiktif; menyebut Instagram atau nama PT; nomor 0813-8502-4120.
- Artikel "harga" membahas komponen biaya dan faktor penentu, tanpa angka.
- Wajib tautan internal ke halaman layanan (`service_link` di plan) dan 1-2 artikel terkait.
- CTA WhatsApp dengan pesan yang spesifik untuk topik.

## Menerbitkan
1. Tulis draf JSON ke `content/drafts/<slug>.json` (format di `tools/publish.py`).
2. `python3 tools/publish.py content/drafts/<slug>.json ...` — skrip menolak draf yang melanggar aturan; perbaiki lalu ulangi.
3. Hapus draf yang sudah terbit, commit, push ke `preview` (masa uji) atau `main`.
4. Kirim notifikasi ringkas ke pemilik: judul, URL, dan status.
