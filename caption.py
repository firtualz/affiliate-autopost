#!/usr/bin/env python3
"""Buat caption singkat dari data produk dan link afiliasi.

Contoh pakai
python3 caption.py --nama "Tumbler stainless 900 ml" --harga-asli 105000 \
  --harga-diskon 60000 --link https://atid.me/go/contoh --variasi 1
"""
import argparse

from kartu import persen_diskon, rupiah

PEMBUKA = [
    "{nama} lagi turun harga.",
    "Yang lagi cari {nama_kecil}, ini lagi murah.",
    "{nama} diskon {persen} persen hari ini.",
    "Harga {nama_kecil} lagi jatuh.",
    "{nama} bisa dibawa pulang lebih murah sekarang.",
]


def buat_caption(nama, harga_asli, harga_diskon, link, variasi=0, maks=200):
    persen = persen_diskon(harga_asli, harga_diskon)
    pembuka = PEMBUKA[variasi % len(PEMBUKA)].format(
        nama=nama, nama_kecil=nama[:1].lower() + nama[1:], persen=persen)
    if persen > 0:
        harga = f"{rupiah(harga_asli)} jadi {rupiah(harga_diskon)}."
    else:
        harga = f"Harganya {rupiah(harga_diskon)}."
    caption = f"{pembuka} {harga} {link}"
    if len(caption) > maks:
        sisa = maks - len(harga) - len(link) - 4
        nama_potong = nama[:max(sisa, 10)].rstrip() + "..."
        caption = f"{nama_potong} {harga} {link}"
    return caption


def main():
    p = argparse.ArgumentParser(description="Buat caption produk singkat")
    p.add_argument("--nama", required=True)
    p.add_argument("--harga-asli", required=True, type=int)
    p.add_argument("--harga-diskon", required=True, type=int)
    p.add_argument("--link", required=True, help="link afiliasi AccessTrade")
    p.add_argument("--variasi", type=int, default=0,
                   help="putar 0 sampai 4 supaya caption tidak monoton")
    a = p.parse_args()
    print(buat_caption(a.nama, a.harga_asli, a.harga_diskon, a.link, a.variasi))


if __name__ == "__main__":
    main()
