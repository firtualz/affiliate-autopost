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
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.request
import uuid


def kirim(channel, gambar, caption, link, teks_tombol="Coba Sekarang"):
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        sys.exit("Environment TELEGRAM_BOT_TOKEN belum diisi.")
    if not re.fullmatch(r"@[A-Za-z0-9_]{5,}|-100\d+", channel.strip()):
        sys.exit("Format channel salah. Pakai @namachannel untuk channel "
                 "publik atau id angka -100... untuk channel privat.")
    if not os.path.isfile(gambar):
        sys.exit(f"Gambar tidak ditemukan: {gambar}")
    if len(caption) > 1024:
        print("Caption lebih dari 1024 karakter, dipotong.", file=sys.stderr)
        caption = caption[:1021].rstrip() + "..."
    batas = uuid.uuid4().hex
    bagian = []

    def bidang(nama, nilai):
        bagian.append(
            f"--{batas}\r\nContent-Disposition: form-data; "
            f'name="{nama}"\r\n\r\n{nilai}\r\n'.encode())

    bidang("chat_id", channel.strip())
    bidang("caption", caption)
    tombol = {"inline_keyboard": [[{"text": teks_tombol, "url": link}]]}
    bidang("reply_markup", json.dumps(tombol))
    with open(gambar, "rb") as f:
        isi = f.read()
    tipe = mimetypes.guess_type(gambar)[0] or "image/jpeg"
    bagian.append(
        f"--{batas}\r\nContent-Disposition: form-data; name=\"photo\"; "
        f'filename="{os.path.basename(gambar)}"\r\n'
        f"Content-Type: {tipe}\r\n\r\n".encode() + isi + b"\r\n")
    bagian.append(f"--{batas}--\r\n".encode())

    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendPhoto",
        data=b"".join(bagian), method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={batas}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            hasil = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            keterangan = json.loads(e.read().decode()).get("description", "")
        except (ValueError, UnicodeDecodeError):
            keterangan = ""
        sys.exit(f"Telegram menolak kiriman, HTTP {e.code}. {keterangan}")
    except urllib.error.URLError as e:
        sys.exit(f"Tidak bisa menghubungi Telegram: {e.reason}")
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
