---
name: affiliate-autopost
description: Jalankan workflow harian auto-post affiliate AccessTrade. Ambil produk diskon dari marketplace, generate link afiliasi, buat kartu gambar dan caption, posting ke X dan Threads lewat Buffer serta Telegram lewat bot, lalu catat log dan laporkan.
---

# Auto-post affiliate AccessTrade

Kamu menjalankan tools ini untuk pemilik akun. Baca config.json dulu.
Kalau belum ada, salin config.example.json lalu tanyakan fokusnya,
diskon besar saja, kategori tertentu saja, atau gabungan keduanya.

Sebelum membuat caption, kartu, atau teks apa pun, baca skill antislop
di folder skills repo ini. Intinya skills/antislop/SKILL.md, lalu yang
sesuai pekerjaanmu. Caption memakai antislop-copywriting, kartu gambar
memakai antislop-ui, suara tulisan memakai antislop-human, dan mengubah
script memakai antislop-code. Caption promo tetap gaya deal scanner,
hook harga dan rasa buru-buru, tapi antislop menjaga hook dan kalimatnya
bervariasi tiap postingan supaya tidak terasa template bot. Jangan
memakai pola label titik dua yang seragam, jangan bold berlebihan.

## Persiapan sekali saja

Pemilik menyiapkan akun AccessTrade publisher dengan campaign marketplace
yang aktif, akun Buffer yang terhubung ke X dan Threads, dan bot Telegram
yang jadi admin channel. API key Buffer dan token bot disimpan sebagai
environment, BUFFER_API_KEY dan TELEGRAM_BOT_TOKEN. Jangan pernah menulis
keduanya di file, log, atau chat.

Jalankan perintah saluran untuk mencatat channel id X dan Threads ke
config.json.

```
python3 buffer_post.py saluran
```

## Workflow tiap jadwal

1. Buka web marketplace aslinya, Shopee, Lazada, Tokopedia, Blibli, atau
   TikTok Shop. Cari produk yang cocok dengan fokus di config. Diskon
   harus nyata, harga asli dan harga diskon terlihat di halaman produk.
2. Cek log.jsonl. Lewati produk yang sudah pernah diposting dalam batas
   hari di config. Satu produk tidak boleh tayang berulang.
3. Ambil nama produk, harga asli, harga diskon, dan foto produknya.
   Simpan foto ke folder output. Kalau foto menolak diunduh, akali
   gambarnya. Ambil tangkapan layar produk lewat browser, buat gambar
   produk sendiri memakai kemampuan gambar agen yang menjalankan tools
   ini, Muse atau agen lain milik pembeli, atau ganti produk lain.
   Gambar buatan agen harus tetap menunjukkan produk yang sama dengan
   yang dijual, jangan sampai pembeli merasa tertipu saat membuka link.
4. Masuk dashboard AccessTrade, buka custom link generator, pilih
   campaign marketplace yang sesuai, masukkan link produk, generate link
   afiliasinya. Jangan memakai link marketplace mentah di postingan.
5. Buat kartu gambar gaya deal scanner. Latar gradasi berani, judul hook
   harga besar, kotak putih berisi foto produk asli, nama, harga coret,
   harga diskon merah, badge persen kuning miring, baris urgensi, dan
   tombol gambar COBA SEKARANG di kaki kartu. Tombol di kartu hanya
   gambar, tombol link aslinya tetap dari Telegram atau caption. Putar
   gaya 0 sampai 3 tiap postingan supaya tidak monoton, dan lihat
   hasilnya sebelum posting. Teks tidak boleh keluar kartu, harga harus
   terbaca jelas. Hook dan urgensi bisa diganti lewat --hook, --hook2,
   dan --urgensi, bawaannya sudah dibuat otomatis dari nama dan harga.

```
python3 kartu.py --foto output/produk.jpg --nama "Nama produk" \
  --harga-asli 105000 --harga-diskon 60000 --keluaran output/kartu.jpg \
  --gaya 1
```

6. Buat caption. Putar variasi 0 sampai 4. Caption untuk X di bawah 200
   karakter, satu produk satu postingan.

```
python3 caption.py --nama "Nama produk" --harga-asli 105000 \
  --harga-diskon 60000 --link LINK_AFILIASI --variasi 1
```

7. Posting kartu dan caption ke X dan Threads lewat Buffer, lalu ke
   Telegram lewat bot dengan tombol link.

```
python3 buffer_post.py post CHANNEL_ID_X --teks "CAPTION" --gambar output/kartu.jpg
python3 buffer_post.py post CHANNEL_ID_THREADS --teks "CAPTION" --gambar output/kartu.jpg
python3 telegram_post.py --channel @namachannel --gambar output/kartu.jpg \
  --caption "CAPTION" --link LINK_AFILIASI
```

8. Catat satu baris ke log.jsonl berisi tanggal, nama produk, marketplace,
   harga asli, harga diskon, link afiliasi, dan saluran yang berhasil.
   Kegagalan juga dicatat dengan alasannya, jangan diam saja.
9. Laporkan ke pemilik secara singkat, produk apa yang tayang di saluran
   mana. Sekali seminggu tambahkan klik dan konversi dari dashboard
   AccessTrade.

## Aturan yang tidak boleh dilanggar

Harga dan diskon harus sesuai halaman produk saat diambil. Jangan
mengarang harga coret. Jangan posting produk yang sama berulang. Jangan
mengubah pengaturan akun AccessTrade, Buffer, atau Telegram tanpa diminta.
Buffer tidak bisa menghapus postingan yang sudah terkirim ke X, jadi cek
kartu dan caption sebelum posting, bukan sesudahnya.
