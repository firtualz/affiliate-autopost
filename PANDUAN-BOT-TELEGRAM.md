# Panduan bot Telegram

Posting ke Telegram tidak lewat Buffer, jalurnya bot kamu sendiri. Bot ini
yang mengirim kartu produk ke channel, lengkap dengan tombol link di
bawah foto. Sekali dibuat, sesudah itu agen yang menjalankan tools ini
yang memakainya tiap hari.

## Buat bot lewat BotFather

Buka Telegram, cari @BotFather, lalu mulai chat dengannya. Pastikan
username-nya persis BotFather dan ada tanda centang biru, karena banyak
akun palsu memakai nama mirip.

Kirim perintah /newbot. BotFather akan minta nama tampilan bot, isi nama
yang enak dibaca orang, misalnya Promo Diskon Harian. Nama ini bisa
diubah kapan saja.

Sesudah itu BotFather minta username bot. Username harus unik, hanya
huruf, angka, dan garis bawah, dan wajib berakhiran bot, misalnya
promodiskonharian_bot. Kalau ditolak karena sudah dipakai orang, coba
variasi lain sampai diterima.

BotFather membalas dengan token, deretan angka dan huruf panjang. Token
ini kunci bot kamu. Siapa pun yang memegangnya bisa mengendalikan bot
itu, jadi jangan pernah membagikan token ke siapa pun, jangan tempel di
chat, jangan tulis di file yang ikut terupload ke mana pun.

Simpan token sebagai environment di mesin tempat tools ini jalan.

```
export TELEGRAM_BOT_TOKEN=token_dari_botfather
```

## Rapikan tampilan bot

Masih di chat BotFather, kirim /setuserpic untuk memasang foto profil
bot, lalu pilih bot kamu dan kirim gambarnya. Foto yang jelas membuat
channel terasa diurus manusia, bukan akun asal jadi.

Kirim /setdescription untuk mengisi teks yang muncul saat orang pertama
kali membuka bot, misalnya satu kalimat tentang isi channel dan jadwal
postingnya. Kirim /setabouttext untuk teks singkat di halaman profil
bot.

Perintah /setcommands hanya perlu kalau bot kamu memang menerima
perintah dari pengguna. Untuk tools ini bot hanya mengirim postingan ke
channel, jadi bagian ini boleh dilewati.

## Buat channel dan jadikan bot admin

Buat channel baru dari menu Telegram, beri nama dan deskripsi yang sesuai
dengan fokus produkmu. Channel publik lebih gampang ditemukan orang dan
lebih gampang diatur di tools ini, jadi pakai publik kecuali kamu punya
alasan khusus.

Masuk ke pengaturan channel, buka menu administrator, tambahkan
administrator, lalu cari username bot kamu dan pilih. BotFather tidak
perlu dilibatkan di langkah ini.

Saat izin admin ditampilkan, nyalakan izin posting pesan saja. Izin lain
seperti menghapus pesan, mengubah info channel, dan menambah admin
matikan semua. Bot ini tugasnya cuma satu, mengirim postingan. Izin
secukupnya membuat kerusakan kecil kalau token sampai bocor.

## Ambil chat id channel

Untuk channel publik, chat id-nya cukup username channel dengan awalan
@, misalnya @promodiskonharian. Itu yang diisi ke config dan dipakai
perintah posting.

Kalau mau memastikan bot sudah bisa melihat channel, panggil getChat
dari browser atau terminal. Ganti bagian token dan username dengan
milikmu, dan jangan bagikan alamat lengkapnya ke siapa pun karena ada
token di dalamnya.

```
curl "https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/getChat?chat_id=@namachannel"
```

Balasan yang benar berisi id angka channel, judul, dan username. Kalau
balasannya error chat not found, biasanya bot belum jadi admin atau
username channel salah ketik.

Channel privat tidak punya username, jadi chat id-nya memakai angka
panjang yang diawali -100. Angka itu muncul di balasan getChat di atas,
atau bisa dilihat dari tautan pesan di channel versi web. Isi angka itu
apa adanya ke config, termasuk tanda minusnya.

## Uji kirim satu pesan

Sebelum jadwal harian dinyalakan, kirim satu postingan percobaan memakai
kartu yang sudah kamu buat. Perintahnya memakai telegram_post.py yang
ada di repo ini.

```
export TELEGRAM_BOT_TOKEN=token_dari_botfather
python3 telegram_post.py --channel @namachannel --gambar kartu.jpg \
  --caption "Tumbler stainless 900 ml, Rp105.000 jadi Rp60.000" \
  --link https://atid.me/go/contoh --tombol "Coba Sekarang"
```

Kalau berhasil, perintah mencetak message_id dan postingan muncul di
channel dengan tombol di bawah foto. Hapus postingan percobaan itu dari
channel sebelum mulai posting sungguhan. Kalau gagal, baca pesan
errornya, penyebab paling sering bot belum admin atau token salah salin.

## Pengaturan untuk agen kamu

Bagian ini untuk Muse atau agen lain yang menjalankan tools ini atas
nama kamu. Beri tahu agenmu aturan mainnya sekali di awal, sesudah itu
biarkan dia bekerja sesuai jadwal.

Token hanya hidup di environment TELEGRAM_BOT_TOKEN. Agen tidak boleh
menulis token ke file, config, log, atau chat, dan tidak boleh
menampilkannya saat melaporkan hasil. Kalau agen butuh token, dia
membacanya dari environment saat perintah dijalankan.

Jadwal posting, fokus diskon minimum atau kategori barang, dan saluran
tujuan diatur di config.json. Ubah fokusnya cukup dari file itu, agen
menyaring produk mengikuti isinya, misalnya hanya diskon di atas 40
persen atau hanya kategori dapur.

Setiap postingan yang terkirim dicatat agen ke log.jsonl. Sebelum
posting produk baru, agen mengecek log itu supaya produk yang sama tidak
tayang berulang dalam batas hari yang kamu atur. Di akhir hari agen
melaporkan postingan yang tayang, produk yang dilewati, dan error yang
muncul, singkat saja.

Gaya kartu dan caption Telegram mengikuti pola channel deal scanner yang
sudah terbukti enak dilihat. Kartunya gambar besar dengan judul harga
yang bikin penasaran, foto produk asli dari marketplace di tengah, harga
asli dicoret, harga diskon tampil besar, badge persen diskon yang
mencolok, dan tombol Coba Sekarang di bawahnya. Caption mengulang nama
produk dan harganya, lalu memberi rasa buru-buru, periode terbatas,
harga bisa berubah sewaktu-waktu. Harga yang ditulis harus harga asli
dari halaman produk saat itu juga, jangan mengarang harga coret demi
terlihat besar diskonnya.

## Kalau token bocor

Begitu curiga token tersebar, buka BotFather dan kirim /revoke, pilih
bot kamu, dan token lama langsung mati. BotFather memberi token baru,
pasang token baru itu ke environment, lalu uji kirim satu pesan lagi
untuk memastikan semuanya jalan. Postingan lama di channel tidak hilang,
yang berubah hanya kuncinya.
