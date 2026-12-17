# Auto-post affiliate AccessTrade

Tools ini membantu Muse memposting produk diskon dari marketplace ke X,
Threads, dan Telegram setiap hari. Produk diambil dari web marketplace
aslinya, link afiliasinya digenerate di AccessTrade, lalu Muse meracik
kartu gambar gaya deal scanner. Latar gradasi berani, judul hook harga
besar, kotak putih berisi foto produk asli, nama, harga asli dicoret,
harga diskon merah, badge persen kuning miring, baris urgensi, dan
tombol gambar COBA SEKARANG. Caption-nya singkat, satu produk satu
postingan.

Fokusnya bisa diatur. Mau hanya diskon besar saja bisa, mau kategori
barang tertentu saja bisa, digabung juga bisa, misalnya kategori dapur
dengan diskon minimal 40 persen.

Semua yang dipakai tools ini gratis. Tools-nya gratis, akun AccessTrade
gratis, Buffer paket gratis cukup, bot Telegram gratis, dan API yang
dipakai semuanya gratis, tidak ada biaya langganan atau kunci API
berbayar yang perlu kamu beli untuk menjalankannya.

## Yang perlu disiapkan

Kamu perlu akun AccessTrade publisher dengan campaign marketplace yang
aktif, akun Buffer yang terhubung ke X dan Threads, dan bot Telegram yang
jadi admin channel tujuan. Belum punya akun AccessTrade, daftar lewat
https://accesstrade.co.id/publisher/register?referral_id=1y36SDrrb00nFmoQvl3y2g%3D%3D
Buffer paket gratis cukup, dua slot untuk X
dan Threads. Telegram tidak didukung Buffer, jadi jalurnya lewat bot
sendiri dengan tombol link di bawah foto. Cara membuat botnya lewat
BotFather, menjadikannya admin channel, dan mengatur agenmu ada di
[PANDUAN-BOT-TELEGRAM.md](PANDUAN-BOT-TELEGRAM.md). Belum punya akun Buffer,
daftar lewat https://buffer.com/join/b4fef6d304b526945c1cceffa885dd257271da092c38bfea3ae873e1d6d9a1d9
supaya dapat masa coba paket berbayar yang lebih panjang.

Komisi lewat AccessTrade lebih kecil daripada afiliasi langsung di
marketplace, karena ada perantara yang mengambil bagian. Yang kamu dapat
sebagai gantinya kemudahan, satu akun membuka banyak marketplace
sekaligus tanpa daftar program afiliasi satu-satu. Payout minimum
Rp100.000 sebulan, dibayar sesudah komisi disetujui pengiklan.

## Cara pasang

Tools ini hanya butuh Python 3 dan Pillow.

```
pip install Pillow
cp config.example.json config.json
```

Isi config.json dengan fokus, saluran, dan jadwalmu. API key Buffer dan
token bot Telegram jangan ditulis di file. Simpan sebagai environment.

```
export BUFFER_API_KEY=key_dari_pengaturan_api_buffer
export TELEGRAM_BOT_TOKEN=token_dari_botfather
python3 buffer_post.py saluran
```

Perintah terakhir menampilkan channel id X dan Threads untuk diisi ke
config.json. API key Buffer perlu scope assets write supaya gambar bisa
diupload.

## Cara pakai

Cara paling gampang, serahkan ke Muse. Minta Muse membaca SKILL.md di
folder ini lalu menjalankan workflow hariannya sesuai jadwal di config.
Muse yang mencari produk, generate link, membuat kartu dan caption,
posting, mencatat log, dan melaporkan hasilnya ke kamu. Skill antislop
ikut disertakan di folder skills untuk caption yang tidak terasa
template bot. Pemakaiannya terserah kamu.

Kalau mau menjalankan potongannya sendiri, tiap file bisa dipanggil
langsung. Contoh membuat kartu dan caption dari satu produk.

```
python3 kartu.py --foto produk.jpg --nama "Tumbler stainless 900 ml" \
  --harga-asli 105000 --harga-diskon 60000 --keluaran kartu.jpg --gaya 0
python3 caption.py --nama "Tumbler stainless 900 ml" --harga-asli 105000 \
  --harga-diskon 60000 --link https://atid.me/go/contoh --variasi 0
```

Judul hook dan baris urgensi kartu bisa diganti sendiri. Tanpa diatur,
hook-nya nama produk dan harga diskon dengan tanda tanya, lalu baris
kedua Iya, beneran.

```
python3 kartu.py --foto produk.jpg --nama "Sepatu lari" \
  --harga-asli 500000 --harga-diskon 199000 --keluaran kartu.jpg \
  --hook "Sepatu lari Rp199.000?" --hook2 "Iya, beneran." \
  --urgensi "Telat buka, harganya bisa keburu balik normal"
```

Postingnya lewat buffer_post.py untuk X dan Threads, telegram_post.py
untuk Telegram. Detail argumennya ada di bantuan tiap perintah, jalankan
dengan --help.

## Catatan

Harga dan diskon selalu diambil dari halaman produk saat itu juga, jangan
mengarang harga coret. Produk yang sama tidak diposting berulang, log-nya
di log.jsonl. Buffer tidak bisa menghapus postingan yang sudah terkirim
ke X, jadi periksa kartu dan caption sebelum posting.

## Donasi

Tools ini gratis. Kalau terbantu dan mau traktir kopi, boleh kirim ke
alamat EVM ini, jaringan Ethereum, Base, BSC, Arbitrum, Polygon, atau
Optimism.

0x3d4F6e2eb1CFCBC91Bc9C9f59AB6c6f6cDB51A98
