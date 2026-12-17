#!/usr/bin/env python3
"""Posting teks dan gambar ke Buffer lewat GraphQL API.

API key dibaca dari environment BUFFER_API_KEY. Jangan tulis key di file
atau argumen. Buat key di pengaturan API Buffer, perlu scope assets write
untuk upload gambar.

Contoh pakai
BUFFER_API_KEY=... python3 buffer_post.py saluran
BUFFER_API_KEY=... python3 buffer_post.py post CHANNEL_ID --teks "..." \
  --gambar kartu.jpg
BUFFER_API_KEY=... python3 buffer_post.py antre CHANNEL_ID --teks "..." \
  --gambar kartu.jpg
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.buffer.com"
UPLOAD = "https://uploads.buffer.com/uploads"


def api_key():
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        sys.exit("Environment BUFFER_API_KEY belum diisi.")
    return key


def gql(query, variables=None):
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(API, data=body, method="POST", headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + api_key(),
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            hasil = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"Buffer menolak permintaan, HTTP {e.code}. "
                 "Cek API key dan scope-nya.")
    except urllib.error.URLError as e:
        sys.exit(f"Tidak bisa menghubungi Buffer: {e.reason}")
    if hasil.get("errors"):
        sys.exit("Buffer menolak permintaan. " + json.dumps(hasil["errors"]))
    return hasil["data"]


def organisasi_id():
    data = gql("query { account { organizations { id name } } }")
    orgs = data["account"]["organizations"]
    if not orgs:
        sys.exit("Akun Buffer tidak punya organisasi.")
    return orgs[0]["id"]


def daftar_saluran():
    org = organisasi_id()
    data = gql(
        "query($org: OrganizationId!) { channels(input:{organizationId:$org}) "
        "{ id name service displayName } }", {"org": org})
    for ch in data["channels"]:
        print(ch["service"], ch["displayName"] or ch["name"], ch["id"])


def upload_gambar(jalur):
    """Upload satu gambar ke uploads.buffer.com, kembalikan asset id."""
    if not os.path.isfile(jalur):
        sys.exit(f"Gambar tidak ditemukan: {jalur}")
    with open(jalur, "rb") as f:
        isi = f.read()
    nama = os.path.basename(jalur)
    metadata = ",".join(
        f"{k} {base64.b64encode(v.encode()).decode()}"
        for k, v in [("filename", nama), ("organizationId", organisasi_id())])
    req = urllib.request.Request(UPLOAD, data=isi, method="POST", headers={
        "Authorization": "Bearer " + api_key(),
        "Content-Type": "application/offset+octet-stream",
        "Upload-Length": str(len(isi)),
        "Upload-Metadata": metadata,
        "Tus-Resumable": "1.0.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            badan = r.read().decode().strip()
    except urllib.error.HTTPError as e:
        sys.exit(f"Upload gambar ditolak Buffer, HTTP {e.code}. "
                 "Cek scope assets write pada API key.")
    except urllib.error.URLError as e:
        sys.exit(f"Tidak bisa menghubungi Buffer: {e.reason}")
    if badan:
        data = json.loads(badan)
        if data.get("id"):
            return data["id"]
    sys.exit("Upload gambar selesai tanpa asset id. Cek scope assets write "
             "pada API key Buffer.")


def posting(channel_id, teks, gambar=None, mode="shareNow"):
    masukan = {"channelId": channel_id, "text": teks,
               "schedulingType": "automatic", "mode": mode}
    if gambar:
        masukan["assets"] = [{"image": {"id": upload_gambar(gambar)}}]
    q = ("mutation CreatePost($input: CreatePostInput!) { createPost(input:$input) {"
         " ... on PostActionSuccess { post { id status dueAt } }"
         " ... on MutationError { message } } }")
    hasil = gql(q, {"input": masukan})["createPost"]
    if hasil.get("message"):
        sys.exit("Buffer menolak postingan. " + hasil["message"])
    print(json.dumps(hasil["post"]))


def main():
    p = argparse.ArgumentParser(description="Posting ke Buffer")
    sub = p.add_subparsers(dest="perintah", required=True)
    sub.add_parser("saluran", help="lihat channel id akun Buffer")
    for nama, mode in [("post", "shareNow"), ("antre", "addToQueue")]:
        s = sub.add_parser(nama)
        s.add_argument("channel_id")
        s.add_argument("--teks", required=True)
        s.add_argument("--gambar", help="jalur kartu gambar lokal")
        s.set_defaults(mode=mode)
    a = p.parse_args()
    if a.perintah == "saluran":
        daftar_saluran()
    else:
        posting(a.channel_id, a.teks, a.gambar, a.mode)


if __name__ == "__main__":
    main()
