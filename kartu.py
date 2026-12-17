#!/usr/bin/env python3
"""Buat kartu promo gaya deal scanner dari foto produk asli.

Kartu vertikal 1200x1350. Latar gradasi berani, judul hook harga besar,
kotak putih berisi foto produk, nama, harga coret, dan harga diskon,
badge persen kuning miring, baris urgensi, lalu kaki kartu dengan tombol
gambar COBA SEKARANG. Tombol di kartu hanya gambar, tombol link aslinya
dari Telegram atau caption postingan.

Contoh pakai
python3 kartu.py --foto produk.jpg --nama "Tumbler stainless 900 ml" \
  --harga-asli 105000 --harga-diskon 60000 --keluaran kartu.jpg --gaya 0
python3 kartu.py --foto produk.jpg --nama "Sepatu lari" \
  --harga-asli 500000 --harga-diskon 199000 \
  --hook "Sepatu lari Rp199.000?" --hook2 "Iya, beneran." \
  --urgensi "Telat buka, harganya bisa keburu balik normal"
"""
import argparse
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

LEBAR, TINGGI = 1200, 1350

# Gradasi latar per gaya, dari atas ke bawah. Warna berani memang
# disengaja, kartu ini bersaing di feed channel promo, bukan UI aplikasi.
GAYA = [
    {"atas": (226, 28, 32), "bawah": (255, 106, 0)},
    {"atas": (0, 92, 140), "bawah": (0, 168, 150)},
    {"atas": (18, 122, 70), "bawah": (112, 184, 32)},
    {"atas": (176, 18, 92), "bawah": (242, 82, 36)},
]

KUNING = (255, 205, 0)
PUTIH = (255, 255, 255)
GELAP = (28, 28, 32)
ABU = (140, 140, 140)
MERAH_HARGA = (222, 30, 40)

FONT_BOLD = [
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
FONT_BIASA = [
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(ukuran, bold=False):
    for jalur in FONT_BOLD if bold else FONT_BIASA:
        try:
            return ImageFont.truetype(jalur, ukuran)
        except OSError:
            continue
    return ImageFont.load_default()


def rupiah(angka):
    return "Rp" + f"{int(angka):,}".replace(",", ".")


def persen_diskon(harga_asli, harga_diskon):
    if harga_asli <= 0 or harga_diskon >= harga_asli:
        return 0
    return round((harga_asli - harga_diskon) / harga_asli * 100)


def latar_gradasi(warna):
    kartu = Image.new("RGB", (LEBAR, TINGGI))
    d = ImageDraw.Draw(kartu)
    atas, bawah = warna["atas"], warna["bawah"]
    for y in range(TINGGI):
        t = y / (TINGGI - 1)
        d.line([(0, y), (LEBAR, y)],
               fill=tuple(round(atas[i] + (bawah[i] - atas[i]) * t)
                          for i in range(3)))
    return kartu


def potong_kata(d, kata, huruf, lebar_maks):
    """Pecah kata yang lebih lebar dari baris jadi potongan yang muat."""
    potongan, kini = [], ""
    for huruf_kata in kata:
        if kini and d.textlength(kini + huruf_kata, font=huruf) > lebar_maks:
            potongan.append(kini)
            kini = huruf_kata
        else:
            kini += huruf_kata
    if kini:
        potongan.append(kini)
    return potongan


def bungkus_teks(d, teks, huruf, lebar_maks, maks_baris=2):
    kata = []
    for k in teks.split():
        if d.textlength(k, font=huruf) > lebar_maks:
            kata.extend(potong_kata(d, k, huruf, lebar_maks))
        else:
            kata.append(k)
    baris, kini = [], ""
    for k in kata:
        calon = (kini + " " + k).strip()
        if d.textlength(calon, font=huruf) <= lebar_maks or not kini:
            kini = calon
        else:
            baris.append(kini)
            kini = k
    if kini:
        baris.append(kini)
    if len(baris) > maks_baris:
        baris = baris[:maks_baris]
        baris[-1] = baris[-1].rstrip(".") + "..."
    return baris


def huruf_pas(d, teks, ukuran_awal, lebar_maks, bold=True, maks_baris=2,
              ukuran_min=34):
    """Turunkan ukuran huruf sampai teks terbungkus dalam maks_baris."""
    ukuran = ukuran_awal
    while ukuran > ukuran_min:
        huruf = font(ukuran, bold=bold)
        baris = bungkus_teks(d, teks, huruf, lebar_maks, maks_baris=99)
        if len(baris) <= maks_baris:
            return huruf, baris
        ukuran -= 4
    huruf = font(ukuran_min, bold=bold)
    return huruf, bungkus_teks(d, teks, huruf, lebar_maks, maks_baris)


def pasang_foto(kartu, jalur_foto, kotak, radius=28):
    x0, y0, x1, y1 = kotak
    foto = ImageOps.exif_transpose(Image.open(jalur_foto)).convert("RGB")
    foto.thumbnail((1600, 1600), Image.LANCZOS)
    skala = max((x1 - x0) / foto.width, (y1 - y0) / foto.height)
    ukuran = (round(foto.width * skala), round(foto.height * skala))
    foto = foto.resize(ukuran, Image.LANCZOS)
    kiri = (foto.width - (x1 - x0)) // 2
    atas = (foto.height - (y1 - y0)) // 2
    foto = foto.crop((kiri, atas, kiri + (x1 - x0), atas + (y1 - y0)))
    mask = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, x1 - x0, y1 - y0], radius, fill=255)
    kartu.paste(foto, (x0, y0), mask)


