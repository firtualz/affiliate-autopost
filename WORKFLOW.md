# Workflow Tools Auto-Post Affiliate AccessTrade

Status per 2026-12-17. Contoh workflow sudah terbukti jalan satu kali.
Tools-nya belum dibangun. Repo GitHub privat dulu saat mulai dibangun.
Pembeli diarahkan memakai Muse untuk menjalankan tools ini.

## Inti alur

1. Pembeli menyiapkan akun AccessTrade publisher dan campaign yang aktif.
2. Muse mengambil produk dari web marketplace aslinya,
   Shopee, Lazada, Tokopedia, Blibli, TikTok Shop.
   Data yang dipakai nama produk, harga, harga diskon, foto, link produk.
   Product feed API AccessTrade jadi cadangan bila halaman produk
   tidak bisa dibaca.
3. Muse memilih produk dengan fokus yang diatur pembeli.
   Dua mode fokus, hanya diskon besar saja, atau kategori barang
   tertentu saja. Keduanya bisa digabung, misalnya kategori dapur
   dengan diskon minimal sekian persen. Ambang diskon dan kategori
   diatur sekali di awal, sesudah itu Muse menyaring sendiri.
4. Muse generate link afiliasi lewat custom link generator AccessTrade.
   Contoh yang sudah jadi atid.me/go/JZn15IwU untuk tumbler Lazada.
5. Muse meracik kartu gambar produk.
   Foto produk besar, badge persen diskon, nama produk,
   harga asli dicoret, harga diskon besar dan jelas.
6. Muse menulis caption singkat, padat, jelas.
   Satu produk satu postingan, link afiliasi di dalam postingan.
7. Posting lewat Buffer ke X dan Threads.
   Telegram lewat bot pembeli sendiri dengan tombol link,
   karena Buffer tidak mendukung Telegram.
8. Jadwal harian diatur di Muse, pembeli tinggal menerima laporan.
9. Laporan berkala berisi postingan yang tayang, klik, dan konversi
   dari dashboard AccessTrade.

## Default saluran

X, Threads, dan Telegram. Tiga itu saja.
Buffer gratis cukup untuk X dan Threads,
slot ketiganya bebas untuk saluran lain pilihan pembeli.

## Yang sudah terbukti 2026-12-17

Akun AccessTrade Firt aktif, media promodiskonharian,
lima campaign terafiliasi Lazada, Blibli, Tokopedia, TikTok Shop, Shopee.
Product feed API ada di dokumentasi resmi.
Custom link generator jalan, link contoh terbentuk.
Posting ke X lewat Buffer terkirim.

## Kendala yang sudah diketahui

Buffer tidak bisa menghapus postingan yang sudah terkirim ke X.
Penghapusan dilakukan manual dari aplikasi X.
Foto produk dari CDN Lazada menolak unduhan langsung.
Foto diambil dari halaman produk marketplace lewat browser,
product feed API AccessTrade jadi cadangan.
Komisi AccessTrade lebih kecil daripada afiliasi langsung marketplace.
Nilai jualnya kemudahan, satu akun membuka banyak marketplace.
Payout minimum Rp100.000 sebulan sesudah komisi disetujui.

## Yang belum dikerjakan

Tools belum dibangun, repo privat belum dibuat.
Akses product feed API perlu kunci dari dashboard pembeli.
Template kartu perlu beberapa variasi supaya tidak monoton.
Panduan pembeli memakai Muse belum ditulis.
Harga jual dan cara distribusi belum diputuskan.
