#!/usr/bin/env python3
"""Buat kartu gambar produk dengan badge diskon dan harga coret.

Contoh pakai
python3 kartu.py --foto produk.jpg --nama "Tumbler stainless 900 ml" \
  --harga-asli 105000 --harga-diskon 60000 --keluaran kartu.jpg --gaya 1
"""
import argparse
import textwrap

from PIL import Image, ImageDraw, ImageFont

LEBAR, TINGGI = 1200, 1200

GAYA = [
    {"latar": (255, 248, 240), "aksen": (214, 40, 40), "teks": (30, 30, 30)},
    {"latar": (24, 24, 28), "aksen": (255, 176, 0), "teks": (245, 245, 245)},
    {"latar": (238, 246, 238), "aksen": (22, 130, 76), "teks": (26, 34, 28)},
    {"latar": (255, 255, 255), "aksen": (230, 90, 20), "teks": (35, 35, 35)},
]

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


def pasang_foto(kartu, jalur_foto, kotak):
    x0, y0, x1, y1 = kotak
    foto = Image.open(jalur_foto).convert("RGB")
    skala = max((x1 - x0) / foto.width, (y1 - y0) / foto.height)
    ukuran = (round(foto.width * skala), round(foto.height * skala))
    foto = foto.resize(ukuran, Image.LANCZOS)
    kiri = (foto.width - (x1 - x0)) // 2
    atas = (foto.height - (y1 - y0)) // 2
    foto = foto.crop((kiri, atas, kiri + (x1 - x0), atas + (y1 - y0)))
    kartu.paste(foto, (x0, y0))


def bungkus_teks(gambar, teks, huruf, lebar_maks, maks_baris=2):
    kata = teks.split()
    baris, kini = [], ""
    for k in kata:
        calon = (kini + " " + k).strip()
        if gambar.textlength(calon, font=huruf) <= lebar_maks or not kini:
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


def buat_kartu(jalur_foto, nama, harga_asli, harga_diskon, keluaran, gaya=0):
    warna = GAYA[gaya % len(GAYA)]
    kartu = Image.new("RGB", (LEBAR, TINGGI), warna["latar"])
    d = ImageDraw.Draw(kartu)

    pasang_foto(kartu, jalur_foto, (0, 0, LEBAR, 780))

    persen = persen_diskon(harga_asli, harga_diskon)
    if persen > 0:
        label = f"-{persen}%"
        huruf_badge = font(64, bold=True)
        lebar_badge = d.textlength(label, font=huruf_badge) + 56
        d.rounded_rectangle([40, 40, 40 + lebar_badge, 150], 24, fill=warna["aksen"])
        d.text((40 + lebar_badge / 2, 95), label, font=huruf_badge,
               fill=(255, 255, 255), anchor="mm")

    huruf_nama = font(56, bold=True)
    y = 820
    for baris in bungkus_teks(d, nama, huruf_nama, LEBAR - 120):
        d.text((60, y), baris, font=huruf_nama, fill=warna["teks"])
        y += 68

    y_harga = max(y + 10, 990)
    if persen > 0:
        teks_asli = rupiah(harga_asli)
        huruf_asli = font(46)
        d.text((60, y_harga + 18), teks_asli, font=huruf_asli, fill=(150, 150, 150))
        lebar_asli = d.textlength(teks_asli, font=huruf_asli)
        d.line([56, y_harga + 44, 64 + lebar_asli, y_harga + 44],
               fill=warna["aksen"], width=5)
        d.text((90 + lebar_asli, y_harga), rupiah(harga_diskon),
               font=font(76, bold=True), fill=warna["aksen"])
    else:
        d.text((60, y_harga), rupiah(harga_diskon),
               font=font(76, bold=True), fill=warna["aksen"])

    kartu.save(keluaran, quality=92)
    return keluaran


def main():
    p = argparse.ArgumentParser(description="Buat kartu gambar produk diskon")
    p.add_argument("--foto", required=True, help="jalur foto produk lokal")
    p.add_argument("--nama", required=True, help="nama produk")
    p.add_argument("--harga-asli", required=True, type=int)
    p.add_argument("--harga-diskon", required=True, type=int)
    p.add_argument("--keluaran", default="kartu.jpg")
    p.add_argument("--gaya", type=int, default=0,
                   help="variasi warna 0 sampai 3, putar tiap postingan")
    a = p.parse_args()
    hasil = buat_kartu(a.foto, a.nama, a.harga_asli, a.harga_diskon,
                       a.keluaran, a.gaya)
    print(hasil)


if __name__ == "__main__":
    main()