def badge_miring(kartu, persen, pusat):
    label = f"-{persen}%"
    huruf = font(62, bold=True)
    ukur = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lebar = int(ukur.textlength(label, font=huruf)) + 64
    tinggi = 104
    lapis = Image.new("RGBA", (lebar + 40, tinggi + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(lapis)
    d.rounded_rectangle([20, 20, 20 + lebar, 20 + tinggi], 26, fill=KUNING)
    d.text((20 + lebar / 2, 20 + tinggi / 2), label, font=huruf,
           fill=GELAP, anchor="mm")
    lapis = lapis.rotate(7, expand=True, resample=Image.BICUBIC)
    kartu.paste(lapis, (pusat[0] - lapis.width // 2,
                        pusat[1] - lapis.height // 2), lapis)


def buat_kartu(jalur_foto, nama, harga_asli, harga_diskon, keluaran,
               gaya=0, hook=None, hook2=None, urgensi=None):
    warna = GAYA[gaya % len(GAYA)]
    kartu = latar_gradasi(warna)
    d = ImageDraw.Draw(kartu)
    persen = persen_diskon(harga_asli, harga_diskon)

    # Judul hook dua baris. Baris pertama putih, baris kedua kuning.
    teks_hook = hook or f"{nama} {rupiah(harga_diskon)}?"
    teks_hook2 = hook2 or "Iya, beneran."
    huruf_hook, baris_hook = huruf_pas(d, teks_hook, 84, LEBAR - 140,
                                       maks_baris=2)
    y = 56
    for baris in baris_hook:
        d.text((70, y), baris, font=huruf_hook, fill=PUTIH)
        y += round(huruf_hook.size * 1.18)
    huruf_hook2, baris_hook2 = huruf_pas(d, teks_hook2, 96, LEBAR - 140,
                                         maks_baris=1)
    for baris in baris_hook2:
        d.text((70, y), baris, font=huruf_hook2, fill=KUNING)
        y += round(huruf_hook2.size * 1.18)

    # Kotak putih produk di tengah.
    kotak_y0 = max(y + 36, 430)
    kotak_y1 = kotak_y0 + 520
    d.rounded_rectangle([56, kotak_y0, LEBAR - 56, kotak_y1], 40, fill=PUTIH)
    pasang_foto(kartu, jalur_foto,
                (88, kotak_y0 + 32, 556, kotak_y1 - 32))
    d = ImageDraw.Draw(kartu)

    teks_x = 596
    teks_lebar = LEBAR - 56 - 36 - teks_x
    huruf_nama, baris_nama = huruf_pas(d, nama, 48, teks_lebar,
                                       maks_baris=3, ukuran_min=36)
    ty = kotak_y0 + 44
    for baris in baris_nama:
        d.text((teks_x, ty), baris, font=huruf_nama, fill=GELAP)
        ty += round(huruf_nama.size * 1.22)

    ty = max(ty + 18, kotak_y0 + 268)
    if persen > 0:
        teks_asli = rupiah(harga_asli)
        huruf_asli, _ = huruf_pas(d, teks_asli, 44, teks_lebar,
                                  maks_baris=1, ukuran_min=28)
        d.text((teks_x, ty), teks_asli, font=huruf_asli, fill=ABU)
        lebar_asli = d.textlength(teks_asli, font=huruf_asli)
        d.line([teks_x - 4, ty + 28, teks_x + lebar_asli + 4, ty + 28],
               fill=MERAH_HARGA, width=5)
        ty += 64
    huruf_harga, _ = huruf_pas(d, rupiah(harga_diskon), 92, teks_lebar,
                               maks_baris=1, ukuran_min=52)
    d.text((teks_x, ty), rupiah(harga_diskon), font=huruf_harga,
           fill=MERAH_HARGA)

    if persen > 0:
        badge_miring(kartu, persen, (500, kotak_y1 - 6))
        d = ImageDraw.Draw(kartu)

    # Baris urgensi di bawah kotak.
    teks_urgensi = urgensi or "Telat buka, harganya bisa keburu balik normal"
    huruf_urgensi, baris_urgensi = huruf_pas(
        d, teks_urgensi, 50, LEBAR - 140, maks_baris=2, ukuran_min=36)
    uy = kotak_y1 + 52
    for baris in baris_urgensi:
        d.text((70, uy), baris, font=huruf_urgensi, fill=PUTIH)
        uy += round(huruf_urgensi.size * 1.25)

    # Kaki kartu. Teks kecil kiri, tombol gambar kuning kanan.
    kaki_y = TINGGI - 150
    huruf_kaki = font(31)
    d.text((70, kaki_y), "Periode terbatas, harga bisa", font=huruf_kaki,
           fill=PUTIH)
    d.text((70, kaki_y + 42), "berubah sewaktu-waktu", font=huruf_kaki,
           fill=PUTIH)
    label_tombol = "COBA SEKARANG"
    huruf_tombol = font(42, bold=True)
    lebar_tombol = int(d.textlength(label_tombol, font=huruf_tombol)) + 72
    tx1 = LEBAR - 64
    tx0 = tx1 - lebar_tombol
    d.rounded_rectangle([tx0, kaki_y - 6, tx1, kaki_y + 88], 47, fill=KUNING)
    d.text(((tx0 + tx1) / 2, kaki_y + 41), label_tombol, font=huruf_tombol,
           fill=GELAP, anchor="mm")

    kartu.save(keluaran, quality=92)
    return keluaran


def main():
    p = argparse.ArgumentParser(description="Buat kartu promo deal scanner")
    p.add_argument("--foto", required=True, help="jalur foto produk lokal")
    p.add_argument("--nama", required=True, help="nama produk")
    p.add_argument("--harga-asli", required=True, type=int)
    p.add_argument("--harga-diskon", required=True, type=int)
    p.add_argument("--keluaran", default="kartu.jpg")
    p.add_argument("--gaya", type=int, default=0,
                   help="variasi warna 0 sampai 3, putar tiap postingan")
    p.add_argument("--hook", help="judul baris pertama, bawaan nama dan "
                   "harga diskon dengan tanda tanya")
    p.add_argument("--hook2", help="judul baris kedua, bawaan Iya, beneran.")
    p.add_argument("--urgensi", help="baris urgensi di bawah kotak produk")
    a = p.parse_args()
    if a.harga_asli <= 0 or a.harga_diskon < 0:
        sys.exit("Harga harus positif. Harga asli tidak boleh nol, "
                 "harga diskon tidak boleh negatif.")
    if a.harga_diskon > a.harga_asli:
        sys.exit("Harga diskon lebih besar dari harga asli. "
                 "Cek lagi harga di halaman produk.")
    try:
        hasil = buat_kartu(a.foto, a.nama, a.harga_asli, a.harga_diskon,
                           a.keluaran, a.gaya, a.hook, a.hook2, a.urgensi)
    except FileNotFoundError:
        sys.exit(f"Foto tidak ditemukan: {a.foto}")
    except OSError as e:
        sys.exit(f"Foto atau keluaran tidak bisa dibaca atau ditulis: {e}")
    print(hasil)


if __name__ == "__main__":
    main()
