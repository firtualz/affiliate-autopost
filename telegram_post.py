#!/usr/bin/env python3
"""Kirim foto produk ke channel Telegram dengan tombol link.

Token bot dibaca dari environment TELEGRAM_BOT_TOKEN. Bot harus jadi
admin channel tujuan. Jangan tulis token di file atau argumen.

Contoh pakai
TELEGRAM_BOT_TOKEN=... python3 telegram_post.py --channel @namachannel \
  --gambar kartu.jpg --caption "..." --link https://atid.me/go/contoh
"""
import argparse
import json
import os
import sys
import urllib.request
import uuid


def kirim(channel, gambar, caption, link, teks_tombol="Coba Sekarang"):
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        sys.exit("Environment TELEGRAM_BOT_TOKEN belum diisi.")
    batas = uuid.uuid4().hex
    bagian = []

    def bidang(nama, nilai):
        bagian.append(
            f"--{batas}\r\nContent-Disposition: form-data; "
            f'name="{nama}"\r\n\r\n{nilai}\r\n'.encode())

    bidang("chat_id", channel)
    bidang("caption", caption[:1024])
    tombol = {"inline_keyboard": [[{"text": teks_tombol, "url": link}]]}
    bidang("reply_markup", json.dumps(tombol))
    with open(gambar, "rb") as f:
        isi = f.read()
    bagian.append(
        f"--{batas}\r\nContent-Disposition: form-data; name=\"photo\"; "
        f'filename="{os.path.basename(gambar)}"\r\n'
        "Content-Type: image/jpeg\r\n\r\n".encode() + isi + b"\r\n")
    bagian.append(f"--{batas}--\r\n".encode())

    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendPhoto",
        data=b"".join(bagian), method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={batas}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        hasil = json.loads(r.read().decode())
    if not hasil.get("ok"):
        sys.exit("Telegram menolak kiriman. " + json.dumps(hasil))
    print(json.dumps({"message_id": hasil["result"]["message_id"]}))


def main():
    p = argparse.ArgumentParser(description="Kirim foto produk ke Telegram")
    p.add_argument("--channel", required=True, help="@namachannel atau id channel")
    p.add_argument("--gambar", required=True)
    p.add_argument("--caption", required=True)
    p.add_argument("--link", required=True, help="link afiliasi untuk tombol")
    p.add_argument("--tombol", default="Coba Sekarang")
    a = p.parse_args()
    kirim(a.channel, a.gambar, a.caption, a.link, a.tombol)


if __name__ == "__main__":
    main()
